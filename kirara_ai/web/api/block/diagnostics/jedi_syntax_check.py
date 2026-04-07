import logging
from typing import List

import jedi
from lsprotocol.types import Diagnostic, DiagnosticSeverity, Position, Range
from pygls.server import LanguageServer
from pygls.workspace import Document

from .base_diagnostic import BaseDiagnostic

logger = logging.getLogger(__name__)


class JediSyntaxErrorDiagnostic(BaseDiagnostic):
    """使用 Jedi 检查 Python 语法错误的诊断器"""

    SOURCE_NAME: str = "syntax-error"

    def __init__(self, ls: LanguageServer):
        super().__init__(ls)

    def check(self, doc: Document) -> List[Diagnostic]:
        """
        对文档执行语法错误检查。

        Args:
            doc: 要检查的文档对象。

        Returns:
            诊断信息列表。
        """
        pass
