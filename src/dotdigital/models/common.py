"""Common models shared across v2 and v3."""

from __future__ import annotations

from typing import Generic, TypeVar

from pydantic import Field

from dotdigital.models._base import DotdigitalModel

T = TypeVar("T")


class PaginationLinks(DotdigitalModel):
    """Pagination links for v3 cursor-based pagination."""

    next: str | None = None
    previous: str | None = None


class PaginatedResponse(DotdigitalModel, Generic[T]):
    """Generic paginated response wrapper for v3 API."""

    items: list[T] = Field(default_factory=list)
    links: PaginationLinks | None = None
    total_count: int | None = Field(default=None, alias="totalCount")


class ErrorResponse(DotdigitalModel):
    """Error response from the Dotdigital API."""

    message: str = Field(default="", alias="message")
    code: str | None = Field(default=None)
    detail: str | None = Field(default=None)
