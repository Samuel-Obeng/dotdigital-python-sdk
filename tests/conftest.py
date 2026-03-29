"""Shared fixtures for Dotdigital SDK tests."""

from __future__ import annotations

import pytest

from dotdigital.auth import BasicAuth
from dotdigital.transport import HttpTransport, AsyncHttpTransport


V2_BASE_URL = "https://r1-api.dotdigital.com/v2"
V3_BASE_URL = "https://r1-api.dotdigital.com"


@pytest.fixture()
def v2_transport():
    """Create a synchronous HttpTransport for V2 API tests."""
    auth = BasicAuth(username="user@example.com", password="password123")
    transport = HttpTransport(base_url=V2_BASE_URL, auth=auth, max_retries=0)
    yield transport
    transport.close()


@pytest.fixture()
def async_v2_transport():
    """Create an asynchronous HttpTransport for V2 API tests."""
    auth = BasicAuth(username="user@example.com", password="password123")
    transport = AsyncHttpTransport(base_url=V2_BASE_URL, auth=auth, max_retries=0)
    yield transport


@pytest.fixture()
def v3_transport():
    """Create a synchronous HttpTransport for V3 API tests."""
    auth = BasicAuth(username="user@example.com", password="password123")
    transport = HttpTransport(base_url=V3_BASE_URL, auth=auth, max_retries=0)
    yield transport
    transport.close()


@pytest.fixture()
def async_v3_transport():
    """Create an asynchronous HttpTransport for V3 API tests."""
    auth = BasicAuth(username="user@example.com", password="password123")
    transport = AsyncHttpTransport(base_url=V3_BASE_URL, auth=auth, max_retries=0)
    yield transport
