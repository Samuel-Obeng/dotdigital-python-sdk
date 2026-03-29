"""Transactional email models for the Dotdigital SDK."""

from __future__ import annotations

from typing import Any

from pydantic import Field

from dotdigital.models._base import DotdigitalModel


class TransactionalEmailSend(DotdigitalModel):
    """Payload for sending a transactional email."""

    to_addresses: list[str] = Field(alias="toAddresses")
    cc_addresses: list[str] | None = Field(default=None, alias="ccAddresses")
    bcc_addresses: list[str] | None = Field(default=None, alias="bccAddresses")
    subject: str
    from_address: str = Field(alias="fromAddress")
    html_content: str | None = Field(default=None, alias="htmlContent")
    plain_text_content: str | None = Field(default=None, alias="plainTextContent")
    campaign_id: int | None = Field(default=None, alias="campaignId")
    personalization_values: list[dict[str, Any]] | None = Field(
        default=None, alias="personalizationValues"
    )


class SendResult(DotdigitalModel):
    """Result of a transactional send operation."""

    message_id: str | None = Field(default=None, alias="messageId")
    status: str | None = None
    message: str | None = None
