"""Rate limit tracking for the Dotdigital API."""

from __future__ import annotations

import asyncio
import time
from threading import Lock

import httpx

from dotdigital._constants import (
    RATE_LIMIT_LIMIT_HEADER,
    RATE_LIMIT_REMAINING_HEADER,
    RATE_LIMIT_RESET_HEADER,
    RATE_LIMIT_TIER_HEADER,
)


class RateLimiter:
    """Tracks rate limit state from API response headers.

    Parses X-RateLimit-* headers and provides wait-time calculations.
    """

    def __init__(self) -> None:
        self._remaining: int | None = None
        self._limit: int | None = None
        self._reset: float | None = None
        self._tier: str | None = None
        self._lock = Lock()

    @property
    def remaining(self) -> int | None:
        return self._remaining

    @property
    def tier(self) -> str | None:
        return self._tier

    def update(self, response: httpx.Response) -> None:
        """Update rate limit state from response headers."""
        headers = response.headers
        with self._lock:
            if RATE_LIMIT_REMAINING_HEADER in headers:
                self._remaining = int(headers[RATE_LIMIT_REMAINING_HEADER])
            if RATE_LIMIT_LIMIT_HEADER in headers:
                self._limit = int(headers[RATE_LIMIT_LIMIT_HEADER])
            if RATE_LIMIT_RESET_HEADER in headers:
                self._reset = float(headers[RATE_LIMIT_RESET_HEADER])
            if RATE_LIMIT_TIER_HEADER in headers:
                self._tier = headers[RATE_LIMIT_TIER_HEADER]

    def wait_time(self) -> float:
        """Calculate seconds to wait before next request. Returns 0 if no wait needed."""
        with self._lock:
            if self._remaining is not None and self._remaining <= 0 and self._reset is not None:
                wait = self._reset - time.time()
                return max(0.0, wait)
            return 0.0

    def wait_if_needed(self) -> None:
        """Block until rate limit resets, if necessary."""
        wait = self.wait_time()
        if wait > 0:
            time.sleep(wait)

    async def async_wait_if_needed(self) -> None:
        """Async version: wait until rate limit resets."""
        wait = self.wait_time()
        if wait > 0:
            await asyncio.sleep(wait)
