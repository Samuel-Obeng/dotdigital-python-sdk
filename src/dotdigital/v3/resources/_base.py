"""Base resource classes for V3 API endpoints."""

from __future__ import annotations

from typing import Any, TypeVar

from pydantic import BaseModel

from dotdigital._constants import DEFAULT_V3_PAGE_SIZE
from dotdigital.pagination._cursor import AsyncCursorPaginator, CursorPaginator
from dotdigital.transport._http import AsyncHttpTransport, HttpTransport
from dotdigital.transport._response import ResponseHandler

T = TypeVar("T", bound=BaseModel)


class V3Resource:
    """Base class for synchronous V3 API resources.

    Each subclass sets ``SERVICE_BASE`` to the service-specific path prefix.
    For example, contacts resources use ``SERVICE_BASE = "/contacts/v3"``
    so that a request to ``_path("/contact/foo")`` resolves to
    ``/contacts/v3/contact/foo``.
    """

    SERVICE_BASE: str = ""

    def __init__(self, transport: HttpTransport) -> None:
        self._transport = transport
        self._response = ResponseHandler

    # ------------------------------------------------------------------
    # Path helpers
    # ------------------------------------------------------------------

    def _path(self, relative: str = "") -> str:
        """Build an absolute request path from the service base and a relative segment."""
        base = self.SERVICE_BASE.rstrip("/")
        if not relative:
            return base
        relative = relative if relative.startswith("/") else f"/{relative}"
        return f"{base}{relative}"

    # ------------------------------------------------------------------
    # Pagination helper
    # ------------------------------------------------------------------

    def _paginate(
        self,
        path: str,
        model_class: type[T],
        *,
        page_size: int = DEFAULT_V3_PAGE_SIZE,
        params: dict[str, Any] | None = None,
        items_key: str = "items",
    ) -> CursorPaginator:
        """Return a :class:`CursorPaginator` for the given path and model."""
        return CursorPaginator(
            transport=self._transport,
            path=path,
            model_class=model_class,
            page_size=page_size,
            params=params,
            items_key=items_key,
        )


class AsyncV3Resource:
    """Base class for asynchronous V3 API resources.

    Mirror of :class:`V3Resource` backed by :class:`AsyncHttpTransport`.
    """

    SERVICE_BASE: str = ""

    def __init__(self, transport: AsyncHttpTransport) -> None:
        self._transport = transport
        self._response = ResponseHandler

    # ------------------------------------------------------------------
    # Path helpers
    # ------------------------------------------------------------------

    def _path(self, relative: str = "") -> str:
        """Build an absolute request path from the service base and a relative segment."""
        base = self.SERVICE_BASE.rstrip("/")
        if not relative:
            return base
        relative = relative if relative.startswith("/") else f"/{relative}"
        return f"{base}{relative}"

    # ------------------------------------------------------------------
    # Pagination helper
    # ------------------------------------------------------------------

    def _paginate(
        self,
        path: str,
        model_class: type[T],
        *,
        page_size: int = DEFAULT_V3_PAGE_SIZE,
        params: dict[str, Any] | None = None,
        items_key: str = "items",
    ) -> AsyncCursorPaginator:
        """Return an :class:`AsyncCursorPaginator` for the given path and model."""
        return AsyncCursorPaginator(
            transport=self._transport,
            path=path,
            model_class=model_class,
            page_size=page_size,
            params=params,
            items_key=items_key,
        )
