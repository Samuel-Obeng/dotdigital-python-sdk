"""API-level exceptions for the Dotdigital SDK."""

from __future__ import annotations

from typing import Any

from dotdigital.exceptions._base import DotdigitalError


class APIError(DotdigitalError):
    """Base exception for API errors (non-2xx responses)."""

    def __init__(
        self,
        message: str,
        status_code: int,
        response_body: Any = None,
    ) -> None:
        self.status_code = status_code
        self.response_body = response_body
        super().__init__(message)


class ValidationError(APIError):
    """400 Bad Request — validation or malformed request."""

    def __init__(self, message: str, response_body: Any = None) -> None:
        super().__init__(message, status_code=400, response_body=response_body)


class AuthenticationError(APIError):
    """401 Unauthorized — invalid or missing credentials."""

    def __init__(self, message: str = "Authentication failed", response_body: Any = None) -> None:
        super().__init__(message, status_code=401, response_body=response_body)


class NotFoundError(APIError):
    """404 Not Found — resource does not exist."""

    def __init__(self, message: str = "Resource not found", response_body: Any = None) -> None:
        super().__init__(message, status_code=404, response_body=response_body)


class ServerError(APIError):
    """5xx Server Error — Dotdigital service error."""

    def __init__(self, message: str = "Server error", status_code: int = 500, response_body: Any = None) -> None:
        super().__init__(message, status_code=status_code, response_body=response_body)
