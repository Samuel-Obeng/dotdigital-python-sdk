"""Program models for the Dotdigital SDK."""

from __future__ import annotations

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class Program(DotdigitalModel):
    """A Dotdigital program (automation)."""

    id: int | None = None
    name: str | None = None
    status: str | None = None
    date_created: str | None = Field(default=None, alias="dateCreated")


class Enrolment(DotdigitalModel):
    """Program enrolment request/result."""

    program_id: int = Field(alias="programId")
    contacts: list[int] | None = None
    address_book_id: int | None = Field(default=None, alias="addressBookId")
