"""Account info models for the Dotdigital SDK."""

from __future__ import annotations

from typing import Any

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class AccountInfo(DotdigitalModel):
    """Dotdigital account information."""

    id: int | None = None
    properties: list[dict[str, Any]] | None = None
    api_end_point: str | None = Field(default=None, alias="apiEndpoint")
