import base64
from typing import Any, Dict, Optional

import requests

from kirara_ai.im.message import ImageMessage
from kirara_ai.workflow.core.block import Block
from kirara_ai.workflow.core.block.input_output import Input, Output


class SimpleStableDiffusionWebUI(Block):
    name = "simple_stable_diffusion_webui"
    inputs = {
        "prompt": Input("prompt", "提示", str, "提示"),
        "negative_prompt": Input("negative_prompt", "负面提示", str, "负面提示"),
    }
    outputs = {"image": Output("image", "图片", ImageMessage, "生成的图片")}

    def __init__(
        self,
        api_url: str,
        *,
        steps: int = 20,
        sampler_index: str = "Euler a",
        cfg_scale: float = 7.0,
        width: int = 512,
        height: int = 512,
        ckpt_name: Optional[str] = None,
        clip_skip: int = 1,
    ):
        self.api_url = api_url
        self.steps = steps
        self.sampler_index = sampler_index
        self.cfg_scale = cfg_scale
        self.width = width
        self.height = height
        self.ckpt_name = ckpt_name
        self.clip_skip = clip_skip

    def execute(self, prompt: str, negative_prompt: str) -> Dict[str, Any]:
        pass
