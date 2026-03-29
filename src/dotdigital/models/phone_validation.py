"""Phone validation models for the Dotdigital SDK."""

from __future__ import annotations

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class PhoneValidationResult(DotdigitalModel):
    """Result of a phone number validation."""

    number: str | None = None
    status: str | None = None
    phone_type: str | None = Field(default=None, alias="phoneType")
