import ast
import importlib.util
import logging
import os
from typing import List, Optional, Tuple

from lsprotocol.types import (CodeAction, CodeActionKind, CodeActionParams, Diagnostic, DiagnosticSeverity, Position,
                              Range, TextEdit, WorkspaceEdit)
from pygls.workspace import Document

from .base_diagnostic import BaseDiagnostic

logger = logging.getLogger(__name__)


class ImportDiagnostic(BaseDiagnostic):
    """检查导入语句有效性的诊断器"""

    SOURCE_NAME: str = "import-check"

    def _get_package_context(self, path: Optional[str]) -> Tuple[Optional[str], Optional[str]]:
        """获取文件路径对应的目录和包名"""
        pass

    def check(self, doc: Document) -> List[Diagnostic]:
        """检查导入语句是否有效"""
        pass

    def get_code_actions(self, params: CodeActionParams, relevant_diagnostics: List[Diagnostic]) -> List[CodeAction]:
        """提供删除无效导入的代码操作"""
        pass
