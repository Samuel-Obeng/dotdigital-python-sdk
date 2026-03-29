"""Omnichannel messaging models for the Dotdigital SDK."""

from __future__ import annotations

from typing import Any

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class OmnichannelMessage(DotdigitalModel):
    """Base omnichannel message."""

    channel: str | None = None
    to: str | None = None
    body: str | None = None
    metadata: dict[str, Any] | None = None


class OmnichannelSms(DotdigitalModel):
    """SMS message via omnichannel API (v3)."""

    telephone_number: str = Field(alias="telephoneNumber")
    body: str
    from_number: str | None = Field(default=None, alias="fromNumber")
