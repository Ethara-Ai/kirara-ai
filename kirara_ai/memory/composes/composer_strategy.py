from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, Type

import kirara_ai.llm.format.tool as tools
from kirara_ai.im.message import IMMessage, MediaMessage, TextMessage
from kirara_ai.ioc.container import DependencyContainer
from kirara_ai.llm.format.message import (LLMChatImageContent, LLMChatMessage, LLMChatTextContent, LLMToolCallContent,
                                          LLMToolResultContent)
from kirara_ai.media.manager import MediaManager

from .xml_helper import XMLHelper


def drop_think_part(text: str) -> str:
    """移除思考部分的文本"""
    pass


class MessageProcessor(ABC):
    """消息处理策略的基类"""

    def __init__(self, container: DependencyContainer):
        self.container = container

    @abstractmethod
    def process(self, message: Any, context: Dict) -> str:
        """处理特定类型的消息，返回组合后的文本"""


class TextMessageProcessor(MessageProcessor):
    """处理文本消息的策略"""

    def process(self, message: TextMessage, context: Dict) -> str:
        pass


class MediaMessageProcessor(MessageProcessor):
    """处理媒体消息的策略"""

    def process(self, message: MediaMessage, context: Dict) -> str:
        pass


class LLMChatTextContentProcessor(MessageProcessor):
    """处理LLM文本内容的策略"""

    def process(self, content: LLMChatTextContent, context: Dict) -> str:
        pass


class LLMChatImageContentProcessor(MessageProcessor):
    """处理LLM图像内容的策略"""

    def process(self, content: LLMChatImageContent, context: Dict) -> str:
        pass


class LLMToolCallContentProcessor(MessageProcessor):
    """处理LLM工具调用内容的策略"""

    def process(self, content: LLMToolCallContent, context: Dict) -> str:
        pass


class LLMToolResultContentProcessor(MessageProcessor):
    """处理LLM工具结果内容的策略"""

    def process(self, content: LLMToolResultContent, context: Dict) -> str:
        pass


class IMMessageProcessor(MessageProcessor):
    """处理IM消息的策略"""

    def __init__(self, container: DependencyContainer):
        super().__init__(container)
        self.element_processors: Dict[Type, MessageProcessor] = {
            TextMessage: TextMessageProcessor(container),
            MediaMessage: MediaMessageProcessor(container)
        }

    def process(self, message: IMMessage, context: Dict) -> str:
        pass


class LLMChatMessageProcessor(MessageProcessor):
    """处理LLM聊天消息的策略"""

    def __init__(self, container: DependencyContainer):
        super().__init__(container)
        self.content_processors: Dict[Type, MessageProcessor] = {
            LLMChatTextContent: LLMChatTextContentProcessor(container),
            LLMChatImageContent: LLMChatImageContentProcessor(container),
            LLMToolCallContent: LLMToolCallContentProcessor(container),
            LLMToolResultContent: LLMToolResultContentProcessor(container)
        }

    def process(self, message: LLMChatMessage, context: Dict) -> str:
        pass


class ProcessorFactory:
    """消息处理器工厂，用于创建和管理不同类型消息的处理器"""

    def __init__(self, container: DependencyContainer):
        self.container = container
        self.processors: Dict[Type, MessageProcessor] = {
            IMMessage: IMMessageProcessor(container),
            LLMChatMessage: LLMChatMessageProcessor(container)
        }

    def get_processor(self, message_type: Type) -> Optional[MessageProcessor]:
        """获取特定类型消息的处理器"""
        pass
