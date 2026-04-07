import asyncio
import importlib
import os
import sys
from typing import Dict, List, Optional, Type

from kirara_ai.config.global_config import GlobalConfig
from kirara_ai.events.event_bus import EventBus
from kirara_ai.events.plugin import PluginLoaded, PluginStarted, PluginStopped
from kirara_ai.ioc.container import DependencyContainer
from kirara_ai.ioc.inject import Inject
from kirara_ai.logger import get_logger
from kirara_ai.plugin_manager.models import PluginInfo
from kirara_ai.plugin_manager.plugin import Plugin
from kirara_ai.plugin_manager.plugin_event_bus import PluginEventBus


class PluginLoader:
    def __init__(self, container: DependencyContainer, plugin_dir: str):
        self.plugins: Dict[str, Plugin] = {}  # 存储插件实例
        self.plugin_infos: Dict[str, PluginInfo] = {}  # 存储插件信息
        self.container = container
        self.logger = get_logger("PluginLoader")
        self._loaded_entry_points: set[str] = set()  # 记录已加载的entry points
        self.plugin_dir = plugin_dir
        self.internal_plugins: List[str] = []
        self.config = self.container.resolve(GlobalConfig)
        self.event_bus = self.container.resolve(EventBus)

    def register_plugin(self, plugin_class: Type[Plugin], plugin_name: Optional[str] = None):
        """注册一个插件类，主要用于测试"""
        pass

    def discover_internal_plugins(self, plugin_dir=None):
        """Discovers and loads internal plugins from a specified directory.

        Scans the given directory for subdirectories and attempts to load each as a plugin.

        Args:
            plugin_dir (str): Path to the directory containing plugin subdirectories.
        """
        if not plugin_dir:
            plugin_dir = self.plugin_dir
        self.logger.info(f"Discovering internal plugins from directory: {plugin_dir}")
        sys.path.append(plugin_dir)

        for plugin_name in os.listdir(plugin_dir):
            plugin_path = os.path.join(plugin_dir, plugin_name)
            if os.path.isdir(plugin_path):
                self.internal_plugins.append(plugin_name)
                self.logger.debug(f"Found plugin directory: {plugin_name}")
                self.load_plugin(plugin_name)

    def load_plugin(self, plugin_name: str):
        """加载插件，支持内部插件和外部插件"""
        self.logger.info(f"Loading plugin: {plugin_name}")
        try:
            if plugin_name in self.internal_plugins:  # 内部插件
                self._load_internal_plugin(plugin_name)
            else:  # 外部插件
                self._load_external_plugin(plugin_name)
        except Exception as e:
            self.logger.error(f"Failed to load plugin {plugin_name}: {e}")

    def _load_internal_plugin(self, plugin_name: str):
        """加载内部插件"""
        module = importlib.import_module(plugin_name)
        plugin_classes = [
            cls
            for cls in module.__dict__.values()
            if isinstance(cls, type) and issubclass(cls, Plugin) and cls != Plugin
        ]
        if not plugin_classes:
            raise ValueError(f"No valid plugin class found in module {plugin_name}")
        plugin_class = plugin_classes[0]
        plugin = self.instantiate_plugin(plugin_class)
        self.plugins[plugin_name] = plugin

        # 创建并存储插件信息
        plugin_info = PluginInfo(
            name=plugin_class.__name__,
            description=plugin_class.__doc__ or "",
            version="1.0.0",
            author="Internal",
            is_internal=True,
            is_enabled=True,
            metadata=getattr(plugin, "metadata", None),
        )
        self.plugin_infos[plugin_name] = plugin_info
        self.logger.info(f"Internal plugin {plugin_name} loaded successfully")
        return plugin

    def _load_external_plugin(self, plugin_name: str):
        """加载外部插件"""
        from importlib import reload
        from importlib.metadata import entry_points

        # 获取插件的 entry point
        eps = entry_points(group=Plugin.ENTRY_POINT_GROUP)
        plugin_ep = next((ep for ep in eps if ep.name == plugin_name), None)

        if not plugin_ep:
            raise ValueError(f"Unable to find entry point for plugin {plugin_name}")

        try:
            # 尝试重新加载 module
            if plugin_ep.module in sys.modules:
                module = sys.modules[plugin_ep.module]
                self.logger.info(f"Reloading plugin {plugin_name} from {plugin_ep.module}")
                reload(module)
        except Exception as e:
            self.logger.error(f"Failed to reload plugin {plugin_name}: {e}")

        try:
            # 加载插件类
            plugin_class = plugin_ep.load()

            # 检查插件类是否继承自 Plugin
            if not issubclass(plugin_class, Plugin):
                raise TypeError(
                    f"Plugin {plugin_name} must inherit from the Plugin class"
                )

            # 实例化插件并启动
            plugin: Plugin = self.instantiate_plugin(plugin_class)
            self.plugins[plugin_name] = plugin

            self.logger.info(f"Successfully loaded external plugin: {plugin_name}")
            return plugin
        except Exception as e:
            self.logger.error(f"Failed to load external plugin {plugin_name}: {e}")
            raise

    def instantiate_plugin(self, plugin_class):
        """Instantiates a plugin class using dependency injection."""
        self.logger.debug(f"Instantiating plugin class: {plugin_class.__name__}")
        event_bus = self.container.resolve(EventBus)
        with self.container.scoped() as scoped_container:
            scoped_container.register(EventBus, PluginEventBus(event_bus))
            return Inject(scoped_container).create(plugin_class)()

    def load_plugins(self):
        """Initializes all loaded plugins."""
        self.logger.info("Initializing plugins...")
        for plugin_name, plugin in self.plugins.items():
            try:
                plugin.on_load()
                self.logger.info(f"Plugin {plugin.__class__.__name__} initialized")
                self.event_bus.post(PluginLoaded(plugin))
            except Exception as e:
                self.logger.error(
                    f"Failed to initialize plugin {plugin.__class__.__name__}: {e}"
                )

    def start_plugins(self):
        """Starts all loaded plugins."""
        self.logger.info("Starting plugins...")
        for plugin_name, plugin in self.plugins.items():
            try:
                plugin.on_start()
                self.plugin_infos[plugin_name].is_enabled = True
                self.logger.info(f"Plugin {plugin.__class__.__name__} started")
                self.event_bus.post(PluginStarted(plugin))
            except Exception as e:
                self.logger.error(
                    f"Failed to start plugin {plugin.__class__.__name__}: {e}"
                )

    def stop_plugins(self):
        """Stops all loaded plugins."""
        self.logger.info("Stopping plugins...")
        for plugin_name, plugin in self.plugins.items():
            try:
                plugin.on_stop()
                if isinstance(plugin.event_bus, PluginEventBus):
                    plugin.event_bus.unregister_all()
                self.logger.info(f"Plugin {plugin.__class__.__name__} stopped")
                self.event_bus.post(PluginStopped(plugin))
            except Exception as e:
                self.logger.error(
                    f"Failed to stop plugin {plugin.__class__.__name__}: {e}"
                )

    def get_plugin_info(self, plugin_name: str) -> Optional[PluginInfo]:
        """获取插件信息"""
        pass

    def get_all_plugin_infos(self) -> List[PluginInfo]:
        """获取所有插件信息"""
        pass

    async def install_plugin(
        self, package_name: str, version: Optional[str] = None
    ) -> Optional[PluginInfo]:
        """安装插件"""
        pass

    async def uninstall_plugin(self, plugin_name: str) -> bool:
        """卸载插件"""
        pass

    async def enable_plugin(self, plugin_name: str) -> bool:
        """启用插件"""
        pass

    async def disable_plugin(self, plugin_name: str) -> bool:
        """禁用插件"""
        pass

    async def update_plugin(self, plugin_name: str, new_package_name: Optional[str] = None) -> Optional[PluginInfo]:
        """更新插件"""
        pass

    def discover_external_plugins(self):
        """发现并加载所有已安装的外部插件"""
        self.logger.info("Discovering external plugins...")

        from importlib.metadata import distributions

        # 获取所有已安装的包
        for dist in distributions():
            try:
                # 检查包是否包含我们需要的 entry point
                eps = dist.entry_points
                plugin_eps = [ep for ep in eps if ep.group == Plugin.ENTRY_POINT_GROUP]

                if not plugin_eps:
                    continue

                for ep in plugin_eps:
                    try:
                        # 获取插件元数据
                        metadata = {
                            "name": dist.metadata["Name"],
                            "description": dist.metadata.get("Summary", ""),
                            "version": dist.metadata.get("Version", "1.0.0"),
                            "author": dist.metadata.get("Author", "Unknown"),
                        }

                        # 创建插件信息
                        plugin_info = PluginInfo(
                            name=ep.name,
                            package_name=dist.metadata["Name"],
                            description=metadata["description"],
                            version=metadata["version"],
                            author=metadata["author"],
                            is_internal=False,
                            is_enabled=False,
                            metadata=None,
                        )

                        # 存储插件信息
                        self.plugin_infos[ep.name] = plugin_info

                        # 如果插件在启用列表中，则加载它
                        if ep.name in self.config.plugins.enable:
                            self._load_external_plugin(ep.name)

                    except Exception as e:
                        self.logger.error(
                            f"Error processing metadata for plugin {ep.name}: {e}"
                        )

            except Exception as e:
                self.logger.error(
                    f"Error processing package {dist.metadata['Name']}: {e}"
                )
