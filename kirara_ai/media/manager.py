import asyncio
import base64
import hashlib
import json
import shutil
import time
from pathlib import Path
from typing import TYPE_CHECKING, Dict, List, Optional

import aiofiles

from kirara_ai.config.config_loader import CONFIG_FILE, ConfigLoader
from kirara_ai.config.global_config import GlobalConfig
from kirara_ai.ioc.container import DependencyContainer
from kirara_ai.logger import get_logger
from kirara_ai.media.metadata import MediaMetadata
from kirara_ai.media.types.media_type import MediaType
from kirara_ai.media.utils.mime import detect_mime_type

if TYPE_CHECKING:
    from kirara_ai.im.message import MediaMessage
    from kirara_ai.media.media_object import Media


class MediaManager:
    """媒体管理器，负责媒体文件的注册、引用计数和生命周期管理"""
    
    def __init__(self, media_dir: str = "data/media"):
        self.media_dir = Path(media_dir)
        self.metadata_dir = self.media_dir / "metadata"
        self.files_dir = self.media_dir / "files"
        self.metadata_cache: Dict[str, MediaMetadata] = {}
        self.logger = get_logger("MediaManager")
        self._pending_tasks: set[asyncio.Task] = set()
        
        # 确保目录存在
        self.media_dir.mkdir(parents=True, exist_ok=True)
        self.metadata_dir.mkdir(parents=True, exist_ok=True)
        self.files_dir.mkdir(parents=True, exist_ok=True)
        self._cleanup_task = None
        
        # 加载所有元数据
        self._load_all_metadata()
        
    def _load_all_metadata(self) -> None:
        """加载所有媒体元数据"""
        pass
                
    def _save_metadata(self, metadata: MediaMetadata) -> None:
        """保存媒体元数据"""
        metadata_path = self.metadata_dir / f"{metadata.media_id}.json"
        with open(metadata_path, "w", encoding="utf-8") as f:
            json.dump(metadata.to_dict(), f, ensure_ascii=False, indent=2)
        self.metadata_cache[metadata.media_id] = metadata
        
    def _get_file_path(self, media_id: str, format: str) -> Path:
        """获取媒体文件路径"""
        return self.files_dir / f"{media_id}.{format}"
    
    def _create_task(self, coro, name=None, loop=None):
        """创建后台任务并跟踪它"""
        pass
    
    async def _save_file_async(self, data: bytes, target_path: Path):
        """异步保存文件"""
        async with aiofiles.open(target_path, "wb") as f:
            await f.write(data)
    
    async def _download_file_async(self, url: str) -> bytes:
        """异步下载文件"""
        from curl_cffi import AsyncSession, Response

        # 如果 url 是 file:// 开头，则直接返回文件内容
        if url.startswith("file://"):
            async with aiofiles.open(url[7:], "rb") as f:
                return await f.read()
        async with AsyncSession(trust_env=True, timeout=3000) as session:
            resp: Response = await session.get(url)
            if resp.status_code != 200:
                raise ValueError(f"Failed to download file from {url}, status: {resp.status_code}")
            return resp.content
    
    def _download_file_sync(self, url: str) -> bytes:
        """同步下载文件"""
        pass
    
    async def register_media(
        self,
        url: Optional[str] = None,
        path: Optional[str] = None,
        data: Optional[bytes] = None,
        format: Optional[str] = None,
        media_type: Optional[MediaType] = None,
        size: Optional[int] = None,
        source: Optional[str] = None,
        description: Optional[str] = None,
        tags: Optional[List[str]] = None,
        reference_id: Optional[str] = None,
    ) -> str:
        """
        注册媒体（统一方法）

        Args:
            url: 媒体URL
            path: 媒体文件路径
            data: 媒体二进制数据
            format: 媒体格式
            media_type: 媒体类型
            size: 媒体大小
            source: 媒体来源
            description: 媒体描述
            tags: 媒体标签
            reference_id: 引用ID

        Returns:
            str: 媒体ID
        """
        pass
    
    async def register_from_path(
        self, 
        path: str, 
        source: Optional[str] = None,
        description: Optional[str] = None,
        tags: Optional[List[str]] = None,
        reference_id: Optional[str] = None
    ) -> str:
        """从文件路径注册媒体"""
        pass
    
    async def register_from_url(
        self, 
        url: str, 
        source: Optional[str] = None,
        description: Optional[str] = None,
        tags: Optional[List[str]] = None,
        reference_id: Optional[str] = None
    ) -> str:
        """从URL注册媒体"""
        pass
    
    async def register_from_data(
        self, 
        data: bytes,
        format: Optional[str] = None,
        source: Optional[str] = None,
        description: Optional[str] = None,
        tags: Optional[List[str]] = None,
        reference_id: Optional[str] = None,
        media_type: Optional[MediaType] = None
    ) -> str:
        """从二进制数据注册媒体"""
        pass
    
    def add_reference(self, media_id: str, reference_id: str) -> None:
        """添加引用"""
        pass
        
    def remove_reference(self, media_id: str, reference_id: str) -> None:
        """移除引用"""
        pass
    
    def delete_media(self, media_id: str) -> None:
        """删除媒体文件和元数据"""
        pass
    
    def update_metadata(
        self,
        media_id: str,
        source: Optional[str] = None,
        description: Optional[str] = None,
        tags: Optional[List[str]] = None,
        url: Optional[str] = None,
        path: Optional[str] = None
    ) -> None:
        """更新媒体元数据"""
        pass
    
    def add_tags(self, media_id: str, tags: List[str]) -> None:
        """添加标签"""
        pass
    
    def remove_tags(self, media_id: str, tags: List[str]) -> None:
        """移除标签"""
        pass
    
    def get_metadata(self, media_id: str) -> Optional[MediaMetadata]:
        """获取媒体元数据"""
        return self.metadata_cache.get(media_id)
    
    async def ensure_file_exists(self, media_id: str) -> Optional[Path]:
        """确保媒体文件存在，如果不存在则尝试下载或复制"""
        if media_id not in self.metadata_cache:
            return None
        
        metadata = self.metadata_cache[media_id]
        
        # 如果没有格式信息，无法确定文件路径
        if not metadata.format:
            
            # 如果有path，尝试复制并检测格式
            if metadata.path:
                try:
                    file_path = Path(metadata.path)
                    if not file_path.exists():
                        return None
                    
                    _, media_type, format = detect_mime_type(path=str(file_path))
                    
                    # 更新元数据
                    metadata.media_type = media_type
                    metadata.format = format
                    metadata.size = file_path.stat().st_size
                    self._save_metadata(metadata)
                    
                    # 复制文件
                    target_path = self._get_file_path(media_id, format)
                    shutil.copy2(file_path, target_path)
                    
                    return target_path
                except Exception as e:
                    self.logger.error(f"Failed to copy media from path: {metadata.path}, error: {e}")
                    return None
                        # 如果有URL，尝试下载并检测格式
            elif metadata.url:
                try:
                    data = await self._download_file_async(metadata.url)
                    _, media_type, format = detect_mime_type(data=data)
                    
                    # 更新元数据
                    metadata.media_type = media_type
                    metadata.format = format
                    metadata.size = len(data)
                    self._save_metadata(metadata)
                    
                    # 保存文件
                    target_path = self._get_file_path(media_id, format)
                    await self._save_file_async(data, target_path)
                    
                    return target_path
                except Exception as e:
                    self.logger.error(f"Failed to download media from URL: {metadata.url}, error: {e}")
                    return None
                
            return None
        
        # 检查文件是否存在
        file_path = self._get_file_path(media_id, metadata.format)
        if file_path.exists():
            return file_path
        
        # 如果文件不存在，尝试从URL下载
        if metadata.url:
            try:
                data = await self._download_file_async(metadata.url)
                await self._save_file_async(data, file_path)
                return file_path
            except Exception as e:
                self.logger.error(f"Failed to download media from URL: {metadata.url}, error: {e}")
        
        # 如果文件不存在，尝试从path复制
        if metadata.path:
            try:
                source_path = Path(metadata.path)
                if source_path.exists():
                    shutil.copy2(source_path, file_path)
                    return file_path
            except Exception as e:
                self.logger.error(f"Failed to copy media from path: {metadata.path}, error: {e}")
        
        return None
    
    async def get_file_path(self, media_id: str) -> Optional[Path]:
        """获取媒体文件路径，如果文件不存在则尝试下载或复制"""
        if media_id not in self.metadata_cache:
            return None
        
        metadata = self.metadata_cache[media_id]
        
        # 如果有原始路径，直接返回
        if metadata.path and Path(metadata.path).exists():
            return Path(metadata.path)
        
        # 否则确保文件存在并返回
        return await self.ensure_file_exists(media_id)
    
    async def get_data(self, media_id: str) -> Optional[bytes]:
        """获取媒体文件数据"""
        if media_id not in self.metadata_cache:
            return None
        
        metadata = self.metadata_cache[media_id]
        
        # 尝试从文件读取
        file_path = await self.get_file_path(media_id)
        if file_path:
            try:
                async with aiofiles.open(file_path, "rb") as f:
                    return await f.read()
            except Exception as e:
                self.logger.error(f"Failed to read media file: {file_path}, error: {e}")
        
        # 尝试从URL下载
        if metadata.url:
            try:
                return await self._download_file_async(metadata.url)
            except Exception as e:
                self.logger.error(f"Failed to download media from URL: {metadata.url}, error: {e}")
        
        return None
    
    async def get_url(self, media_id: str) -> Optional[str]:
        """获取媒体文件URL"""
        pass
    
    async def get_base64_url(self, media_id: str) -> Optional[str]:
        """获取媒体文件 base64 URL"""
        if media_id not in self.metadata_cache:
            return None
        
        metadata = self.metadata_cache[media_id]
        
        data = await self.get_data(media_id)
        if data and metadata.media_type and metadata.format:
            mime_type = f"{metadata.media_type.value}/{metadata.format}"
            return f"data:{mime_type};base64,{base64.b64encode(data).decode()}"
        
        return None
    

    def search_by_tags(self, tags: List[str], match_all: bool = False) -> List[str]:
        """根据标签搜索媒体"""
        pass
    
    def search_by_description(self, query: str) -> List[str]:
        """根据描述搜索媒体"""
        pass
    
    def search_by_source(self, source: str) -> List[str]:
        """根据来源搜索媒体"""
        pass
    
    def search_by_type(self, media_type: MediaType) -> List[str]:
        """根据媒体类型搜索媒体"""
        pass
    
    def get_all_media_ids(self) -> List[str]:
        """获取所有媒体ID"""
        pass
    
    def cleanup_unreferenced(self) -> int:
        """清理没有引用的媒体文件，返回清理的文件数量"""
        pass
    
    async def create_media_message(self, media_id: str) -> Optional["MediaMessage"]:
        """根据媒体ID创建MediaMessage对象"""
        pass

    def get_media(self, media_id: str) -> Optional["Media"]:
        """获取媒体对象"""
        pass
    
    def __new__(cls, *args, **kwargs) -> "MediaManager":
        if not hasattr(cls, "_instance"):
            print("new MediaManager")
            cls._instance = super(MediaManager, cls).__new__(cls)
        return cls._instance
    
    def setup_cleanup_task(self, container: DependencyContainer):
        """设置清理任务"""
        pass
