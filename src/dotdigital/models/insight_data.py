"""Insight data models for the Dotdigital SDK."""

from __future__ import annotations

from typing import Any

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class InsightDataCollection(DotdigitalModel):
    """An insight data collection definition."""

    name: str | None = None
    record_count: int | None = Field(default=None, alias="recordCount")


class InsightDataImport(DotdigitalModel):
    """Payload for importing insight data records."""

    collection_name: str = Field(alias="collectionName")
    records: list[dict[str, Any]] = Field(default_factory=list)
