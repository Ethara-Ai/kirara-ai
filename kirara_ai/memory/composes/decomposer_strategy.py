from datetime import datetime, timedelta
from typing import Any, Dict, List, NamedTuple, Protocol, cast

from kirara_ai.llm.format.message import (LLMChatContentPartType, LLMChatImageContent, LLMChatMessage,
                                          LLMChatTextContent, LLMToolCallContent, LLMToolResultContent, RoleType)
from kirara_ai.logger import get_logger
from kirara_ai.memory.entry import MemoryEntry

from .base import ComposableMessageType
from .xml_helper import XMLHelper

logger = get_logger("DecomposerStrategy")


class ContentInfo(NamedTuple):
    """解析后的内容信息"""
    content_type: str  # 内容类型：text, media, tool_call, tool_result
    start: int  # 开始位置
    end: int  # 结束位置
    text: str  # 原始文本
    metadata: Dict[str, Any] = {}  # 相关元数据


class ContentParseStrategy(Protocol):
    """内容解析策略协议"""
    
    def extract_content(self, content: str, entry: MemoryEntry) -> List[ContentInfo]:
        """提取内容信息"""
        ...
    
    def to_llm_content(self, info: ContentInfo) -> LLMChatContentPartType:
        """转换为LLM内容类型"""
        ...
    
    def to_text(self, info: ContentInfo) -> str:
        """转换为文本形式"""
        ...


class TextContentStrategy:
    """文本内容解析策略"""
    
    def extract_content(self, content: str, entry: MemoryEntry) -> List[ContentInfo]:
        # 提取非标签文本
        pass
    
    def to_llm_content(self, info: ContentInfo) -> LLMChatContentPartType:
        pass
    
    def to_text(self, info: ContentInfo) -> str:
        pass


class MediaContentStrategy:
    """媒体内容解析策略"""
    
    def __init__(self):
        pass
    
    def extract_content(self, content: str, entry: MemoryEntry) -> List[ContentInfo]:
        pass
    
    def to_llm_content(self, info: ContentInfo) -> LLMChatContentPartType:
        pass
    
    def to_text(self, info: ContentInfo) -> str:
        pass


class ToolCallContentStrategy:
    """工具调用内容解析策略"""
    
    def extract_content(self, content: str, entry: MemoryEntry) -> List[ContentInfo]:
        pass
    
    def to_llm_content(self, info: ContentInfo) -> LLMChatContentPartType:
        pass
    
    def to_text(self, info: ContentInfo) -> str:
        pass


class ToolResultContentStrategy:
    """工具结果内容解析策略"""
    
    def extract_content(self, content: str, entry: MemoryEntry) -> List[ContentInfo]:
        pass
    
    def to_llm_content(self, info: ContentInfo) -> LLMChatContentPartType:
        pass
    
    def to_text(self, info: ContentInfo) -> str:
        pass


class ContentParser:
    """内容解析器，整合各种内容处理策略"""
    
    def __init__(self):
        self.strategies: Dict[str, ContentParseStrategy] = {
            "text": TextContentStrategy(),
            "media": MediaContentStrategy(),
            "tool_call": ToolCallContentStrategy(),
            "tool_result": ToolResultContentStrategy()
        }
    
    def parse_content(self, content: str, entry: MemoryEntry) -> List[ContentInfo]:
        """解析内容，返回按位置排序的内容信息列表"""
        pass
    
    def to_llm_message(self, content_infos: List[ContentInfo], role: RoleType) -> List[LLMChatMessage]:
        """将内容信息转换为LLM消息"""
        pass
    
    def to_text(self, content_infos: List[ContentInfo]) -> str:
        """将内容信息转换为文本形式"""
        pass


class DefaultDecomposerStrategy:
    """默认解析策略，将记忆条目转换为文本格式"""
    
    def __init__(self):
        self.content_parser = ContentParser()
    
    def decompose(self, entries: List[MemoryEntry], context: Dict[str, Any]) -> List[ComposableMessageType]:
        pass
    
    def _get_time_str(self, time_diff: timedelta) -> str:
        """获取时间差的字符串表示"""
        pass


class MultiElementDecomposerStrategy:
    """多元素解析策略，将记忆条目还原为原始对象结构"""
    
    def __init__(self):
        self.content_parser = ContentParser()
    
    def decompose(self, entries: List[MemoryEntry], context: Dict[str, Any]) -> List[ComposableMessageType]:
        pass
    
    def _process_entry(self, entry: MemoryEntry) -> List[LLMChatMessage]:
        """处理单个记忆条目，按照内容顺序解析"""
        pass
    
    def _merge_adjacent_messages(self, messages: List[LLMChatMessage]) -> None:
        """
        合并相邻的相同角色消息
        只处理 user 和 assistant 类型， 其他类型不处理
        """
        pass
