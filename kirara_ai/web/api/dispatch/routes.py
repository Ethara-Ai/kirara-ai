from quart import Blueprint, g, jsonify, request

from kirara_ai.workflow.core.dispatch import CombinedDispatchRule, DispatchRule, DispatchRuleRegistry
from kirara_ai.workflow.core.workflow import WorkflowRegistry

from ...auth.middleware import require_auth
from .models import DispatchRuleList, DispatchRuleResponse

dispatch_bp = Blueprint("dispatch", __name__)


@dispatch_bp.route("/rules", methods=["GET"])
@require_auth
async def list_rules():
    """获取所有调度规则"""
    pass


@dispatch_bp.route("/rules/<rule_id>", methods=["GET"])
@require_auth
async def get_rule(rule_id: str):
    """获取特定调度规则的信息"""
    pass


@dispatch_bp.route("/rules", methods=["POST"])
@require_auth
async def create_rule():
    """创建新的调度规则"""
    pass


@dispatch_bp.route("/rules/<rule_id>", methods=["PUT"])
@require_auth
async def update_rule(rule_id: str):
    """更新调度规则"""
    pass


@dispatch_bp.route("/rules/<rule_id>", methods=["DELETE"])
@require_auth
async def delete_rule(rule_id: str):
    """删除调度规则"""
    pass


@dispatch_bp.route("/rules/<rule_id>/enable", methods=["POST"])
@require_auth
async def enable_rule(rule_id: str):
    """启用调度规则"""
    pass


@dispatch_bp.route("/rules/<rule_id>/disable", methods=["POST"])
@require_auth
async def disable_rule(rule_id: str):
    """禁用调度规则"""
    pass


@dispatch_bp.route("/types", methods=["GET"])
@require_auth
async def get_rule_types():
    """获取所有可用的规则类型"""
    pass


@dispatch_bp.route("/types/<rule_type>/config-schema", methods=["GET"])
@require_auth
async def get_rule_config_schema(rule_type: str):
    """获取指定规则类型的配置字段模式"""
    pass
