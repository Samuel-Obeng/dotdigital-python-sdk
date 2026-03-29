"""OAuth2 authentication for the Dotdigital API."""

from __future__ import annotations

import time
from collections.abc import Generator

import httpx


class OAuth2Auth(httpx.Auth):
    """OAuth2 token-based authentication with automatic refresh.

    Acquires and refreshes Bearer tokens using client credentials.
    """

    TOKEN_ENDPOINT = "https://auth.dotdigital.com/oauth2/token"

    def __init__(self, client_id: str, client_secret: str) -> None:
        self._client_id = client_id
        self._client_secret = client_secret
        self._access_token: str | None = None
        self._expires_at: float = 0.0

    @property
    def _is_expired(self) -> bool:
        return time.time() >= self._expires_at - 30  # 30s buffer

    def _fetch_token(self) -> str:
        with httpx.Client() as client:
            response = client.post(
                self.TOKEN_ENDPOINT,
                data={
                    "grant_type": "client_credentials",
                    "client_id": self._client_id,
                    "client_secret": self._client_secret,
                },
            )
            response.raise_for_status()
            data = response.json()
            self._access_token = data["access_token"]
            self._expires_at = time.time() + data.get("expires_in", 3600)
            return self._access_token  # type: ignore[return-value]

    def auth_flow(self, request: httpx.Request) -> Generator[httpx.Request, httpx.Response, None]:
        if self._access_token is None or self._is_expired:
            self._fetch_token()
        request.headers["Authorization"] = f"Bearer {self._access_token}"
        yield request
