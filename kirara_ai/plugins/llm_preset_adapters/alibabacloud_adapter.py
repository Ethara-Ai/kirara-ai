from kirara_ai.config.global_config import ModelConfig

from .openai_adapter import OpenAIAdapter, OpenAIConfig
from .utils import guess_qwen_model


class AlibabaCloudConfig(OpenAIConfig):
    api_base: str = "https://dashscope.aliyuncs.com/compatible-mode/v1"


class AlibabaCloudAdapter(OpenAIAdapter):
    def __init__(self, config: AlibabaCloudConfig):
        super().__init__(config)

    async def auto_detect_models(self) -> list[ModelConfig]:
        pass
