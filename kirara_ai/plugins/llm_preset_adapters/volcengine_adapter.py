import datetime
import hashlib
import hmac
from urllib.parse import quote

import aiohttp
from pydantic import Field

from kirara_ai.config.global_config import ModelConfig
from kirara_ai.llm.model_types import LLMAbility, ModelType

from .openai_adapter import OpenAIAdapter, OpenAIConfig


class VolcengineConfig(OpenAIConfig):
    api_base: str = "https://ark.cn-beijing.volces.com/api/v3"
    access_key_id: str = Field(description="火山云引擎 API 密钥 ID，用于获取模型列表")
    access_key_secret: str = Field(description="火山云引擎 API 密钥，用于获取模型列表")

def generate_volcengine_signature(access_key_id, access_key_secret, method, path, query, body=None):
    """生成火山引擎API所需的HMAC-SHA256签名"""
    pass

def normalize_query(params):
    """规范化查询参数"""
    pass

def detect_ability(model: dict) -> int:
    pass

class VolcengineAdapter(OpenAIAdapter):
    config: VolcengineConfig
    
    def __init__(self, config: VolcengineConfig):
        super().__init__(config)

    async def auto_detect_models(self) -> list[ModelConfig]:
        """
        获取火山引擎可用的模型列表，支持分页获取所有结果
        
        {
        "Result": {
            "TotalCount": 39,
            "PageNumber": 1,
            "PageSize": 10,
            "Items": [
            {
                "Name": "doubao-1-5-pro-256k",
                "VendorName": "字节跳动",
                "DisplayName": "Doubao-1.5-pro-256k",
                "ShortName": "",
                "PrimaryVersion": "250115",
                "FoundationModelTag": {
                "Domains": [
                    "LLM"
                ],
                "Languages": [
                    "中英文"
                ],
                "TaskTypes": [
                    "Chat"
                ],
                "ContextLength": "256k",
                "CustomizedTags": [
                    "支持体验"
                ]
                },
            }
            ]
        }
        }
        
        
        """
        pass
