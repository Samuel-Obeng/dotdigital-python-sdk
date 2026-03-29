"""Tests for the RateLimiter."""

from __future__ import annotations

import time

import httpx

from dotdigital.transport._rate_limiter import RateLimiter


class TestRateLimiterUpdate:
    """Tests for RateLimiter.update()."""

    def test_update_parses_all_headers(self):
        """update() should parse all X-RateLimit-* headers from a response."""
        limiter = RateLimiter()
        response = httpx.Response(
            200,
            headers={
                "X-RateLimit-Remaining": "95",
                "X-RateLimit-Limit": "100",
                "X-RateLimit-Reset": "1700000000.0",
                "X-RateLimit-Tier": "Tier 2",
            },
        )
        limiter.update(response)

        assert limiter.remaining == 95
        assert limiter._limit == 100
        assert limiter._reset == 1700000000.0
        assert limiter.tier == "Tier 2"

    def test_update_handles_missing_headers(self):
        """update() should handle responses without rate limit headers."""
        limiter = RateLimiter()
        response = httpx.Response(200)
        limiter.update(response)

        assert limiter.remaining is None
        assert limiter._limit is None
        assert limiter._reset is None
        assert limiter.tier is None

    def test_update_partial_headers(self):
        """update() should handle responses with only some rate limit headers."""
        limiter = RateLimiter()
        response = httpx.Response(
            200,
            headers={"X-RateLimit-Remaining": "10"},
        )
        limiter.update(response)

        assert limiter.remaining == 10
        assert limiter._limit is None


class TestRateLimiterWaitTime:
    """Tests for RateLimiter.wait_time()."""

    def test_wait_time_returns_zero_when_remaining_positive(self):
        """wait_time() should return 0 when remaining > 0."""
        limiter = RateLimiter()
        response = httpx.Response(
            200,
            headers={
                "X-RateLimit-Remaining": "50",
                "X-RateLimit-Reset": str(time.time() + 60),
            },
        )
        limiter.update(response)

        assert limiter.wait_time() == 0.0

    def test_wait_time_returns_zero_when_no_state(self):
        """wait_time() should return 0 when no rate limit state is set."""
        limiter = RateLimiter()
        assert limiter.wait_time() == 0.0

    def test_wait_time_returns_positive_when_exhausted_and_reset_in_future(self):
        """wait_time() should return a positive value when remaining==0 and reset is in the future."""
        limiter = RateLimiter()
        future_reset = time.time() + 30.0
        response = httpx.Response(
            429,
            headers={
                "X-RateLimit-Remaining": "0",
                "X-RateLimit-Reset": str(future_reset),
            },
        )
        limiter.update(response)

        wait = limiter.wait_time()
        assert wait > 0.0
        assert wait <= 30.0

    def test_wait_time_returns_zero_when_reset_in_past(self):
        """wait_time() should return 0 when reset time has already passed."""
        limiter = RateLimiter()
        past_reset = time.time() - 10.0
        response = httpx.Response(
            429,
            headers={
                "X-RateLimit-Remaining": "0",
                "X-RateLimit-Reset": str(past_reset),
            },
        )
        limiter.update(response)

        assert limiter.wait_time() == 0.0
