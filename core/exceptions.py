"""Custom exceptions for AI Model Client."""


class AIClientError(Exception):
    """Base exception for AI Client errors."""
    pass


class ValidationError(AIClientError):
    """Raised when validation fails."""
    pass


class APIError(AIClientError):
    """Raised when API call fails."""

    def __init__(self, message: str, status_code: int = None):
        super().__init__(message)
        self.status_code = status_code


class ProtocolError(AIClientError):
    """Raised when protocol is not supported or misconfigured."""
    pass