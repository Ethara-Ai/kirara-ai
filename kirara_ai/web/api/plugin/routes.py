from functools import lru_cache

import aiohttp
from packaging.version import Version
from quart import Blueprint, g, jsonify, request

from kirara_ai.config.config_loader import CONFIG_FILE, ConfigLoader
from kirara_ai.config.global_config import GlobalConfig
from kirara_ai.logger import get_logger
from kirara_ai.plugin_manager.plugin_loader import PluginLoader
from kirara_ai.web.api.system.utils import get_installed_version

from ...auth.middleware import require_auth
from .models import InstallPluginRequest, PluginList, PluginResponse

plugin_bp = Blueprint("plugin", __name__)

logger = get_logger("WebServer")

@lru_cache(maxsize=1)
def get_meta_params() -> dict:
    """获取元参数"""
    pass


def is_upgradable(installed_version: str, market_version: str) -> bool:
    """检查插件是否可升级"""
    pass


async def fetch_from_market(path: str, params: dict | None = None) -> dict:
    """从插件市场获取数据的通用方法"""
    pass


async def enrich_plugin_data(plugins: list, loader: PluginLoader) -> list:
    """为插件数据添加安装状态和可升级状态"""
    pass


@plugin_bp.route("/v1/search", methods=["GET"])
@require_auth
async def search_plugins():
    """搜索插件市场"""
    pass


@plugin_bp.route("/v1/info/<plugin_name>", methods=["GET"])
@require_auth
async def get_market_plugin_info(plugin_name: str):
    """获取插件市场中插件的详细信息"""
    pass


@plugin_bp.route("/plugins", methods=["GET"])
@require_auth
async def list_plugins():
    """获取所有已安装的插件列表"""
    pass


@plugin_bp.route("/plugins/<plugin_name>", methods=["GET"])
@require_auth
async def get_plugin_details(plugin_name: str):
    """获取已安装插件的详细信息"""
    pass


@plugin_bp.route("/plugins", methods=["POST"])
@require_auth
async def install_plugin():
    """安装新插件"""
    pass


@plugin_bp.route("/plugins/<plugin_name>", methods=["DELETE"])
@require_auth
async def uninstall_plugin(plugin_name: str):
    """卸载插件"""
    pass


@plugin_bp.route("/plugins/<plugin_name>/enable", methods=["POST"])
@require_auth
async def enable_plugin(plugin_name: str):
    """启用插件"""
    pass


@plugin_bp.route("/plugins/<plugin_name>/disable", methods=["POST"])
@require_auth
async def disable_plugin(plugin_name: str):
    """禁用插件"""
    pass


@plugin_bp.route("/plugins/<plugin_name>", methods=["PUT"])
@require_auth
async def update_plugin(plugin_name: str):
    """更新插件到最新版本"""
    pass
