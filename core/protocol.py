"""Protocol implementations for different AI providers."""

from abc import ABC, abstractmethod
from typing import Dict, Any
import requests
from .exceptions import APIError, ProtocolError


class Protocol(ABC):
    """Abstract base class for AI protocols."""

    @abstractmethod
    def get_headers(self, api_key: str) -> Dict[str, str]:
        """Return HTTP headers for the protocol."""
        pass

    @abstractmethod
    def get_payload(self, model_id: str, message: str) -> Dict[str, Any]:
        """Return request payload for the protocol."""
        pass

    @abstractmethod
    def parse_response(self, response: requests.Response) -> str:
        """Parse API response and return content."""
        pass


class OpenAIProtocol(Protocol):
    """OpenAI API protocol implementation."""

    def get_headers(self, api_key: str) -> Dict[str, str]:
        return {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}"
        }

    def get_payload(self, model_id: str, message: str) -> Dict[str, Any]:
        return {
            "model": model_id,
            "messages": [{"role": "user", "content": message}],
            "temperature": 0.7
        }

    def parse_response(self, response: requests.Response) -> str:
        result = response.json()
        if "choices" in result and len(result["choices"]) > 0:
            return result["choices"][0]["message"]["content"]
        raise APIError("API 响应格式错误")


class AzureOpenAIProtocol(Protocol):
    """Azure OpenAI API protocol implementation."""

    def get_headers(self, api_key: str) -> Dict[str, str]:
        return {
            "Content-Type": "application/json",
            "api-key": api_key
        }

    def get_payload(self, model_id: str, message: str) -> Dict[str, Any]:
        return {
            "messages": [{"role": "user", "content": message}],
            "temperature": 0.7
        }

    def parse_response(self, response: requests.Response) -> str:
        result = response.json()
        if "choices" in result and len(result["choices"]) > 0:
            return result["choices"][0]["message"]["content"]
        raise APIError("API 响应格式错误")


class ProtocolFactory:
    """Factory for creating protocol instances."""

    _protocols = {
        "OpenAI": OpenAIProtocol,
        "Azure OpenAI": AzureOpenAIProtocol
    }

    @classmethod
    def get_protocol(cls, protocol_name: str) -> Protocol:
        if protocol_name not in cls._protocols:
            raise ProtocolError(f"不支持的协议: {protocol_name}")
        return cls._protocols[protocol_name]()

    @classmethod
    def register_protocol(cls, name: str, protocol_class: type):
        if not issubclass(protocol_class, Protocol):
            raise TypeError("Protocol class must inherit from Protocol")
        cls._protocols[name] = protocol_class