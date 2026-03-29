"""V2 offset-based pagination (select/skip)."""

from __future__ import annotations

from collections.abc import AsyncIterator, Iterator
from typing import Any, TypeVar

from pydantic import BaseModel

from dotdigital._constants import DEFAULT_PAGE_SIZE
from dotdigital.transport._http import AsyncHttpTransport, HttpTransport
from dotdigital.transport._response import ResponseHandler

T = TypeVar("T", bound=BaseModel)


class OffsetPaginator:
    """Synchronous offset-based paginator for v2 API.

    Uses select (page size) and skip (offset) query parameters.
    """

    def __init__(
        self,
        transport: HttpTransport,
        path: str,
        model_class: type[T],
        page_size: int = DEFAULT_PAGE_SIZE,
        params: dict[str, Any] | None = None,
    ) -> None:
        self._transport = transport
        self._path = path
        self._model_class = model_class
        self._page_size = page_size
        self._params = params or {}

    def __iter__(self) -> Iterator[T]:
        return self._iterate()

    def _iterate(self) -> Iterator[T]:
        skip = 0
        while True:
            params = {**self._params, "select": self._page_size, "skip": skip}
            response = self._transport.request("GET", self._path, params=params)
            items = ResponseHandler.parse_model_list(response, self._model_class)
            if not items:
                break
            yield from items
            if len(items) < self._page_size:
                break
            skip += self._page_size

    def pages(self) -> Iterator[list[T]]:
        """Iterate over pages (lists of items) instead of individual items."""
        skip = 0
        while True:
            params = {**self._params, "select": self._page_size, "skip": skip}
            response = self._transport.request("GET", self._path, params=params)
            items = ResponseHandler.parse_model_list(response, self._model_class)
            if not items:
                break
            yield items
            if len(items) < self._page_size:
                break
            skip += self._page_size


class AsyncOffsetPaginator:
    """Asynchronous offset-based paginator for v2 API."""

    def __init__(
        self,
        transport: AsyncHttpTransport,
        path: str,
        model_class: type[T],
        page_size: int = DEFAULT_PAGE_SIZE,
        params: dict[str, Any] | None = None,
    ) -> None:
        self._transport = transport
        self._path = path
        self._model_class = model_class
        self._page_size = page_size
        self._params = params or {}

    def __aiter__(self) -> AsyncIterator[T]:
        return self._iterate()

    async def _iterate(self) -> AsyncIterator[T]:
        skip = 0
        while True:
            params = {**self._params, "select": self._page_size, "skip": skip}
            response = await self._transport.request("GET", self._path, params=params)
            items = ResponseHandler.parse_model_list(response, self._model_class)
            if not items:
                break
            for item in items:
                yield item
            if len(items) < self._page_size:
                break
            skip += self._page_size

    async def pages(self) -> AsyncIterator[list[T]]:
        """Iterate over pages instead of individual items."""
        skip = 0
        while True:
            params = {**self._params, "select": self._page_size, "skip": skip}
            response = await self._transport.request("GET", self._path, params=params)
            items = ResponseHandler.parse_model_list(response, self._model_class)
            if not items:
                break
            yield items
            if len(items) < self._page_size:
                break
            skip += self._page_size
