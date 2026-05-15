"""API client for AI Model Client."""

from typing import Optional
import requests
from PyQt6.QtCore import QThread, pyqtSignal
from .protocol import ProtocolFactory
from .exceptions import AIClientError, ValidationError


class AIClient:
    """Main API client for handling AI requests."""

    def __init__(self, protocol_name: str = "OpenAI"):
        self.protocol = ProtocolFactory.get_protocol(protocol_name)
        self.protocol_name = protocol_name

    def call_api(self, url: str, api_key: str, model_id: str,
                 message: str) -> str:
        if not all([url, api_key, model_id, message]):
            raise ValidationError("所有参数都不能为空")

        # 处理 URL，对于 OpenAI 协议自动添加 /chat/completions
        full_url = url
        if self.protocol_name == "OpenAI":
            if not url.endswith("/chat/completions"):
                # 如果 URL 以 /v1 或 /v1/ 结尾，添加 /chat/completions
                if url.endswith("/v1"):
                    full_url = url + "/chat/completions"
                elif url.endswith("/v1/"):
                    full_url = url + "chat/completions"
                elif not url.endswith("/"):
                    full_url = url + "/chat/completions"
                else:
                    full_url = url + "chat/completions"

        headers = self.protocol.get_headers(api_key)
        payload = self.protocol.get_payload(model_id, message)

        response = requests.post(full_url, headers=headers, json=payload)
        response.raise_for_status()

        return self.protocol.parse_response(response)


class AIClientWorker(QThread):
    """Worker thread for asynchronous API calls."""

    response_received = pyqtSignal(str)
    error_occurred = pyqtSignal(str)

    def __init__(self, protocol: str, url: str, api_key: str,
                 model_id: str, message: str):
        super().__init__()
        self.protocol_name = protocol
        self.url = url
        self.api_key = api_key
        self.model_id = model_id
        self.message = message
        self.client: Optional[AIClient] = None

    def run(self):
        try:
            self.client = AIClient(self.protocol_name)
            content = self.client.call_api(
                self.url, self.api_key, self.model_id, self.message
            )
            self.response_received.emit(content)
        except AIClientError as e:
            self.error_occurred.emit(str(e))
        except requests.RequestException as e:
            self.error_occurred.emit(f"网络错误: {str(e)}")
        except Exception as e:
            self.error_occurred.emit(f"未知错误: {str(e)}")