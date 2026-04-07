import warnings
from inspect import Parameter, signature
from typing import Annotated, Dict, List, Optional, Tuple, Type, get_args, get_origin

from kirara_ai.workflow.core.block import Block
from kirara_ai.workflow.core.block.param import ParamMeta

from .schema import BlockConfig, BlockInput, BlockOutput
from .type_system import TypeSystem


def extract_block_param(param: Parameter, type_system: TypeSystem) -> BlockConfig:
    """
    提取 Block 参数信息，包括类型字符串、标签、是否必需、描述和默认值。
    """
    pass


class BlockRegistry:
    """Block 注册表，用于管理所有已注册的 block"""

    def __init__(self):
        self._blocks = {}
        self._localized_names = {}
        self._type_system = TypeSystem()

    def register(
        self,
        block_id: str,
        group_id: str,
        block_class: Type[Block],
        localized_name: Optional[str] = None,
    ):
        """注册一个 block

        Args:
            block_id: block 的唯一标识
            group_id: 组标识（internal 为框架内置）
            block_class: block 类
            localized_name: 本地化名称
        """
        full_name = f"{group_id}:{block_id}"
        if full_name in self._blocks:
            raise ValueError(f"Block {full_name} already registered")
        self._blocks[full_name] = block_class
        block_class.id = block_id
        if localized_name:
            self._localized_names[full_name] = localized_name
        # 注册 Input 和 Output 类型
        for _, input_info in getattr(block_class, "inputs", {}).items():
            type_name = self._type_system.get_type_name(input_info.data_type)
            self._type_system.register_type(type_name, input_info.data_type)
        for _, output_info in getattr(block_class, "outputs", {}).items():
            type_name = self._type_system.get_type_name(output_info.data_type)
            self._type_system.register_type(type_name, output_info.data_type)

    def get(self, full_name: str) -> Optional[Type[Block]]:
        """获取已注册的 block 类"""
        return self._blocks.get(full_name)

    def get_localized_name(self, block_id: str) -> Optional[str]:
        """获取本地化名称"""
        pass

    def clear(self):
        """清空注册表"""
        self._blocks.clear()
        self._type_system = TypeSystem()

    def get_block_type_name(self, block_class: Type[Block]) -> str:
        """获取 block 的类型名称，优先使用注册名称"""
        # 遍历注册表查找匹配的 block 类
        for full_name, registered_class in self._blocks.items():
            if registered_class == block_class:
                return full_name

        warnings.warn(
            f"Block class {block_class.__name__} is not registered. Using class path instead.",
            UserWarning,
        )
        return f"!!{block_class.__module__}.{block_class.__name__}"

    def get_all_types(self) -> List[Type[Block]]:
        """获取所有已注册的 block 类型"""
        pass

    def extract_block_info(
        self, block_type: Type[Block]
    ) -> Tuple[Dict[str, BlockInput], Dict[str, BlockOutput], Dict[str, BlockConfig]]:
        """
        从 Block 类型中提取输入、输出和配置信息，并使用 BlockInput, BlockOutput, BlockConfig 对象封装。

        Args:
            block_type: Block 的类型。

        Returns:
            包含输入、输出和配置信息的字典。
        """
        pass

    def get_builtin_params(self) -> List[str]:
        """获取内置参数"""
        pass

    def get_type_compatibility_map(self) -> Dict[str, Dict[str, bool]]:
        """获取所有类型的兼容性映射"""
        pass

    def is_type_compatible(self, source_type: str, target_type: str) -> bool:
        """检查源类型是否可以赋值给目标类型"""
        pass
