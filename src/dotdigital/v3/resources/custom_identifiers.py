"""V3 Custom Identifiers resource — manage custom contact identifiers."""

from __future__ import annotations

from typing import Any

from dotdigital.models.custom_identifiers import CustomIdentifier
from dotdigital.pagination._cursor import AsyncCursorPaginator, CursorPaginator
from dotdigital.v3.resources._base import AsyncV3Resource, V3Resource


class CustomIdentifiersResource(V3Resource):
    """Synchronous custom-identifiers resource (``/contacts/v3``)."""

    SERVICE_BASE = "/contacts/v3"

    def list(self, *, page_size: int | None = None) -> CursorPaginator:
        """Return a paginator over all custom identifiers.

        ``GET /contacts/v3/custom-identifiers``
        """
        kwargs: dict[str, Any] = {}
        if page_size is not None:
            kwargs["page_size"] = page_size
        return self._paginate(
            self._path("/custom-identifiers"),
            CustomIdentifier,
            **kwargs,
        )

    def create(self, name: str) -> CustomIdentifier:
        """Create a new custom identifier.

        ``POST /contacts/v3/custom-identifiers``
        """
        response = self._transport.request(
            "POST",
            self._path("/custom-identifiers"),
            json={"name": name},
        )
        return self._response.parse_model(response, CustomIdentifier)

    def delete(self, name: str) -> None:
        """Delete a custom identifier by name.

        ``DELETE /contacts/v3/custom-identifiers/{name}``
        """
        self._transport.request("DELETE", self._path(f"/custom-identifiers/{name}"))


class AsyncCustomIdentifiersResource(AsyncV3Resource):
    """Asynchronous custom-identifiers resource (``/contacts/v3``)."""

    SERVICE_BASE = "/contacts/v3"

    def list(self, *, page_size: int | None = None) -> AsyncCursorPaginator:
        """Return an async paginator over all custom identifiers.

        ``GET /contacts/v3/custom-identifiers``
        """
        kwargs: dict[str, Any] = {}
        if page_size is not None:
            kwargs["page_size"] = page_size
        return self._paginate(
            self._path("/custom-identifiers"),
            CustomIdentifier,
            **kwargs,
        )

    async def create(self, name: str) -> CustomIdentifier:
        """Create a new custom identifier.

        ``POST /contacts/v3/custom-identifiers``
        """
        response = await self._transport.request(
            "POST",
            self._path("/custom-identifiers"),
            json={"name": name},
        )
        return self._response.parse_model(response, CustomIdentifier)

    async def delete(self, name: str) -> None:
        """Delete a custom identifier by name.

        ``DELETE /contacts/v3/custom-identifiers/{name}``
        """
        await self._transport.request("DELETE", self._path(f"/custom-identifiers/{name}"))
