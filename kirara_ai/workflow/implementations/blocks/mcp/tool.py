from base64 import b64decode
from typing import Annotated, Any, Dict, List

from mcp import types

from kirara_ai.ioc.container import DependencyContainer
from kirara_ai.llm.format import tool
from kirara_ai.llm.format.message import LLMToolResultContent
from kirara_ai.llm.format.tool import CallableWrapper, Tool, ToolCall
from kirara_ai.logger import get_logger
from kirara_ai.mcp_module.manager import MCPServerManager
from kirara_ai.media.manager import MediaManager
from kirara_ai.media.types.media_type import MediaType
from kirara_ai.workflow.core.block import Block, Output
from kirara_ai.workflow.core.block.param import ParamMeta


def get_enabled_mcp_tools(container: DependencyContainer, block: Block) -> List[str]:
    pass


class MCPToolProvider(Block):
    """
    提供MCP工具调用工具

    """
    name = "mcp_tool_provider"
    outputs = {
        "tools": Output("tools", "工具列表", List[Tool], "工具列表")
    }
    container: DependencyContainer

    def __init__(self, enabled_tools: Annotated[List[str], ParamMeta(label="启用工具列表", description="启用工具列表", options_provider=get_enabled_mcp_tools)]):
        self.logger = get_logger("MCPCallTool")
        self.enabled_tools = enabled_tools

    async def _call_tool(self, tool_call: ToolCall) -> LLMToolResultContent:
        """提供MCP工具调用执行回调"""
        pass

    def execute(self) -> Dict[str, Any]:
        """
        提供MCP工具列表

        Returns:
            包含工具列表的字典
        """
        pass

    async def _create_tool_result(self, tool_id: str, tool_name: str, content: list[types.TextContent | types.ImageContent | types.EmbeddedResource]) -> LLMToolResultContent:
        """创建工具调用结果"""
        pass
