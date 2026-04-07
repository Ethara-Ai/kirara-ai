from typing import Any, Dict, List

from kirara_ai.im.message import IMMessage, TextMessage
from kirara_ai.im.sender import ChatSender
from kirara_ai.ioc.container import DependencyContainer
from kirara_ai.workflow.core.block import Block, Output
from kirara_ai.workflow.core.dispatch.models.dispatch_rules import RuleGroup
from kirara_ai.workflow.core.dispatch.registry import DispatchRuleRegistry


def _format_rule_condition(rule_type: str, config: Dict[str, Any]) -> str:
    """格式化单个规则的条件描述"""
    pass


def _format_rule_group(group: RuleGroup) -> str:
    """格式化规则组的条件描述"""
    pass


class GenerateHelp(Block):
    """生成帮助信息 block"""

    name = "generate_help"
    inputs = {}  # 不需要输入
    outputs = {"response": Output("response", "帮助信息", IMMessage, "帮助信息")}
    container: DependencyContainer

    def execute(self) -> Dict[str, Any]:
        # 从容器获取调度规则注册表
        pass
