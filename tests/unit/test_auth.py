"""Tests for BasicAuth and OAuth2Auth."""

from __future__ import annotations

import httpx
import pytest
import respx

from dotdigital.auth import BasicAuth, OAuth2Auth


class TestBasicAuth:
    """Tests for BasicAuth."""

    def test_creates_httpx_basic_auth(self):
        """BasicAuth should be an instance of httpx.BasicAuth."""
        auth = BasicAuth(username="apiuser@company.com", password="s3cret")
        assert isinstance(auth, httpx.BasicAuth)

    def test_basic_auth_sets_authorization_header(self):
        """BasicAuth should set a proper Authorization header on a request."""
        auth = BasicAuth(username="apiuser@company.com", password="s3cret")
        request = httpx.Request("GET", "https://example.com/test")
        # auth_flow is a generator; send the request through it
        flow = auth.auth_flow(request)
        authed_request = next(flow)
        assert "Authorization" in authed_request.headers
        assert authed_request.headers["Authorization"].startswith("Basic ")


class TestOAuth2Auth:
    """Tests for OAuth2Auth."""

    @respx.mock
    def test_auth_flow_sets_bearer_header(self):
        """OAuth2Auth should fetch a token and set Bearer header."""
        respx.post("https://auth.dotdigital.com/oauth2/token").mock(
            return_value=httpx.Response(
                200,
                json={
                    "access_token": "test-token-abc123",
                    "expires_in": 3600,
                    "token_type": "Bearer",
                },
            )
        )

        auth = OAuth2Auth(client_id="my-client-id", client_secret="my-client-secret")
        request = httpx.Request("GET", "https://r1-api.dotdigital.com/v3/contacts")
        flow = auth.auth_flow(request)
        authed_request = next(flow)

        assert authed_request.headers["Authorization"] == "Bearer test-token-abc123"

    @respx.mock
    def test_auth_flow_reuses_cached_token(self):
        """OAuth2Auth should reuse a cached non-expired token."""
        route = respx.post("https://auth.dotdigital.com/oauth2/token").mock(
            return_value=httpx.Response(
                200,
                json={
                    "access_token": "cached-token",
                    "expires_in": 3600,
                    "token_type": "Bearer",
                },
            )
        )

        auth = OAuth2Auth(client_id="cid", client_secret="csecret")

        # First call fetches the token
        request1 = httpx.Request("GET", "https://example.com/first")
        flow1 = auth.auth_flow(request1)
        next(flow1)

        # Second call should reuse the token, not fetch again
        request2 = httpx.Request("GET", "https://example.com/second")
        flow2 = auth.auth_flow(request2)
        authed_request2 = next(flow2)

        assert authed_request2.headers["Authorization"] == "Bearer cached-token"
        assert route.call_count == 1
