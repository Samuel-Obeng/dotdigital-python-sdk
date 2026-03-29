"""Preference models for the Dotdigital SDK."""

from __future__ import annotations

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class Preference(DotdigitalModel):
    """A Dotdigital preference/consent category."""

    id: int | None = None
    name: str | None = None
    is_preference: bool | None = Field(default=None, alias="isPreference")
    children: list[Preference] | None = None


class ConsentRecord(DotdigitalModel):
    """A contact's consent record for a preference."""

    preference_id: int = Field(alias="preferenceId")
    is_opted_in: bool = Field(alias="isOptedIn")
