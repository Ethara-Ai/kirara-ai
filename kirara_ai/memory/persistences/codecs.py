import json
from datetime import datetime
from types import FunctionType

from kirara_ai.im.sender import ChatSender, ChatType
from kirara_ai.logger import get_logger


class MemoryJSONEncoder(json.JSONEncoder):
    def default(self, obj):
        pass


def memory_json_decoder(obj):
    pass
