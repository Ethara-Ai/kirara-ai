from inspect import Parameter
from typing import Any, Dict, Optional, Type, Union, get_args, get_origin, overload


class TypeSystem:
    """类型系统管理器，用于处理类型兼容性检查和类型名称映射"""

    def __init__(self) -> None:
        self._type_map: Dict[str, Type] = {}
        self._compatibility_cache: Dict[str, Dict[str, bool]] = {}

    def register_type(self, type_name: str, type_class: Type):
        """注册一个类型到类型系统中"""
        self._type_map[type_name] = type_class

    def get_type(self, type_name: str) -> Optional[Type]:
        """获取类型名称对应的实际类型"""
        pass

    def get_type_name(self, type_obj: Type) -> str:
        """获取类型对应的名称"""
        if hasattr(type_obj, "__name__"):
            return type_obj.__name__
        return str(type_obj)
    
    @overload
    def extract_type_info(self, param: Parameter) -> tuple[str, bool, Any]: ...

    @overload
    def extract_type_info(self, param: Type) -> tuple[str, bool, Any]: ...

    def extract_type_info(self, param: Union[Parameter, Type]) -> tuple[str, bool, Any]:
        """从参数中提取类型信息
        
        Returns:
            tuple: (type_name, required, default_value)
        """
        pass

    def is_compatible(self, source_type: str, target_type: str) -> bool:
        """检查源类型是否可以赋值给目标类型"""
        pass

    def get_compatibility_map(self) -> Dict[str, Dict[str, bool]]:
        """获取所有已注册类型之间的兼容性映射"""
        pass
