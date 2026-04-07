import base64
from pathlib import Path
from typing import TYPE_CHECKING, List, Optional

if TYPE_CHECKING:
    from kirara_ai.im.message import MediaMessage
from kirara_ai.media.manager import MediaManager
from kirara_ai.media.metadata import MediaMetadata
from kirara_ai.media.types.media_type import MediaType


class Media:
    """媒体对象，提供更方便的媒体操作接口"""
    
    metadata: MediaMetadata
    
    def __init__(self, media_id: str, media_manager: MediaManager):
        """
        初始化媒体对象
        
        Args:
            media_id: 媒体ID
        """
        self.media_id = media_id
        self._manager = media_manager
        metadata = self._manager.get_metadata(self.media_id)
        assert metadata is not None, f"Media metadata not found for {self.media_id}"
        self.metadata = metadata
    
    @property
    def media_type(self) -> MediaType:
        """获取媒体类型"""
        pass
    
    @property
    def format(self) -> str:
        """获取媒体格式"""
        pass
    
    @property
    def size(self) -> Optional[int]:
        """获取媒体大小"""
        pass
    
    @property
    def description(self) -> Optional[str]:
        """获取媒体描述"""
        pass
    
    @description.setter
    def description(self, value: str) -> None:
        """设置媒体描述"""
        pass
    
    @property
    def tags(self) -> List[str]:
        """获取媒体标签"""
        pass
    
    @property
    def mime_type(self) -> str:
        """获取媒体 MIME 类型"""
        pass
    
    def add_tags(self, tags: List[str]) -> None:
        """添加标签"""
        pass
    
    def remove_tags(self, tags: List[str]) -> None:
        """移除标签"""
        pass
    
    def add_reference(self, reference_id: str) -> None:
        """添加引用"""
        pass
    
    def remove_reference(self, reference_id: str) -> None:
        """移除引用"""
        pass
    
    async def get_file_path(self) -> Path:
        """获取媒体文件路径"""
        path = await self._manager.get_file_path(self.media_id)
        assert path is not None, f"Media file path not found for {self.media_id}"
        return path
    
    async def get_data(self) -> bytes:
        """获取媒体文件数据"""
        data = await self._manager.get_data(self.media_id)
        assert data is not None, f"Media data not found for {self.media_id}"
        return data
    
    async def get_base64(self) -> str:
        """获取媒体文件 base64 编码"""
        data = await self.get_data()
        assert data is not None, "Media data is None"
        return base64.b64encode(data).decode()
    
    async def get_url(self) -> str:
        """获取媒体文件URL"""
        pass
    
    async def get_base64_url(self) -> str:
        """获取媒体文件 base64 URL"""
        return f"data:{self.mime_type};base64,{await self.get_base64()}"
    
    async def create_message(self) -> "MediaMessage":
        """创建媒体消息对象"""
        pass
    
    def __str__(self) -> str:
        metadata = self.metadata
        if metadata:
            return f"Media({metadata.media_id}, type={metadata.media_type}, format={metadata.format})"
        return f"Media({self.media_id}, not found)"
    
    def __repr__(self) -> str:
        return self.__str__() 