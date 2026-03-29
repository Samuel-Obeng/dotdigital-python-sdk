"""V3 cursor-based pagination (limit/marker)."""

from __future__ import annotations

from collections.abc import AsyncIterator, Iterator
from typing import Any, TypeVar
from urllib.parse import parse_qs, urlparse

from pydantic import BaseModel

from dotdigital._constants import DEFAULT_V3_PAGE_SIZE
from dotdigital.transport._http import AsyncHttpTransport, HttpTransport

T = TypeVar("T", bound=BaseModel)


def _extract_marker(next_url: str | None) -> str | None:
    """Extract marker parameter from a next page URL."""
    if not next_url:
        return None
    parsed = urlparse(next_url)
    params = parse_qs(parsed.query)
    markers = params.get("marker", [])
    return markers[0] if markers else None


class CursorPaginator:
    """Synchronous cursor-based paginator for v3 API.

    Uses limit and marker query parameters.
    """

    def __init__(
        self,
        transport: HttpTransport,
        path: str,
        model_class: type[T],
        page_size: int = DEFAULT_V3_PAGE_SIZE,
        params: dict[str, Any] | None = None,
        items_key: str = "items",
    ) -> None:
        self._transport = transport
        self._path = path
        self._model_class = model_class
        self._page_size = page_size
        self._params = params or {}
        self._items_key = items_key

    def __iter__(self) -> Iterator[T]:
        return self._iterate()

    def _iterate(self) -> Iterator[T]:
        marker: str | None = None
        while True:
            params: dict[str, Any] = {**self._params, "limit": self._page_size}
            if marker:
                params["marker"] = marker
            response = self._transport.request("GET", self._path, params=params)
            data = response.json()

            items_data = data.get(self._items_key, []) if isinstance(data, dict) else data
            items = [self._model_class.model_validate(item) for item in items_data]
            if not items:
                break
            yield from items

            # Extract next marker from links
            links = data.get("links", {}) if isinstance(data, dict) else {}
            next_url = links.get("next") if isinstance(links, dict) else None
            marker = _extract_marker(next_url)
            if not marker:
                break

    def pages(self) -> Iterator[list[T]]:
        """Iterate over pages instead of individual items."""
        marker: str | None = None
        while True:
            params: dict[str, Any] = {**self._params, "limit": self._page_size}
            if marker:
                params["marker"] = marker
            response = self._transport.request("GET", self._path, params=params)
            data = response.json()

            items_data = data.get(self._items_key, []) if isinstance(data, dict) else data
            items = [self._model_class.model_validate(item) for item in items_data]
            if not items:
                break
            yield items

            links = data.get("links", {}) if isinstance(data, dict) else {}
            next_url = links.get("next") if isinstance(links, dict) else None
            marker = _extract_marker(next_url)
            if not marker:
                break


class AsyncCursorPaginator:
    """Asynchronous cursor-based paginator for v3 API."""

    def __init__(
        self,
        transport: AsyncHttpTransport,
        path: str,
        model_class: type[T],
        page_size: int = DEFAULT_V3_PAGE_SIZE,
        params: dict[str, Any] | None = None,
        items_key: str = "items",
    ) -> None:
        self._transport = transport
        self._path = path
        self._model_class = model_class
        self._page_size = page_size
        self._params = params or {}
        self._items_key = items_key

    def __aiter__(self) -> AsyncIterator[T]:
        return self._iterate()

    async def _iterate(self) -> AsyncIterator[T]:
        marker: str | None = None
        while True:
            params: dict[str, Any] = {**self._params, "limit": self._page_size}
            if marker:
                params["marker"] = marker
            response = await self._transport.request("GET", self._path, params=params)
            data = response.json()

            items_data = data.get(self._items_key, []) if isinstance(data, dict) else data
            items = [self._model_class.model_validate(item) for item in items_data]
            if not items:
                break
            for item in items:
                yield item

            links = data.get("links", {}) if isinstance(data, dict) else {}
            next_url = links.get("next") if isinstance(links, dict) else None
            marker = _extract_marker(next_url)
            if not marker:
                break

    async def pages(self) -> AsyncIterator[list[T]]:
        """Iterate over pages instead of individual items."""
        marker: str | None = None
        while True:
            params: dict[str, Any] = {**self._params, "limit": self._page_size}
            if marker:
                params["marker"] = marker
            response = await self._transport.request("GET", self._path, params=params)
            data = response.json()

            items_data = data.get(self._items_key, []) if isinstance(data, dict) else data
            items = [self._model_class.model_validate(item) for item in items_data]
            if not items:
                break
            yield items

            links = data.get("links", {}) if isinstance(data, dict) else {}
            next_url = links.get("next") if isinstance(links, dict) else None
            marker = _extract_marker(next_url)
            if not marker:
                break
