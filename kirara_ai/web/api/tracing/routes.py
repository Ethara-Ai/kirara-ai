import asyncio
import json

from quart import Blueprint, g, jsonify, request, websocket

from kirara_ai.internal import shutdown_event
from kirara_ai.ioc.container import DependencyContainer
from kirara_ai.logger import get_logger
from kirara_ai.tracing.llm_tracer import LLMTracer
from kirara_ai.tracing.manager import TracingManager
from kirara_ai.web.auth.middleware import require_auth
from kirara_ai.web.auth.services import AuthService

tracing_bp = Blueprint("tracing", __name__, url_prefix="/api/tracing")

logger = get_logger("Tracing-API")


@tracing_bp.route("/types", methods=["GET"])
@require_auth
async def get_trace_types():
    """获取所有可用的追踪器类型"""
    pass


@tracing_bp.route("/llm/traces", methods=["POST"])
@require_auth
async def get_llm_traces():
    """获取LLM追踪记录，支持筛选和分页"""
    pass


@tracing_bp.route("/llm/detail/<trace_id>", methods=["GET"])
@require_auth
async def get_llm_trace_detail(trace_id: str):
    """获取特定LLM请求的详细信息"""
    pass


@tracing_bp.route("/llm/statistics", methods=["GET"])
@require_auth
async def get_llm_statistics():
    """获取LLM统计信息"""
    pass


@tracing_bp.websocket("/ws")
async def tracing_ws():
    """WebSocket接口，用于实时推送追踪日志"""
    pass
