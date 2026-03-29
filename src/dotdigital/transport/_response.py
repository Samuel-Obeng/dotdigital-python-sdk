"""Response handling and error mapping for the Dotdigital SDK."""

from __future__ import annotations

from typing import TypeVar

import httpx
from pydantic import BaseModel

from dotdigital.exceptions._api import (
    APIError,
    AuthenticationError,
    NotFoundError,
    ServerError,
    ValidationError,
)
from dotdigital.exceptions._rate_limit import RateLimitError

T = TypeVar("T", bound=BaseModel)


class ResponseHandler:
    """Parses API responses, maps errors, and deserializes models."""

    @staticmethod
    def get_retry_after(response: httpx.Response) -> float | None:
        """Extract Retry-After value from response headers."""
        value = response.headers.get("Retry-After")
        if value is not None:
            try:
                return float(value)
            except ValueError:
                return None
        return None

    @staticmethod
    def raise_for_status(response: httpx.Response) -> None:
        """Raise an appropriate exception for non-2xx responses."""
        if response.is_success:
            return

        status = response.status_code
        try:
            body = response.json()
        except Exception:
            body = response.text

        message = ""
        if isinstance(body, dict):
            message = body.get("message", "") or body.get("Message", "") or str(body)
        else:
            message = str(body)

        if status == 400:
            raise ValidationError(message=message, response_body=body)
        if status == 401:
            raise AuthenticationError(message=message, response_body=body)
        if status == 404:
            raise NotFoundError(message=message, response_body=body)
        if status == 429:
            retry_after = ResponseHandler.get_retry_after(response)
            tier = response.headers.get("X-RateLimit-Tier")
            raise RateLimitError(message=message, retry_after=retry_after, tier=tier, response_body=body)
        if status >= 500:
            raise ServerError(message=message, status_code=status, response_body=body)

        raise APIError(message=message, status_code=status, response_body=body)

    @staticmethod
    def parse_model(response: httpx.Response, model_class: type[T]) -> T:
        """Parse the response JSON into a pydantic model."""
        return model_class.model_validate(response.json())

    @staticmethod
    def parse_model_list(response: httpx.Response, model_class: type[T]) -> list[T]:
        """Parse the response JSON array into a list of pydantic models."""
        return [model_class.model_validate(item) for item in response.json()]

    @staticmethod
    def parse_json(response: httpx.Response) -> object:
        """Return the raw parsed JSON from the response."""
        return response.json()
