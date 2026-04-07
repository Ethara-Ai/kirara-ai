import aiohttp

from .openai_adapter import OpenAIAdapter, OpenAIConfig


class SiliconFlowConfig(OpenAIConfig):
    api_base: str = "https://api.siliconflow.cn/v1"


class SiliconFlowAdapter(OpenAIAdapter):
    def __init__(self, config: SiliconFlowConfig):
        super().__init__(config)
    
    async def auto_detect_models(self) -> list[str]:
        pass
