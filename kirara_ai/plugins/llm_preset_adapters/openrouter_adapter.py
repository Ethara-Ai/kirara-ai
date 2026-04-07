import aiohttp

from kirara_ai.config.global_config import ModelConfig
from kirara_ai.llm.model_types import LLMAbility, ModelType

from .openai_adapter import OpenAIAdapter, OpenAIConfig


class OpenRouterConfig(OpenAIConfig):
    api_base: str = "https://openrouter.ai/api/v1"

class OpenRouterAdapter(OpenAIAdapter):
    def __init__(self, config: OpenRouterConfig):
        super().__init__(config)

    async def auto_detect_models(self) -> list[ModelConfig]:
        pass
