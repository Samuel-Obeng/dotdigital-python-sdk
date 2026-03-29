"""Contact scoring models for the Dotdigital SDK."""

from __future__ import annotations

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class ContactScore(DotdigitalModel):
    """A contact's engagement score."""

    contact_id: int | None = Field(default=None, alias="contactId")
    email: str | None = None
    score: float | None = None
