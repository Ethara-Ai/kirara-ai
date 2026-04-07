import asyncio

from quart import Blueprint, Response, g, request

from kirara_ai.config.config_loader import CONFIG_FILE, ConfigLoader
from kirara_ai.config.global_config import GlobalConfig
from kirara_ai.web.auth.middleware import require_auth

from .frpc_manager import FrpcManager
from .models import FrpcConfigUpdate, FrpcDownloadProgress, FrpcStatus

frpc_bp = Blueprint("frpc", __name__)


@frpc_bp.route("/status", methods=["GET"])
@require_auth
async def get_status():
    """获取 FRPC 状态"""
    frpc_manager: FrpcManager = g.frpc_manager
    config: GlobalConfig = g.container.resolve(GlobalConfig)
    
    is_running, version, remote_url, error_message, download_progress = frpc_manager.get_status()
    is_installed = frpc_manager.is_installed()
    
    return FrpcStatus(
        is_running=is_running,
        is_installed=is_installed,
        config=config.frpc,
        version=version,
        remote_url=remote_url,
        error_message=error_message,
        download_progress=download_progress
    ).model_dump()


@frpc_bp.route("/config", methods=["POST"])
@require_auth
async def update_config():
    """更新 FRPC 配置"""
    pass


@frpc_bp.route("/start", methods=["POST"])
@require_auth
async def start_frpc():
    """启动 FRPC"""
    frpc_manager: FrpcManager = g.frpc_manager
    config: GlobalConfig = g.container.resolve(GlobalConfig)
    
    # 更新配置中的启用状态
    config.frpc.enable = True
    
    # 保存配置
    ConfigLoader.save_config_with_backup(CONFIG_FILE, config)
    
    # 启动 frpc
    success = frpc_manager.start_frpc(config.web.port)
    
    # 返回最新状态
    is_running, version, remote_url, error_message, download_progress = frpc_manager.get_status()
    is_installed = frpc_manager.is_installed()
    
    return FrpcStatus(
        is_running=is_running,
        is_installed=is_installed,
        config=config.frpc,
        version=version,
        remote_url=remote_url,
        error_message=error_message,
        download_progress=download_progress
    ).model_dump()


@frpc_bp.route("/stop", methods=["POST"])
@require_auth
async def stop_frpc():
    """停止 FRPC"""
    frpc_manager: FrpcManager = g.frpc_manager
    config: GlobalConfig = g.container.resolve(GlobalConfig)
    
    # 更新配置中的启用状态
    config.frpc.enable = False
    
    # 保存配置
    ConfigLoader.save_config_with_backup(CONFIG_FILE, config)
    
    # 停止 frpc
    success = frpc_manager.stop_frpc()
    
    # 返回最新状态
    is_running, version, remote_url, error_message, download_progress = frpc_manager.get_status()
    is_installed = frpc_manager.is_installed()
    
    return FrpcStatus(
        is_running=is_running,
        is_installed=is_installed,
        config=config.frpc,
        version=version,
        remote_url=remote_url,
        error_message=error_message,
        download_progress=download_progress
    ).model_dump()

@frpc_bp.route("/download", methods=["GET"])
@require_auth
async def download_frpc():
    """下载 FRPC 并通过 SSE 返回进度"""
    pass
