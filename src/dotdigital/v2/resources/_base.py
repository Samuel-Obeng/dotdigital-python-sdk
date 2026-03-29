"""Base resource classes for V2 API endpoints."""

from __future__ import annotations

from typing import Any, TypeVar

from pydantic import BaseModel

from dotdigital._constants import DEFAULT_PAGE_SIZE
from dotdigital.pagination._offset import AsyncOffsetPaginator, OffsetPaginator
from dotdigital.transport._http import AsyncHttpTransport, HttpTransport

T = TypeVar("T", bound=BaseModel)


class V2Resource:
    """Base class for synchronous V2 API resources."""

    def __init__(self, transport: HttpTransport) -> None:
        self._transport = transport

    def _request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any = None,
    ) -> Any:
        """Execute an HTTP request via the transport layer."""
        return self._transport.request(method, path, params=params, json=json)

    def _paginate(
        self,
        path: str,
        model_class: type[T],
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
        params: dict[str, Any] | None = None,
    ) -> OffsetPaginator[T]:
        """Return an offset-based paginator for the given path."""
        return OffsetPaginator(
            transport=self._transport,
            path=path,
            model_class=model_class,
            page_size=page_size,
            params=params,
        )


class AsyncV2Resource:
    """Base class for asynchronous V2 API resources."""

    def __init__(self, transport: AsyncHttpTransport) -> None:
        self._transport = transport

    async def _request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any = None,
    ) -> Any:
        """Execute an async HTTP request via the transport layer."""
        return await self._transport.request(method, path, params=params, json=json)

    def _paginate(
        self,
        path: str,
        model_class: type[T],
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
        params: dict[str, Any] | None = None,
    ) -> AsyncOffsetPaginator[T]:
        """Return an async offset-based paginator for the given path."""
        return AsyncOffsetPaginator(
            transport=self._transport,
            path=path,
            model_class=model_class,
            page_size=page_size,
            params=params,
        )
