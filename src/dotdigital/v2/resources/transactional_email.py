"""V2 Transactional Email resource."""

from __future__ import annotations

from dotdigital.models.transactional_email import SendResult, TransactionalEmailSend
from dotdigital.transport._response import ResponseHandler
from dotdigital.v2.resources._base import AsyncV2Resource, V2Resource


class TransactionalEmailResource(V2Resource):
    """Synchronous transactional email operations (V2 API)."""

    def send(self, email: TransactionalEmailSend) -> SendResult:
        """Send a single transactional email.

        Args:
            email: A TransactionalEmailSend payload.

        Returns:
            A SendResult with the message ID and status.
        """
        response = self._request(
            "POST",
            "/email",
            json=email.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, SendResult)

    def send_batch(self, emails: list[TransactionalEmailSend]) -> list[SendResult]:
        """Send a batch of transactional emails.

        Args:
            emails: A list of TransactionalEmailSend payloads.

        Returns:
            A list of SendResult objects.
        """
        payload = [e.model_dump(by_alias=True, exclude_none=True) for e in emails]
        response = self._request("POST", "/email/batch", json=payload)
        return ResponseHandler.parse_model_list(response, SendResult)


class AsyncTransactionalEmailResource(AsyncV2Resource):
    """Asynchronous transactional email operations (V2 API)."""

    async def send(self, email: TransactionalEmailSend) -> SendResult:
        """Send a single transactional email.

        Args:
            email: A TransactionalEmailSend payload.

        Returns:
            A SendResult with the message ID and status.
        """
        response = await self._request(
            "POST",
            "/email",
            json=email.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, SendResult)

    async def send_batch(self, emails: list[TransactionalEmailSend]) -> list[SendResult]:
        """Send a batch of transactional emails.

        Args:
            emails: A list of TransactionalEmailSend payloads.

        Returns:
            A list of SendResult objects.
        """
        payload = [e.model_dump(by_alias=True, exclude_none=True) for e in emails]
        response = await self._request("POST", "/email/batch", json=payload)
        return ResponseHandler.parse_model_list(response, SendResult)
