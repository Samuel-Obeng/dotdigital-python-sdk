"""V2 Account Info resource."""

from __future__ import annotations

from dotdigital.models.account_info import AccountInfo
from dotdigital.transport._response import ResponseHandler
from dotdigital.v2.resources._base import AsyncV2Resource, V2Resource


class AccountInfoResource(V2Resource):
    """Synchronous account information operations (V2 API)."""

    def get(self) -> AccountInfo:
        """Get account information.

        Returns:
            An AccountInfo object.
        """
        response = self._request("GET", "/account-info")
        return ResponseHandler.parse_model(response, AccountInfo)

    def server_time(self) -> str:
        """Get the current server time.

        Returns:
            The server time as a string (ISO 8601).
        """
        response = self._request("GET", "/server-time")
        return response.json()


class AsyncAccountInfoResource(AsyncV2Resource):
    """Asynchronous account information operations (V2 API)."""

    async def get(self) -> AccountInfo:
        """Get account information.

        Returns:
            An AccountInfo object.
        """
        response = await self._request("GET", "/account-info")
        return ResponseHandler.parse_model(response, AccountInfo)

    async def server_time(self) -> str:
        """Get the current server time.

        Returns:
            The server time as a string (ISO 8601).
        """
        response = await self._request("GET", "/server-time")
        return response.json()
