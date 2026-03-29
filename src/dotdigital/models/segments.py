"""Segment models for the Dotdigital SDK."""

from __future__ import annotations

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class Segment(DotdigitalModel):
    """A Dotdigital segment."""

    id: int | None = None
    name: str | None = None
    contacts: int | None = None


class SegmentRefresh(DotdigitalModel):
    """Segment refresh result."""

    segment_id: int = Field(alias="segmentId")
    status: str | None = None
