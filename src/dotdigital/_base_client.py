"""Shared configuration builder for Dotdigital clients."""

from __future__ import annotations

import httpx

from dotdigital._constants import DEFAULT_MAX_RETRIES, DEFAULT_TIMEOUT, V2_BASE_URL, V3_BASE_URL, Region
from dotdigital.auth._basic import BasicAuth
from dotdigital.auth._oauth import OAuth2Auth


def build_auth(
    *,
    username: str | None = None,
    password: str | None = None,
    client_id: str | None = None,
    client_secret: str | None = None,
) -> httpx.Auth:
    """Build the appropriate auth handler from the provided credentials."""
    if username and password:
        return BasicAuth(username=username, password=password)
    if client_id and client_secret:
        return OAuth2Auth(client_id=client_id, client_secret=client_secret)
    raise ValueError("Provide either (username, password) for Basic auth or (client_id, client_secret) for OAuth2.")


def build_v2_base_url(region: str | Region) -> str:
    """Build the V2 API base URL for the given region."""
    region_host = region.value if isinstance(region, Region) else region
    return V2_BASE_URL.format(region=region_host)


def build_v3_base_url(region: str | Region) -> str:
    """Build the V3 API base URL for the given region."""
    region_host = region.value if isinstance(region, Region) else region
    return V3_BASE_URL.format(region=region_host)


class ClientConfig:
    """Holds shared configuration for building clients."""

    def __init__(
        self,
        *,
        region: str | Region = Region.R1,
        username: str | None = None,
        password: str | None = None,
        client_id: str | None = None,
        client_secret: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
    ) -> None:
        self.auth = build_auth(
            username=username,
            password=password,
            client_id=client_id,
            client_secret=client_secret,
        )
        self.v2_base_url = build_v2_base_url(region)
        self.v3_base_url = build_v3_base_url(region)
        self.timeout = timeout
        self.max_retries = max_retries
