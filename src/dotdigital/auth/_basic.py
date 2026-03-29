"""Basic authentication for the Dotdigital API."""

from __future__ import annotations

import httpx


class BasicAuth(httpx.BasicAuth):
    """HTTP Basic authentication using Dotdigital API user credentials.

    Uses the API user email and password from the Dotdigital account.
    """

    def __init__(self, username: str, password: str) -> None:
        super().__init__(username=username, password=password)
