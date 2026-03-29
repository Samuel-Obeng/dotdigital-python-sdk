"""Rate limit exception for the Dotdigital SDK."""

from __future__ import annotations

from dotdigital.exceptions._api import APIError


class RateLimitError(APIError):
    """429 Too Many Requests — rate limit exceeded."""

    def __init__(
        self,
        message: str = "Rate limit exceeded",
        retry_after: float | None = None,
        tier: str | None = None,
        response_body: object = None,
    ) -> None:
        self.retry_after = retry_after
        self.tier = tier
        super().__init__(message, status_code=429, response_body=response_body)
