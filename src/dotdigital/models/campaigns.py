"""Campaign models for the Dotdigital SDK."""

from __future__ import annotations

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class Campaign(DotdigitalModel):
    """A Dotdigital campaign."""

    id: int | None = None
    name: str | None = None
    subject: str | None = None
    from_name: str | None = Field(default=None, alias="fromName")
    from_address: str | None = Field(default=None, alias="fromAddress")
    html_content: str | None = Field(default=None, alias="htmlContent")
    plain_text_content: str | None = Field(default=None, alias="plainTextContent")
    reply_action: str | None = Field(default=None, alias="replyAction")
    reply_to_address: str | None = Field(default=None, alias="replyToAddress")
    status: str | None = None


class CampaignCreate(DotdigitalModel):
    """Payload for creating a campaign."""

    name: str
    subject: str
    from_name: str = Field(alias="fromName")
    from_address: str | None = Field(default=None, alias="fromAddress")
    html_content: str = Field(alias="htmlContent")
    plain_text_content: str | None = Field(default=None, alias="plainTextContent")
    reply_action: str | None = Field(default=None, alias="replyAction")
    reply_to_address: str | None = Field(default=None, alias="replyToAddress")


class CampaignSend(DotdigitalModel):
    """Payload for sending a campaign."""

    campaign_id: int = Field(alias="campaignId")
    contact_ids: list[int] | None = Field(default=None, alias="contactIds")
    address_book_ids: list[int] | None = Field(default=None, alias="addressBookIds")
    send_date: str | None = Field(default=None, alias="sendDate")


class CampaignSummary(DotdigitalModel):
    """Campaign summary/statistics."""

    date_sent: str | None = Field(default=None, alias="dateSent")
    num_unique_opens: int | None = Field(default=None, alias="numUniqueOpens")
    num_unique_text_opens: int | None = Field(default=None, alias="numUniqueTextOpens")
    num_total_unique_opens: int | None = Field(default=None, alias="numTotalUniqueOpens")
    num_opens: int | None = Field(default=None, alias="numOpens")
    num_unsubscribes: int | None = Field(default=None, alias="numUnsubscribes")
    num_total_opens: int | None = Field(default=None, alias="numTotalOpens")
    num_clicks: int | None = Field(default=None, alias="numClicks")
    num_recipients: int | None = Field(default=None, alias="numRecipients")
