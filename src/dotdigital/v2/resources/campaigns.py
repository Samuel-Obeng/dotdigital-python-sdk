"""V2 Campaigns resource."""

from __future__ import annotations

from dotdigital._constants import DEFAULT_PAGE_SIZE
from dotdigital.models.campaigns import Campaign, CampaignCreate, CampaignSend, CampaignSummary
from dotdigital.pagination._offset import AsyncOffsetPaginator, OffsetPaginator
from dotdigital.transport._response import ResponseHandler
from dotdigital.v2.resources._base import AsyncV2Resource, V2Resource


class CampaignsResource(V2Resource):
    """Synchronous campaign operations (V2 API)."""

    def list(
        self,
        *,
        select: int = DEFAULT_PAGE_SIZE,
        skip: int = 0,
    ) -> list[Campaign]:
        """Retrieve a page of campaigns.

        Args:
            select: Number of campaigns to return.
            skip: Number of campaigns to skip.

        Returns:
            A list of Campaign objects.
        """
        response = self._request(
            "GET",
            "/campaigns",
            params={"select": select, "skip": skip},
        )
        return ResponseHandler.parse_model_list(response, Campaign)

    def list_all(
        self,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> OffsetPaginator[Campaign]:
        """Return a paginator that iterates over all campaigns.

        Args:
            page_size: Number of campaigns per page.

        Returns:
            An OffsetPaginator yielding Campaign objects.
        """
        return self._paginate("/campaigns", Campaign, page_size=page_size)

    def get_by_id(self, campaign_id: int) -> Campaign:
        """Get a single campaign by ID.

        Args:
            campaign_id: The campaign's numeric ID.

        Returns:
            A Campaign object.
        """
        response = self._request("GET", f"/campaigns/{campaign_id}")
        return ResponseHandler.parse_model(response, Campaign)

    def create(self, campaign: CampaignCreate) -> Campaign:
        """Create a new campaign.

        Args:
            campaign: A CampaignCreate payload.

        Returns:
            The created Campaign.
        """
        response = self._request(
            "POST",
            "/campaigns",
            json=campaign.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, Campaign)

    def update(self, campaign_id: int, campaign: CampaignCreate) -> Campaign:
        """Update an existing campaign.

        Args:
            campaign_id: The campaign's numeric ID.
            campaign: A CampaignCreate payload with updated fields.

        Returns:
            The updated Campaign.
        """
        response = self._request(
            "PUT",
            f"/campaigns/{campaign_id}",
            json=campaign.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, Campaign)

    def send(self, campaign_send: CampaignSend) -> dict:
        """Send a campaign.

        Args:
            campaign_send: A CampaignSend payload specifying the campaign
                           and recipients.

        Returns:
            The API response as a dictionary.
        """
        response = self._request(
            "POST",
            "/campaigns/send",
            json=campaign_send.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_json(response)

    def summary(self, campaign_id: int) -> CampaignSummary:
        """Get a campaign's summary statistics.

        Args:
            campaign_id: The campaign's numeric ID.

        Returns:
            A CampaignSummary object.
        """
        response = self._request("GET", f"/campaigns/{campaign_id}/summary")
        return ResponseHandler.parse_model(response, CampaignSummary)


class AsyncCampaignsResource(AsyncV2Resource):
    """Asynchronous campaign operations (V2 API)."""

    async def list(
        self,
        *,
        select: int = DEFAULT_PAGE_SIZE,
        skip: int = 0,
    ) -> list[Campaign]:
        """Retrieve a page of campaigns.

        Args:
            select: Number of campaigns to return.
            skip: Number of campaigns to skip.

        Returns:
            A list of Campaign objects.
        """
        response = await self._request(
            "GET",
            "/campaigns",
            params={"select": select, "skip": skip},
        )
        return ResponseHandler.parse_model_list(response, Campaign)

    def list_all(
        self,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> AsyncOffsetPaginator[Campaign]:
        """Return an async paginator that iterates over all campaigns.

        Args:
            page_size: Number of campaigns per page.

        Returns:
            An AsyncOffsetPaginator yielding Campaign objects.
        """
        return self._paginate("/campaigns", Campaign, page_size=page_size)

    async def get_by_id(self, campaign_id: int) -> Campaign:
        """Get a single campaign by ID.

        Args:
            campaign_id: The campaign's numeric ID.

        Returns:
            A Campaign object.
        """
        response = await self._request("GET", f"/campaigns/{campaign_id}")
        return ResponseHandler.parse_model(response, Campaign)

    async def create(self, campaign: CampaignCreate) -> Campaign:
        """Create a new campaign.

        Args:
            campaign: A CampaignCreate payload.

        Returns:
            The created Campaign.
        """
        response = await self._request(
            "POST",
            "/campaigns",
            json=campaign.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, Campaign)

    async def update(self, campaign_id: int, campaign: CampaignCreate) -> Campaign:
        """Update an existing campaign.

        Args:
            campaign_id: The campaign's numeric ID.
            campaign: A CampaignCreate payload with updated fields.

        Returns:
            The updated Campaign.
        """
        response = await self._request(
            "PUT",
            f"/campaigns/{campaign_id}",
            json=campaign.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, Campaign)

    async def send(self, campaign_send: CampaignSend) -> dict:
        """Send a campaign.

        Args:
            campaign_send: A CampaignSend payload specifying the campaign
                           and recipients.

        Returns:
            The API response as a dictionary.
        """
        response = await self._request(
            "POST",
            "/campaigns/send",
            json=campaign_send.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_json(response)

    async def summary(self, campaign_id: int) -> CampaignSummary:
        """Get a campaign's summary statistics.

        Args:
            campaign_id: The campaign's numeric ID.

        Returns:
            A CampaignSummary object.
        """
        response = await self._request("GET", f"/campaigns/{campaign_id}/summary")
        return ResponseHandler.parse_model(response, CampaignSummary)
