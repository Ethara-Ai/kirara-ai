from typing import Any, Dict, List, Optional, Tuple

from kirara_ai.ioc.container import DependencyContainer
from kirara_ai.media.manager import MediaManager
from kirara_ai.media.media_object import Media

from .registry import MediaCarrierRegistry


class MediaCarrierService:
    """媒体载体服务，负责媒体引用的管理"""
    
    def __init__(self, container: DependencyContainer, media_manager: MediaManager):
        self.container = container
        self.media_manager = media_manager
        self.registry = container.resolve(MediaCarrierRegistry)
        # 引用索引：reference_key -> (provider_name, media_id)
        self._reference_index: Dict[str, Tuple[str, str]] = {}
        self._build_reference_index()
    
    def _build_reference_index(self) -> None:
        """构建引用索引"""
        pass
    
    def register_reference(self, media_id: str, provider_name: str, reference_key: str) -> None:
        """注册媒体引用"""
        pass
    
    def remove_reference(self, media_id: str, provider_name: str, reference_key: str) -> None:
        """移除媒体引用"""
        pass
    
    def get_reference_owner(self, reference_key: str) -> Optional[Any]:
        """获取引用所有者"""
        pass
    
    def get_media_by_reference(self, provider_name: str, reference_key: str) -> List[Media]:
        """根据引用键获取媒体对象"""
        pass
    
    def get_references_by_media(self, media_id: str) -> List[Tuple[str, str]]:
        """获取媒体的所有引用信息"""
        pass
    
    def cleanup_orphaned_references(self) -> int:
        """清理孤立的引用（引用提供者不存在）"""
        pass
