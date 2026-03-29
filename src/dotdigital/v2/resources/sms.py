"""V2 SMS resource."""

from __future__ import annotations

from dotdigital._constants import DEFAULT_PAGE_SIZE
from dotdigital.models.sms import SmsCampaign, SmsSendRequest, SmsSendResult
from dotdigital.pagination._offset import AsyncOffsetPaginator, OffsetPaginator
from dotdigital.transport._response import ResponseHandler
from dotdigital.v2.resources._base import AsyncV2Resource, V2Resource


class SmsResource(V2Resource):
    """Synchronous SMS operations (V2 API)."""

    def list_campaigns(
        self,
        *,
        select: int = DEFAULT_PAGE_SIZE,
        skip: int = 0,
    ) -> list[SmsCampaign]:
        """Retrieve a page of SMS campaigns.

        Args:
            select: Number of campaigns to return.
            skip: Number of campaigns to skip.

        Returns:
            A list of SmsCampaign objects.
        """
        response = self._request(
            "GET",
            "/sms-messages",
            params={"select": select, "skip": skip},
        )
        return ResponseHandler.parse_model_list(response, SmsCampaign)

    def list_all_campaigns(
        self,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> OffsetPaginator[SmsCampaign]:
        """Return a paginator that iterates over all SMS campaigns.

        Args:
            page_size: Number of campaigns per page.

        Returns:
            An OffsetPaginator yielding SmsCampaign objects.
        """
        return self._paginate("/sms-messages", SmsCampaign, page_size=page_size)

    def send(self, sms: SmsSendRequest) -> SmsSendResult:
        """Send an SMS message.

        Args:
            sms: An SmsSendRequest payload.

        Returns:
            An SmsSendResult with the message ID and status.
        """
        response = self._request(
            "POST",
            "/sms-messages/send",
            json=sms.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, SmsSendResult)


class AsyncSmsResource(AsyncV2Resource):
    """Asynchronous SMS operations (V2 API)."""

    async def list_campaigns(
        self,
        *,
        select: int = DEFAULT_PAGE_SIZE,
        skip: int = 0,
    ) -> list[SmsCampaign]:
        """Retrieve a page of SMS campaigns.

        Args:
            select: Number of campaigns to return.
            skip: Number of campaigns to skip.

        Returns:
            A list of SmsCampaign objects.
        """
        response = await self._request(
            "GET",
            "/sms-messages",
            params={"select": select, "skip": skip},
        )
        return ResponseHandler.parse_model_list(response, SmsCampaign)

    def list_all_campaigns(
        self,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> AsyncOffsetPaginator[SmsCampaign]:
        """Return an async paginator that iterates over all SMS campaigns.

        Args:
            page_size: Number of campaigns per page.

        Returns:
            An AsyncOffsetPaginator yielding SmsCampaign objects.
        """
        return self._paginate("/sms-messages", SmsCampaign, page_size=page_size)

    async def send(self, sms: SmsSendRequest) -> SmsSendResult:
        """Send an SMS message.

        Args:
            sms: An SmsSendRequest payload.

        Returns:
            An SmsSendResult with the message ID and status.
        """
        response = await self._request(
            "POST",
            "/sms-messages/send",
            json=sms.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, SmsSendResult)
