"""Address book models for the Dotdigital SDK."""

from __future__ import annotations

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class AddressBook(DotdigitalModel):
    """A Dotdigital address book (list)."""

    id: int | None = None
    name: str | None = None
    visibility: str | None = None
    contacts: int | None = None


class AddressBookCreate(DotdigitalModel):
    """Payload for creating an address book."""

    name: str
    visibility: str = Field(default="Private")
