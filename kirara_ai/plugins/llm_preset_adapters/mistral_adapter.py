import aiohttp

from kirara_ai.llm.adapter import AutoDetectModelsProtocol

from .openai_adapter import OpenAIAdapter, OpenAIConfig


class MistralConfig(OpenAIConfig):
    api_base: str = "https://api.mistral.ai/v1"


class MistralAdapter(OpenAIAdapter, AutoDetectModelsProtocol):
    def __init__(self, config: MistralConfig):
        super().__init__(config)

    async def auto_detect_models(self) -> list[str]:
        # Mistral API 响应格式:
        # {
        #   "object": "list",
        #   "data": [
        #     {
        #       "id": "string",
        #       "object": "model",
        #       "created": 0,
        #       "owned_by": "mistralai",
        #       "capabilities": {
        #         "completion_chat": true,
        #         "completion_fim": false,
        #         "function_calling": true,
        #         "fine_tuning": false,
        #         "vision": false
        #       },
        #       "name": "string",
        #       ...
        #     }
        #   ]
        # }
        pass
