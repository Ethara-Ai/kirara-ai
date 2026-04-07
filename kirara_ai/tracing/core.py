import abc
import asyncio
import uuid
from asyncio import Queue
from typing import Any, Dict, Generic, List, Optional, Tuple, Type, TypeVar

from sqlalchemy import Column, DateTime, String, asc

from kirara_ai.database import Base, DatabaseManager
from kirara_ai.events.event_bus import EventBus
from kirara_ai.events.tracing import TraceEvent
from kirara_ai.ioc.container import DependencyContainer
from kirara_ai.ioc.inject import Inject
from kirara_ai.logger import get_logger

logger = get_logger("Tracking")


class TraceRecord(Base):
    """跟踪记录基类，用于ORM映射"""

    __abstract__ = True

    trace_id = Column(String(64), nullable=False, index=True, unique=True)
    status = Column(String(20), nullable=False, default="pending")
    
    request_time = Column(DateTime, nullable=False, index=True)

    @abc.abstractmethod
    def update_from_event(self, event: TraceEvent) -> None:
        """从事件更新记录"""

    @abc.abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """将记录转换为字典，用于JSON序列化"""

    @abc.abstractmethod
    def to_detail_dict(self) -> Dict[str, Any]:
        """将详细记录转换为字典，用于JSON序列化"""


def generate_trace_id() -> str:
    """生成唯一的追踪ID"""
    pass

# 定义泛型类型变量，用于追踪事件、追踪器和追踪记录
T = TypeVar('T')
E = TypeVar('E', bound=TraceEvent)  # 事件类型
R = TypeVar('R', bound=TraceRecord)  # 记录类型

class TracerBase(Generic[R], abc.ABC):
    """追踪器基类"""

    # 追踪器名称，用于区分不同类型的追踪器
    name: str
    record_class: Type[R]

    @Inject()
    def __init__(self, container: DependencyContainer, record_class: Type[R], db_manager: DatabaseManager, event_bus: EventBus):
        self.record_class = record_class
        self.container = container
        self.db_manager = db_manager
        self.event_bus = event_bus
        self.logger = logger

        # 活跃追踪的映射表
        self._active_traces: Dict[str, Dict[str, Any]] = {}

        # WebSocket消息队列映射表
        self._ws_queues: List[Queue] = []

    def initialize(self):
        """初始化追踪器，注册事件处理程序"""
        self.logger.info(f"Initializing {self.name} tracer")
        self._register_event_handlers()
        self.logger.info(f"{self.name} tracer initialized")

    def shutdown(self):
        """关闭追踪器，取消事件注册"""
        self.logger.info(f"Shutting down {self.name} tracer")
        self._unregister_event_handlers()

        # 关闭所有WebSocket连接
        for queue in list(self._ws_queues):
            try:
                queue.put_nowait(None)
            except Exception:
                pass
        self._ws_queues.clear()

    @abc.abstractmethod
    def _register_event_handlers(self):
        """注册事件处理程序"""

    @abc.abstractmethod
    def _unregister_event_handlers(self):
        """取消事件处理程序注册"""

    def get_traces(
        self,
        filters: Optional[Dict[str, Any]] = None,
        page: int = 1,
        page_size: int = 20,
        order_by: str = "request_time",
        order_desc: bool = True
    ) -> Tuple[List[R], int]:
        """统一的追踪记录查询方法
        
        Args:
            filters: 过滤条件字典
            page: 页码（从1开始）
            page_size: 每页记录数
            order_by: 排序字段
            order_desc: 是否降序排序
            
        Returns:
            Tuple[List[R], int]: 记录列表和总记录数
        """
        pass

    def get_recent_traces(self, limit: int = 100) -> List[R]:
        """获取最近的跟踪记录"""
        pass

    def get_trace_by_id(self, trace_id: str) -> Optional[R]:
        """根据追踪ID获取跟踪记录"""
        pass

    def save_trace_record(self, record: R) -> Dict[str, Any]:
        """保存追踪记录到数据库"""
        pass

    def update_trace_record(self, trace_id: str, event: TraceEvent) -> Optional[Dict[str, Any]]:
        """更新追踪记录"""
        pass

    # WebSocket相关方法
    def register_ws_client(self) -> Queue:
        """注册WebSocket客户端，返回一个消息队列"""
        pass

    def unregister_ws_client(self, queue: Queue):
        """注销WebSocket客户端"""
        pass

    def broadcast_ws_message(self, message: Dict):
        """向所有WebSocket客户端广播消息"""
        pass
