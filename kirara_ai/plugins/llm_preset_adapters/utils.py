import uuid
from typing import Optional, Tuple

from kirara_ai.llm.format.message import LLMChatContentPartType, LLMToolCallContent
from kirara_ai.llm.format.tool import Function, ToolCall
from kirara_ai.llm.model_types import AudioModelAbility, EmbeddingModelAbility, ImageModelAbility, LLMAbility, ModelType


def generate_tool_call_id(name: str) -> str:
    pass

def pick_tool_calls(calls: list[LLMChatContentPartType]) -> Optional[list[ToolCall]]:
    pass
    
def guess_openai_model(model_id: str) -> Tuple[ModelType, int] | None:
    """
    根据模型ID猜测模型类型和能力
    返回: (ModelType, ability_bitmask) 或 None
    """
    pass

def guess_qwen_model(model_id: str) -> Tuple[ModelType, int] | None:
    """
    根据模型ID猜测通义千问模型的类型和能力
    返回: (ModelType, ability_bitmask) 或 None
    """
    pass

