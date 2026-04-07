from datetime import datetime
from typing import Any, Dict, List, Optional, Union

from kirara_ai.im.message import IMMessage
from kirara_ai.im.sender import ChatSender
from kirara_ai.llm.format.message import LLMChatMessage
from kirara_ai.llm.format.response import Message
from kirara_ai.logger import get_logger
from kirara_ai.memory.entry import MemoryEntry

from .base import ComposableMessageType, MemoryComposer, MemoryDecomposer
from .composer_strategy import ProcessorFactory
from .decomposer_strategy import DefaultDecomposerStrategy, MultiElementDecomposerStrategy


class DefaultMemoryComposer(MemoryComposer):
    def __init__(self):
        self.processor_factory = None
    
    def compose(
        self, sender: Optional[ChatSender], message: List[ComposableMessageType]
    ) -> MemoryEntry:
        # 延迟初始化，确保 container 已被设置
        pass


class DefaultMemoryDecomposer(MemoryDecomposer):
    def __init__(self):
        self.strategy = None
    
    def decompose(self, entries: List[MemoryEntry]) -> List[ComposableMessageType]:
        # 延迟初始化，确保 container 已被设置
        pass


class MultiElementDecomposer(MemoryDecomposer):
    logger = get_logger("MultiElementDecomposer")
    
    def __init__(self):
        self.strategy = None
    
    def decompose(self, entries: List[MemoryEntry]) -> List[Union[IMMessage, LLMChatMessage, Message, str]]:
        # 延迟初始化，确保 container 已被设置
        pass
