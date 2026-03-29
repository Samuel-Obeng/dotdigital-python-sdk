"""Webhook models for the Dotdigital SDK."""

from __future__ import annotations

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class Webhook(DotdigitalModel):
    """A Dotdigital webhook."""

    id: int | None = None
    name: str | None = None
    url: str | None = None
    event: str | None = None
    enabled: bool | None = None


class WebhookCreate(DotdigitalModel):
    """Payload for creating a webhook."""

    name: str
    url: str
    event: str
    enabled: bool = Field(default=True)
