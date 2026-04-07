import asyncio
import os
from typing import Any, Dict, List, Optional, Union

import jedi
from lsprotocol.types import (TEXT_DOCUMENT_CODE_ACTION, TEXT_DOCUMENT_COMPLETION, TEXT_DOCUMENT_DEFINITION,
                              TEXT_DOCUMENT_DID_CHANGE, TEXT_DOCUMENT_DID_OPEN, TEXT_DOCUMENT_DID_SAVE,
                              TEXT_DOCUMENT_DOCUMENT_SYMBOL, TEXT_DOCUMENT_HOVER, TEXT_DOCUMENT_SIGNATURE_HELP,
                              WORKSPACE_DID_CHANGE_CONFIGURATION, CodeAction, CodeActionParams, CompletionItem,
                              CompletionItemKind, CompletionList, CompletionOptions, CompletionParams, DefinitionParams,
                              Diagnostic, DiagnosticSeverity, DidChangeConfigurationParams, DidChangeTextDocumentParams,
                              DidOpenTextDocumentParams, DidSaveTextDocumentParams, DocumentSymbolParams, Hover,
                              HoverParams, Location, MarkupContent, MarkupKind, MessageType, ParameterInformation,
                              Position, Range, SignatureHelp, SignatureHelpOptions, SignatureHelpParams,
                              SignatureInformation, SymbolInformation, SymbolKind, TextDocumentPositionParams)
from pygls.server import LanguageServer

from kirara_ai.logger import get_logger

from .diagnostics.base_diagnostic import BaseDiagnostic
from .diagnostics.import_check import ImportDiagnostic
from .diagnostics.jedi_syntax_check import JediSyntaxErrorDiagnostic
from .diagnostics.mandatory_function import MandatoryFunctionDiagnostic
from .diagnostics.pyflakes_check import PyflakesDiagnostic

logger = get_logger("LSP")


class QuartWsTransport(asyncio.Transport):
    def __init__(self, queue: asyncio.Queue):
        self._queue = queue

    def write(self, message: str):
        try:
            # put_nowait 通常是线程安全的
            self._queue.put_nowait(message)
        except Exception as e:
            logger.error(
                f"Error putting message into queue: {e}", exc_info=True)

    def close(self):
        pass


class PythonLanguageServer(LanguageServer):
    mandatory_function_checker: Optional[MandatoryFunctionDiagnostic] = None

    def __init__(self, loop: Optional[asyncio.AbstractEventLoop] = None):
        super().__init__("kirara-code-block-lsp", "v0.1", loop=loop)
        self._max_workers = 1
        self.diagnostic_checkers: List[BaseDiagnostic] = []
        self.diagnostic_checkers.append(ImportDiagnostic(self))
        self.diagnostic_checkers.append(JediSyntaxErrorDiagnostic(self))
        self.diagnostic_checkers.append(PyflakesDiagnostic(self))

        logger.info(
            f"Enabled diagnostic checkers: {[c.SOURCE_NAME for c in self.diagnostic_checkers]}")
        self._setup_handlers()

    def configure_mandatory_function_checker(self, config: Dict[str, Any]) -> None:
        """配置必要函数检查器

        Args:
            config: 包含必要函数检查配置的字典
        """
        pass

    def _setup_handlers(self):
        """设置 LSP 方法处理程序"""
        pass

    def _get_script(self, params: Union[TextDocumentPositionParams, CompletionParams, HoverParams, SignatureHelpParams, DefinitionParams]) -> Optional[jedi.Script]:
        """从参数中获取 jedi.Script 对象"""
        try:
            doc_uri = params.text_document.uri
            document = self.workspace.get_document(doc_uri)
            if not document:
                logger.warning(f"文档未在工作区中找到: {doc_uri}")
                return None

            path = document.path
            source = document.source
            position = params.position
            line = position.line + 1
            column = position.character

            script = jedi.Script(
                code=source,
                path=path if path else None,
                project=jedi.Project(os.getcwd())
            )
            return script
        except Exception as e:
            logger.error(f"Error getting jedi.Script: {str(e)}", exc_info=True)
            return None

    def _get_completions(self, params: CompletionParams) -> CompletionList:
        """获取代码补全建议"""
        pass

    def _get_hover(self, params: HoverParams) -> Optional[Hover]:
        """获取悬停信息"""
        pass

    def _get_signature_help(self, params: SignatureHelpParams) -> Optional[SignatureHelp]:
        """获取函数签名帮助"""
        script = self._get_script(params)
        if not script:
            return None

        try:
            position = params.position
            line = position.line + 1
            column = position.character

            signatures = script.get_signatures(line, column)

            if signatures:
                signature_infos = []
                for sig_index, sig in enumerate(signatures):
                    param_infos = []
                    for i, param in enumerate(sig.params):
                        param_doc = param.description
                        param_label = param.name
                        param_info = ParameterInformation(
                            label=param_label,
                            documentation=param_doc
                        )
                        param_infos.append(param_info)

                    sig_label = sig.to_string()

                    sig_info = SignatureInformation(
                        label=sig_label,
                        documentation=sig.docstring(raw=True, fast=False),
                        parameters=param_infos,
                    )
                    signature_infos.append(sig_info)

                if not signature_infos:
                    return None

                active_signature_index = 0
                active_parameter_index = signatures[active_signature_index].index if signatures and signatures[
                    active_signature_index].index is not None else 0

                return SignatureHelp(
                    signatures=signature_infos,
                    active_signature=active_signature_index,
                    active_parameter=active_parameter_index
                )
        except jedi.InternalError as e:
            logger.warning(f"Jedi signature help error: {e}", exc_info=True)
        except Exception as e:
            logger.error(
                f"Error getting function signature: {str(e)}", exc_info=True)

        return None

    def _get_definition(self, params: DefinitionParams) -> List[Location]:
        """获取跳转到定义位置"""
        pass

    def _get_document_symbols(self, params: DocumentSymbolParams) -> List[SymbolInformation]:
        """获取文档中的符号信息 (扁平列表)"""
        pass

    def _map_completion_type(self, type_str: str) -> CompletionItemKind:
        """将 jedi 补全类型映射到 LSP 补全类型"""
        pass

    def _map_symbol_type(self, type_str: str) -> SymbolKind:
        """将 jedi 符号类型映射到 LSP 符号类型"""
        pass

    def _publish_diagnostics(self, ls: LanguageServer, doc_uri: str):
        """运行所有检查并发布诊断信息"""
        pass

    def _get_code_actions(self, params: CodeActionParams) -> Optional[List[CodeAction]]:
        """根据请求的诊断信息生成代码操作"""
        pass
