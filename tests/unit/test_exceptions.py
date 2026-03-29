"""Tests for the exception hierarchy."""

from __future__ import annotations

from dotdigital.exceptions import (
    APIError,
    AuthenticationError,
    DotdigitalError,
    NotFoundError,
    RateLimitError,
    ServerError,
    TransportError,
    ValidationError,
    DotdigitalConnectionError,
    DotdigitalTimeoutError,
)


class TestExceptionHierarchy:
    """Tests that exceptions have the correct inheritance chain."""

    def test_dotdigital_error_is_base(self):
        """DotdigitalError should be the base for all SDK exceptions."""
        error = DotdigitalError("test error")
        assert isinstance(error, Exception)
        assert error.message == "test error"

    def test_api_error_inherits_from_dotdigital_error(self):
        """APIError should inherit from DotdigitalError."""
        error = APIError(message="bad request", status_code=400)
        assert isinstance(error, DotdigitalError)
        assert isinstance(error, Exception)
        assert error.status_code == 400
        assert error.message == "bad request"

    def test_validation_error_inherits_from_api_error(self):
        """ValidationError should inherit from APIError."""
        error = ValidationError(message="invalid field")
        assert isinstance(error, APIError)
        assert isinstance(error, DotdigitalError)
        assert error.status_code == 400

    def test_authentication_error_inherits_from_api_error(self):
        """AuthenticationError should inherit from APIError."""
        error = AuthenticationError()
        assert isinstance(error, APIError)
        assert isinstance(error, DotdigitalError)
        assert error.status_code == 401

    def test_not_found_error_inherits_from_api_error(self):
        """NotFoundError should inherit from APIError."""
        error = NotFoundError()
        assert isinstance(error, APIError)
        assert isinstance(error, DotdigitalError)
        assert error.status_code == 404

    def test_server_error_inherits_from_api_error(self):
        """ServerError should inherit from APIError."""
        error = ServerError()
        assert isinstance(error, APIError)
        assert isinstance(error, DotdigitalError)
        assert error.status_code == 500

    def test_server_error_custom_status_code(self):
        """ServerError should accept a custom status code."""
        error = ServerError(status_code=503)
        assert error.status_code == 503

    def test_rate_limit_error_inherits_from_api_error(self):
        """RateLimitError should inherit from APIError."""
        error = RateLimitError()
        assert isinstance(error, APIError)
        assert isinstance(error, DotdigitalError)
        assert error.status_code == 429

    def test_transport_error_inherits_from_dotdigital_error(self):
        """TransportError should inherit from DotdigitalError."""
        error = TransportError("connection failed")
        assert isinstance(error, DotdigitalError)

    def test_connection_error_inherits_from_transport_error(self):
        """DotdigitalConnectionError should inherit from TransportError."""
        error = DotdigitalConnectionError("refused")
        assert isinstance(error, TransportError)
        assert isinstance(error, DotdigitalError)

    def test_timeout_error_inherits_from_transport_error(self):
        """DotdigitalTimeoutError should inherit from TransportError."""
        error = DotdigitalTimeoutError("timed out")
        assert isinstance(error, TransportError)
        assert isinstance(error, DotdigitalError)


class TestRateLimitErrorAttributes:
    """Tests for RateLimitError specific attributes."""

    def test_has_retry_after(self):
        """RateLimitError should store the retry_after value."""
        error = RateLimitError(retry_after=30.0)
        assert error.retry_after == 30.0

    def test_has_tier(self):
        """RateLimitError should store the tier value."""
        error = RateLimitError(tier="Tier 2")
        assert error.tier == "Tier 2"

    def test_retry_after_defaults_to_none(self):
        """RateLimitError retry_after should default to None."""
        error = RateLimitError()
        assert error.retry_after is None

    def test_tier_defaults_to_none(self):
        """RateLimitError tier should default to None."""
        error = RateLimitError()
        assert error.tier is None

    def test_has_all_attributes(self):
        """RateLimitError should have message, retry_after, tier, and status_code."""
        error = RateLimitError(
            message="Too many requests",
            retry_after=15.0,
            tier="Tier 1",
            response_body={"message": "Too many requests"},
        )
        assert error.message == "Too many requests"
        assert error.retry_after == 15.0
        assert error.tier == "Tier 1"
        assert error.status_code == 429
        assert error.response_body == {"message": "Too many requests"}
