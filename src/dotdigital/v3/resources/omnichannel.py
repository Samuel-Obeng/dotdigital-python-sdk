"""V3 Omnichannel resource — send SMS and batch messages."""

from __future__ import annotations

from typing import Any

from dotdigital.models.omnichannel import OmnichannelMessage, OmnichannelSms
from dotdigital.v3.resources._base import AsyncV3Resource, V3Resource


class OmnichannelResource(V3Resource):
    """Synchronous omnichannel resource (``/messaging/v3``)."""

    SERVICE_BASE = "/messaging/v3"

    def send_sms(self, sms: OmnichannelSms | dict[str, Any]) -> OmnichannelMessage:
        """Send a single SMS message.

        ``POST /messaging/v3/sms``
        """
        payload = (
            sms.model_dump(by_alias=True, exclude_none=True)
            if isinstance(sms, OmnichannelSms)
            else sms
        )
        response = self._transport.request("POST", self._path("/sms"), json=payload)
        return self._response.parse_model(response, OmnichannelMessage)

    def send_batch(self, messages: list[OmnichannelSms] | list[dict[str, Any]]) -> list[OmnichannelMessage]:
        """Send a batch of SMS messages.

        ``POST /messaging/v3/sms/batch``
        """
        payload = [
            m.model_dump(by_alias=True, exclude_none=True) if isinstance(m, OmnichannelSms) else m
            for m in messages
        ]
        response = self._transport.request("POST", self._path("/sms/batch"), json=payload)
        return self._response.parse_model_list(response, OmnichannelMessage)


class AsyncOmnichannelResource(AsyncV3Resource):
    """Asynchronous omnichannel resource (``/messaging/v3``)."""

    SERVICE_BASE = "/messaging/v3"

    async def send_sms(self, sms: OmnichannelSms | dict[str, Any]) -> OmnichannelMessage:
        """Send a single SMS message.

        ``POST /messaging/v3/sms``
        """
        payload = (
            sms.model_dump(by_alias=True, exclude_none=True)
            if isinstance(sms, OmnichannelSms)
            else sms
        )
        response = await self._transport.request("POST", self._path("/sms"), json=payload)
        return self._response.parse_model(response, OmnichannelMessage)

    async def send_batch(self, messages: list[OmnichannelSms] | list[dict[str, Any]]) -> list[OmnichannelMessage]:
        """Send a batch of SMS messages.

        ``POST /messaging/v3/sms/batch``
        """
        payload = [
            m.model_dump(by_alias=True, exclude_none=True) if isinstance(m, OmnichannelSms) else m
            for m in messages
        ]
        response = await self._transport.request("POST", self._path("/sms/batch"), json=payload)
        return self._response.parse_model_list(response, OmnichannelMessage)
