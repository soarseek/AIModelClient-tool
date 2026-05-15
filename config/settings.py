"""Application settings and configuration management."""

from dataclasses import dataclass
from typing import Dict


@dataclass
class APIConfig:
    url: str = ""
    api_key: str = ""
    model_id: str = ""
    protocol: str = "OpenAI"


@dataclass
class AppConfig:
    window_title: str = "AI Model Client"
    window_width: int = 900
    window_height: int = 700


class Settings:
    PROTOCOLS = ["OpenAI", "Azure OpenAI"]
    DEFAULT_PROTOCOL = "OpenAI"

    def __init__(self):
        self.api_config = APIConfig()
        self.app_config = AppConfig()

    def get_api_config(self) -> Dict[str, str]:
        return {
            'url': self.api_config.url,
            'api_key': self.api_config.api_key,
            'model_id': self.api_config.model_id,
            'protocol': self.api_config.protocol
        }

    def update_api_config(self, url: str = None, api_key: str = None,
                          model_id: str = None, protocol: str = None):
        if url is not None:
            self.api_config.url = url
        if api_key is not None:
            self.api_config.api_key = api_key
        if model_id is not None:
            self.api_config.model_id = model_id
        if protocol is not None:
            self.api_config.protocol = protocol

    def validate_api_config(self) -> tuple:
        if not self.api_config.url:
            return False, "模型 URL 不能为空"
        if not self.api_config.api_key:
            return False, "API Key 不能为空"
        if not self.api_config.model_id:
            return False, "模型 ID 不能为空"
        return True, ""


_settings = Settings()


def get_settings() -> Settings:
    return _settings