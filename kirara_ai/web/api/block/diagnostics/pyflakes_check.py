import logging
from typing import Any, List

from lsprotocol.types import (CodeAction, CodeActionKind, CodeActionParams, Diagnostic, DiagnosticSeverity, Position,
                              Range, TextEdit, WorkspaceEdit)
from pyflakes import api as pyflakes_api
from pyflakes import messages as pyflakes_messages
from pyflakes import reporter as pyflakes_reporter
from pygls.server import LanguageServer
from pygls.workspace import Document

from .base_diagnostic import BaseDiagnostic

logger = logging.getLogger(__name__)

# 自定义 Reporter 来收集 Pyflakes 的错误/警告并转换为 LSP Diagnostic
class _LspReporter(pyflakes_reporter.Reporter):
    def __init__(self, source_name: str):
        super().__init__(None, None) # 不需要标准输出/错误流
        self.diagnostics: List[Diagnostic] = []
        self._source_name = source_name

    def unexpectedError(self, filename: str, msg: str):
        # Pyflakes 内部错误
        pass

    def syntaxError(self, filename: str, msg: str, lineno: int, offset: int, text: str):
        # 处理 Pyflakes 报告的语法错误
        pass

    def flake(self, message: Any):
        # message 是一个 pyflakes.messages.* 的实例
        pass


class PyflakesDiagnostic(BaseDiagnostic):
    """使用 Pyflakes 检查 Python 代码错误的诊断器 (增强版)"""

    SOURCE_NAME: str = "pyflakes"

    def __init__(self, ls: LanguageServer):
        super().__init__(ls)

    def check(self, doc: Document) -> List[Diagnostic]:
        """
        对文档执行 Pyflakes 检查。
        """
        pass

    def get_code_actions(self, params: CodeActionParams, relevant_diagnostics: List[Diagnostic]) -> List[CodeAction]:
        """
        为 Pyflakes 诊断提供代码操作（快速修复）。
        目前主要实现 "移除未使用的导入"。
        """
        pass
