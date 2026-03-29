"""Tests for the RetryHandler."""

from __future__ import annotations

from dotdigital.transport._retry import RetryHandler


class TestShouldRetry:
    """Tests for RetryHandler.should_retry()."""

    def test_returns_true_for_429(self):
        """should_retry returns True for 429 Too Many Requests."""
        handler = RetryHandler(max_retries=3)
        assert handler.should_retry(429, attempt=0) is True

    def test_returns_true_for_500(self):
        """should_retry returns True for 500 Internal Server Error."""
        handler = RetryHandler(max_retries=3)
        assert handler.should_retry(500, attempt=0) is True

    def test_returns_true_for_502(self):
        """should_retry returns True for 502 Bad Gateway."""
        handler = RetryHandler(max_retries=3)
        assert handler.should_retry(502, attempt=0) is True

    def test_returns_true_for_503(self):
        """should_retry returns True for 503 Service Unavailable."""
        handler = RetryHandler(max_retries=3)
        assert handler.should_retry(503, attempt=0) is True

    def test_returns_true_for_504(self):
        """should_retry returns True for 504 Gateway Timeout."""
        handler = RetryHandler(max_retries=3)
        assert handler.should_retry(504, attempt=0) is True

    def test_returns_false_for_200(self):
        """should_retry returns False for 200 OK."""
        handler = RetryHandler(max_retries=3)
        assert handler.should_retry(200, attempt=0) is False

    def test_returns_false_for_400(self):
        """should_retry returns False for 400 Bad Request."""
        handler = RetryHandler(max_retries=3)
        assert handler.should_retry(400, attempt=0) is False

    def test_returns_false_for_401(self):
        """should_retry returns False for 401 Unauthorized."""
        handler = RetryHandler(max_retries=3)
        assert handler.should_retry(401, attempt=0) is False

    def test_returns_false_for_404(self):
        """should_retry returns False for 404 Not Found."""
        handler = RetryHandler(max_retries=3)
        assert handler.should_retry(404, attempt=0) is False

    def test_returns_false_when_attempt_equals_max_retries(self):
        """should_retry returns False when attempt >= max_retries."""
        handler = RetryHandler(max_retries=3)
        assert handler.should_retry(500, attempt=3) is False

    def test_returns_false_when_attempt_exceeds_max_retries(self):
        """should_retry returns False when attempt > max_retries."""
        handler = RetryHandler(max_retries=3)
        assert handler.should_retry(500, attempt=5) is False


class TestGetBackoffTime:
    """Tests for RetryHandler.get_backoff_time()."""

    def test_exponential_backoff_without_retry_after(self):
        """get_backoff_time uses exponential backoff when retry_after is None."""
        handler = RetryHandler(max_retries=3, backoff_factor=0.5)
        assert handler.get_backoff_time(0) == 0.5   # 0.5 * 2^0
        assert handler.get_backoff_time(1) == 1.0    # 0.5 * 2^1
        assert handler.get_backoff_time(2) == 2.0    # 0.5 * 2^2
        assert handler.get_backoff_time(3) == 4.0    # 0.5 * 2^3

    def test_uses_retry_after_when_provided(self):
        """get_backoff_time should prefer retry_after over exponential backoff."""
        handler = RetryHandler(max_retries=3, backoff_factor=0.5)
        assert handler.get_backoff_time(0, retry_after=10.0) == 10.0
        assert handler.get_backoff_time(2, retry_after=5.5) == 5.5

    def test_ignores_zero_retry_after(self):
        """get_backoff_time falls back to exponential backoff when retry_after is 0."""
        handler = RetryHandler(max_retries=3, backoff_factor=0.5)
        # retry_after=0 is not > 0, so falls back to exponential
        assert handler.get_backoff_time(1, retry_after=0) == 1.0

    def test_ignores_negative_retry_after(self):
        """get_backoff_time falls back to exponential backoff when retry_after is negative."""
        handler = RetryHandler(max_retries=3, backoff_factor=0.5)
        assert handler.get_backoff_time(1, retry_after=-5.0) == 1.0
