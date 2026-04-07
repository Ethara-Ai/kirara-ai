import random
from typing import Dict, Optional

from kirara_ai.im.message import IMMessage, TextMessage
from kirara_ai.im.sender import ChatSender
from kirara_ai.workflow.core.block import Block
from kirara_ai.workflow.core.block.input_output import Input, Output


class GachaSimulator(Block):
    """抽卡模拟器 block"""

    name = "gacha_simulator"
    inputs = {
        "message": Input("message", "输入消息", IMMessage, "输入消息包含抽卡命令")
    }
    outputs = {
        "response": Output("response", "响应消息", IMMessage, "响应消息包含抽卡结果")
    }

    def __init__(self, rates: Optional[Dict[str, float]] = None):
        # 默认抽卡概率
        self.rates = rates or {"SSR": 0.03, "SR": 0.12, "R": 0.85}  # 3%  # 12%  # 85%

    def _single_pull(self) -> str:
        pass

    def execute(self, message: IMMessage) -> Dict[str, IMMessage]:
        # 解析命令
        pass
