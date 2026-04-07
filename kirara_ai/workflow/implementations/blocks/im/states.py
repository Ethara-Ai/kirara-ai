import asyncio
from typing import Annotated, Any, Dict

from kirara_ai.im.adapter import EditStateAdapter, IMAdapter
from kirara_ai.im.sender import ChatSender
from kirara_ai.ioc.container import DependencyContainer
from kirara_ai.workflow.core.block import Block, Input, ParamMeta


# Toggle edit state
class ToggleEditState(Block):
    name = "toggle_edit_state"
    inputs = {
        "sender": Input("sender", "聊天对象", ChatSender, "要切换编辑状态的聊天对象")
    }
    outputs = {}
    container: DependencyContainer

    def __init__(
        self,
        is_editing: Annotated[
            bool, ParamMeta(label="是否编辑", description="是否切换到编辑状态")
        ],
    ):
        self.is_editing = is_editing

    def execute(self, sender: ChatSender) -> Dict[str, Any]:
        pass
