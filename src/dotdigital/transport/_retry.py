"""Retry logic with exponential backoff for the Dotdigital SDK."""

from __future__ import annotations

import asyncio
import time

from dotdigital._constants import DEFAULT_MAX_RETRIES, DEFAULT_RETRY_BACKOFF_FACTOR

RETRYABLE_STATUS_CODES = {429, 500, 502, 503, 504}


class RetryHandler:
    """Handles retry decisions and backoff timing."""

    def __init__(
        self,
        max_retries: int = DEFAULT_MAX_RETRIES,
        backoff_factor: float = DEFAULT_RETRY_BACKOFF_FACTOR,
    ) -> None:
        self.max_retries = max_retries
        self.backoff_factor = backoff_factor

    def should_retry(self, status_code: int, attempt: int) -> bool:
        """Determine if the request should be retried."""
        return attempt < self.max_retries and status_code in RETRYABLE_STATUS_CODES

    def get_backoff_time(self, attempt: int, retry_after: float | None = None) -> float:
        """Calculate backoff time for the given attempt.

        Uses retry_after if provided (from 429 headers), otherwise exponential backoff.
        """
        if retry_after is not None and retry_after > 0:
            return retry_after
        return self.backoff_factor * (2**attempt)

    def wait(self, attempt: int, retry_after: float | None = None) -> None:
        """Block for the appropriate backoff duration."""
        time.sleep(self.get_backoff_time(attempt, retry_after))

    async def async_wait(self, attempt: int, retry_after: float | None = None) -> None:
        """Async version: wait for the appropriate backoff duration."""
        await asyncio.sleep(self.get_backoff_time(attempt, retry_after))
