"""SMS models for the Dotdigital SDK."""

from __future__ import annotations

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class SmsCampaign(DotdigitalModel):
    """An SMS campaign."""

    id: int | None = None
    name: str | None = None
    message: str | None = None
    status: str | None = None


class SmsSendRequest(DotdigitalModel):
    """Payload for sending an SMS."""

    telephone_number: str = Field(alias="telephoneNumber")
    campaign_id: int = Field(alias="campaignId")


class SmsSendResult(DotdigitalModel):
    """Result of an SMS send."""

    message_id: str | None = Field(default=None, alias="messageId")
    status: str | None = None
