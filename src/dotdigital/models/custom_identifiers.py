"""Custom identifier models for the Dotdigital SDK."""

from __future__ import annotations

from dotdigital.models._base import DotdigitalModel


class CustomIdentifier(DotdigitalModel):
    """A custom identifier definition."""

    name: str | None = None
    status: str | None = None
