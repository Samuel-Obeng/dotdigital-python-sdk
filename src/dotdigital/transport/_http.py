"""Core HTTP transport layer for the Dotdigital SDK."""

from __future__ import annotations

from typing import Any

import httpx

from dotdigital._constants import DEFAULT_TIMEOUT
from dotdigital._types import Headers, QueryParams
from dotdigital.exceptions._transport import (
    ConnectionError as DotdigitalConnectionError,
)
from dotdigital.exceptions._transport import (
    TimeoutError as DotdigitalTimeoutError,
)
from dotdigital.transport._rate_limiter import RateLimiter
from dotdigital.transport._response import ResponseHandler
from dotdigital.transport._retry import RetryHandler


class HttpTransport:
    """Synchronous HTTP transport with rate limiting and retries."""

    def __init__(
        self,
        base_url: str,
        auth: httpx.Auth,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = 3,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.rate_limiter = RateLimiter()
        self.retry_handler = RetryHandler(max_retries=max_retries)
        self._client = httpx.Client(
            base_url=self.base_url,
            auth=auth,
            timeout=timeout,
            headers={"Accept": "application/json"},
        )

    def request(
        self,
        method: str,
        path: str,
        *,
        params: QueryParams | None = None,
        json: Any = None,
        headers: Headers | None = None,
        content: bytes | None = None,
    ) -> httpx.Response:
        """Execute an HTTP request with rate limiting and retries."""
        # Filter None values from params
        clean_params = {k: v for k, v in (params or {}).items() if v is not None}

        for attempt in range(self.retry_handler.max_retries + 1):
            self.rate_limiter.wait_if_needed()
            try:
                response = self._client.request(
                    method,
                    path,
                    params=clean_params or None,
                    json=json,
                    headers=headers,
                    content=content,
                )
            except httpx.ConnectError as exc:
                raise DotdigitalConnectionError(str(exc)) from exc
            except httpx.TimeoutException as exc:
                raise DotdigitalTimeoutError(str(exc)) from exc

            self.rate_limiter.update(response)

            if self.retry_handler.should_retry(response.status_code, attempt):
                retry_after = ResponseHandler.get_retry_after(response)
                self.retry_handler.wait(attempt, retry_after)
                continue

            ResponseHandler.raise_for_status(response)
            return response

        # Final attempt failed — raise
        ResponseHandler.raise_for_status(response)  # type: ignore[possibly-undefined]
        return response  # type: ignore[possibly-undefined]

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> HttpTransport:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()


class AsyncHttpTransport:
    """Asynchronous HTTP transport with rate limiting and retries."""

    def __init__(
        self,
        base_url: str,
        auth: httpx.Auth,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = 3,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.rate_limiter = RateLimiter()
        self.retry_handler = RetryHandler(max_retries=max_retries)
        self._client = httpx.AsyncClient(
            base_url=self.base_url,
            auth=auth,
            timeout=timeout,
            headers={"Accept": "application/json"},
        )

    async def request(
        self,
        method: str,
        path: str,
        *,
        params: QueryParams | None = None,
        json: Any = None,
        headers: Headers | None = None,
        content: bytes | None = None,
    ) -> httpx.Response:
        """Execute an async HTTP request with rate limiting and retries."""
        clean_params = {k: v for k, v in (params or {}).items() if v is not None}

        for attempt in range(self.retry_handler.max_retries + 1):
            await self.rate_limiter.async_wait_if_needed()
            try:
                response = await self._client.request(
                    method,
                    path,
                    params=clean_params or None,
                    json=json,
                    headers=headers,
                    content=content,
                )
            except httpx.ConnectError as exc:
                raise DotdigitalConnectionError(str(exc)) from exc
            except httpx.TimeoutException as exc:
                raise DotdigitalTimeoutError(str(exc)) from exc

            self.rate_limiter.update(response)

            if self.retry_handler.should_retry(response.status_code, attempt):
                retry_after = ResponseHandler.get_retry_after(response)
                await self.retry_handler.async_wait(attempt, retry_after)
                continue

            ResponseHandler.raise_for_status(response)
            return response

        ResponseHandler.raise_for_status(response)  # type: ignore[possibly-undefined]
        return response  # type: ignore[possibly-undefined]

    async def close(self) -> None:
        await self._client.aclose()

    async def __aenter__(self) -> AsyncHttpTransport:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.close()
