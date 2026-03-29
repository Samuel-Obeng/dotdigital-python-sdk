"""Tests for the ResponseHandler."""

from __future__ import annotations

import httpx
import pytest

from dotdigital.exceptions import (
    APIError,
    AuthenticationError,
    NotFoundError,
    RateLimitError,
    ServerError,
    ValidationError,
)
from dotdigital.models.contacts import Contact
from dotdigital.transport._response import ResponseHandler


class TestRaiseForStatus:
    """Tests for ResponseHandler.raise_for_status()."""

    def test_does_nothing_for_200(self):
        """raise_for_status should not raise for a 200 response."""
        response = httpx.Response(200, json={"id": 1})
        # Should not raise
        ResponseHandler.raise_for_status(response)

    def test_does_nothing_for_201(self):
        """raise_for_status should not raise for a 201 response."""
        response = httpx.Response(201, json={"id": 1})
        ResponseHandler.raise_for_status(response)

    def test_raises_validation_error_for_400(self):
        """raise_for_status should raise ValidationError for 400."""
        response = httpx.Response(
            400,
            json={"message": "Invalid email format"},
        )
        with pytest.raises(ValidationError) as exc_info:
            ResponseHandler.raise_for_status(response)
        assert exc_info.value.status_code == 400
        assert "Invalid email format" in exc_info.value.message

    def test_raises_authentication_error_for_401(self):
        """raise_for_status should raise AuthenticationError for 401."""
        response = httpx.Response(
            401,
            json={"message": "Unauthorized"},
        )
        with pytest.raises(AuthenticationError) as exc_info:
            ResponseHandler.raise_for_status(response)
        assert exc_info.value.status_code == 401

    def test_raises_not_found_error_for_404(self):
        """raise_for_status should raise NotFoundError for 404."""
        response = httpx.Response(
            404,
            json={"message": "Contact not found"},
        )
        with pytest.raises(NotFoundError) as exc_info:
            ResponseHandler.raise_for_status(response)
        assert exc_info.value.status_code == 404
        assert "Contact not found" in exc_info.value.message

    def test_raises_rate_limit_error_for_429(self):
        """raise_for_status should raise RateLimitError for 429 with Retry-After."""
        response = httpx.Response(
            429,
            headers={
                "Retry-After": "30",
                "X-RateLimit-Tier": "Tier 1",
            },
            json={"message": "Rate limit exceeded"},
        )
        with pytest.raises(RateLimitError) as exc_info:
            ResponseHandler.raise_for_status(response)
        assert exc_info.value.status_code == 429
        assert exc_info.value.retry_after == 30.0
        assert exc_info.value.tier == "Tier 1"

    def test_raises_server_error_for_500(self):
        """raise_for_status should raise ServerError for 500."""
        response = httpx.Response(
            500,
            json={"message": "Internal server error"},
        )
        with pytest.raises(ServerError) as exc_info:
            ResponseHandler.raise_for_status(response)
        assert exc_info.value.status_code == 500

    def test_raises_server_error_for_503(self):
        """raise_for_status should raise ServerError for 503."""
        response = httpx.Response(
            503,
            json={"message": "Service unavailable"},
        )
        with pytest.raises(ServerError) as exc_info:
            ResponseHandler.raise_for_status(response)
        assert exc_info.value.status_code == 503

    def test_raises_api_error_for_unknown_status(self):
        """raise_for_status should raise APIError for unhandled non-2xx codes."""
        response = httpx.Response(
            418,
            json={"message": "I'm a teapot"},
        )
        with pytest.raises(APIError) as exc_info:
            ResponseHandler.raise_for_status(response)
        assert exc_info.value.status_code == 418

    def test_handles_non_json_body(self):
        """raise_for_status should handle non-JSON response bodies gracefully."""
        response = httpx.Response(
            500,
            text="Internal Server Error",
            headers={"content-type": "text/plain"},
        )
        with pytest.raises(ServerError):
            ResponseHandler.raise_for_status(response)


class TestParseModel:
    """Tests for ResponseHandler.parse_model()."""

    def test_parse_model_returns_correct_type(self):
        """parse_model should return an instance of the given model class."""
        response = httpx.Response(
            200,
            json={
                "id": 42,
                "email": "test@example.com",
                "optInType": "Single",
                "emailType": "Html",
                "status": "Subscribed",
            },
        )
        contact = ResponseHandler.parse_model(response, Contact)
        assert isinstance(contact, Contact)
        assert contact.id == 42
        assert contact.email == "test@example.com"
        assert contact.opt_in_type == "Single"
        assert contact.status == "Subscribed"

    def test_parse_model_list_returns_list(self):
        """parse_model_list should return a list of model instances."""
        response = httpx.Response(
            200,
            json=[
                {"id": 1, "email": "a@example.com"},
                {"id": 2, "email": "b@example.com"},
            ],
        )
        contacts = ResponseHandler.parse_model_list(response, Contact)
        assert len(contacts) == 2
        assert all(isinstance(c, Contact) for c in contacts)
        assert contacts[0].id == 1
        assert contacts[1].email == "b@example.com"


class TestGetRetryAfter:
    """Tests for ResponseHandler.get_retry_after()."""

    def test_extracts_retry_after_integer(self):
        """get_retry_after should parse integer Retry-After headers."""
        response = httpx.Response(429, headers={"Retry-After": "60"})
        assert ResponseHandler.get_retry_after(response) == 60.0

    def test_extracts_retry_after_float(self):
        """get_retry_after should parse float Retry-After headers."""
        response = httpx.Response(429, headers={"Retry-After": "1.5"})
        assert ResponseHandler.get_retry_after(response) == 1.5

    def test_returns_none_when_missing(self):
        """get_retry_after should return None when header is absent."""
        response = httpx.Response(429)
        assert ResponseHandler.get_retry_after(response) is None

    def test_returns_none_for_invalid_value(self):
        """get_retry_after should return None for non-numeric values."""
        response = httpx.Response(429, headers={"Retry-After": "not-a-number"})
        assert ResponseHandler.get_retry_after(response) is None
