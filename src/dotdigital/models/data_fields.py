"""Data field models for the Dotdigital SDK."""

from __future__ import annotations

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class DataField(DotdigitalModel):
    """A Dotdigital data field."""

    name: str | None = None
    type: str | None = None
    visibility: str | None = None
    default_value: str | None = Field(default=None, alias="defaultValue")


class DataFieldCreate(DotdigitalModel):
    """Payload for creating a data field."""

    name: str
    type: str = "String"
    visibility: str = "Private"
    default_value: str | None = Field(default=None, alias="defaultValue")
