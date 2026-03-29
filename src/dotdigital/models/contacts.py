"""Contact models for the Dotdigital SDK."""

from __future__ import annotations

from typing import Any

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class Contact(DotdigitalModel):
    """A Dotdigital contact."""

    id: int | None = None
    email: str | None = None
    opt_in_type: str | None = Field(default=None, alias="optInType")
    email_type: str | None = Field(default=None, alias="emailType")
    status: str | None = None
    data_fields: list[dict[str, Any]] | None = Field(default=None, alias="dataFields")

    # V3 fields
    identifiers: list[dict[str, str]] | None = None
    lists: list[int] | None = None
    channel_properties: dict[str, Any] | None = Field(default=None, alias="channelProperties")


class ContactCreate(DotdigitalModel):
    """Payload for creating a contact."""

    email: str
    opt_in_type: str | None = Field(default=None, alias="optInType")
    email_type: str | None = Field(default=None, alias="emailType")
    data_fields: list[dict[str, Any]] | None = Field(default=None, alias="dataFields")


class ContactPatch(DotdigitalModel):
    """Payload for patching/updating a contact (v3)."""

    identifiers: list[dict[str, str]] | None = None
    data_fields: dict[str, Any] | None = Field(default=None, alias="dataFields")
    lists: list[int] | None = None
    channel_properties: dict[str, Any] | None = Field(default=None, alias="channelProperties")


class ContactImport(DotdigitalModel):
    """Result of a bulk contact import operation."""

    import_id: str | None = Field(default=None, alias="importId")
    status: str | None = None
    message: str | None = None
