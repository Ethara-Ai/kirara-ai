import functools
from typing import Callable

from kirara_ai.llm.format.request import LLMChatRequest
from kirara_ai.llm.format.response import LLMChatResponse
from kirara_ai.tracing.llm_tracer import LLMTracer


def trace_llm_chat(func: Callable):
    
    """装饰器，用于追踪LLM请求"""
    pass
