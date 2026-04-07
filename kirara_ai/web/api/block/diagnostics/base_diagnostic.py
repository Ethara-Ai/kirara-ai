import ast
import logging
from abc import ABC, abstractmethod
from typing import Dict, List, Optional

from lsprotocol.types import CodeAction, CodeActionParams, Diagnostic, DiagnosticSeverity, Position, Range
from pygls.server import LanguageServer
from pygls.workspace import Document

logger = logging.getLogger(__name__)


class BaseDiagnostic(ABC):
    """诊断检查器的抽象基类"""

    SOURCE_NAME: str = "base-diagnostic"  # 每个子类应覆盖此项

    def __init__(self, ls: LanguageServer):
        self.ls = ls

    @abstractmethod
    def check(self, doc: Document) -> List[Diagnostic]:
        """
        对文档执行诊断检查。

        Args:
            doc: 要检查的文档对象。

        Returns:
            诊断信息列表。
        """

    def get_code_actions(self, params: CodeActionParams, relevant_diagnostics: List[Diagnostic]) -> List[CodeAction]:
        """
        为相关的诊断信息生成代码操作（快速修复）。

        Args:
            params: 代码操作请求参数。
            relevant_diagnostics: 与此检查器相关的诊断信息列表。

        Returns:
            代码操作列表。
        """
        pass

    def _create_diagnostic(self, message: str, node: Optional[ast.AST], severity: DiagnosticSeverity, data: Optional[Dict] = None, range_override: Optional[Range] = None) -> Diagnostic:
        """
        辅助函数：根据 AST 节点或显式范围创建 Diagnostic 对象。
        """
        pass

    def _ast_node_to_string(self, node: Optional[ast.AST]) -> str:
        """
        将 AST 注解节点转换为字符串表示。
        (从原 LanguageServer 类移动)
        """
        pass
