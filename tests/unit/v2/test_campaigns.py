"""Tests for V2 CampaignsResource."""

from __future__ import annotations

import httpx
import pytest
import respx

from dotdigital.models.campaigns import Campaign, CampaignCreate, CampaignSend, CampaignSummary
from dotdigital.v2.resources.campaigns import CampaignsResource


V2_BASE = "https://r1-api.dotdigital.com/v2"


class TestCampaignsList:
    """Tests for CampaignsResource.list()."""

    @respx.mock
    def test_list_returns_campaigns(self, v2_transport):
        """list() should return a list of Campaign objects."""
        respx.get(V2_BASE + "/campaigns").mock(
            return_value=httpx.Response(
                200,
                json=[
                    {
                        "id": 1,
                        "name": "Welcome Campaign",
                        "subject": "Welcome!",
                        "fromName": "Company",
                        "status": "Sent",
                    },
                    {
                        "id": 2,
                        "name": "Promo Campaign",
                        "subject": "Big Sale!",
                        "fromName": "Sales",
                        "status": "Draft",
                    },
                ],
            )
        )

        resource = CampaignsResource(v2_transport)
        campaigns = resource.list(select=10, skip=0)

        assert len(campaigns) == 2
        assert all(isinstance(c, Campaign) for c in campaigns)
        assert campaigns[0].name == "Welcome Campaign"
        assert campaigns[0].subject == "Welcome!"
        assert campaigns[1].status == "Draft"


class TestCampaignsGetById:
    """Tests for CampaignsResource.get_by_id()."""

    @respx.mock
    def test_get_by_id_returns_campaign(self, v2_transport):
        """get_by_id() should return a single Campaign."""
        respx.get(V2_BASE + "/campaigns/55").mock(
            return_value=httpx.Response(
                200,
                json={
                    "id": 55,
                    "name": "Test Campaign",
                    "subject": "Test Subject",
                    "fromName": "Tester",
                    "fromAddress": "test@example.com",
                    "htmlContent": "<h1>Hello</h1>",
                    "status": "Draft",
                },
            )
        )

        resource = CampaignsResource(v2_transport)
        campaign = resource.get_by_id(55)

        assert isinstance(campaign, Campaign)
        assert campaign.id == 55
        assert campaign.name == "Test Campaign"
        assert campaign.from_name == "Tester"
        assert campaign.html_content == "<h1>Hello</h1>"


class TestCampaignsCreate:
    """Tests for CampaignsResource.create()."""

    @respx.mock
    def test_create_returns_new_campaign(self, v2_transport):
        """create() should POST and return the created Campaign."""
        respx.post(V2_BASE + "/campaigns").mock(
            return_value=httpx.Response(
                200,
                json={
                    "id": 77,
                    "name": "New Campaign",
                    "subject": "News",
                    "fromName": "Editor",
                    "htmlContent": "<p>Content</p>",
                    "status": "Draft",
                },
            )
        )

        resource = CampaignsResource(v2_transport)
        payload = CampaignCreate(
            name="New Campaign",
            subject="News",
            fromName="Editor",
            htmlContent="<p>Content</p>",
        )
        campaign = resource.create(payload)

        assert isinstance(campaign, Campaign)
        assert campaign.id == 77
        assert campaign.name == "New Campaign"


class TestCampaignsSend:
    """Tests for CampaignsResource.send()."""

    @respx.mock
    def test_send_posts_campaign(self, v2_transport):
        """send() should POST a campaign send request and return the response."""
        respx.post(V2_BASE + "/campaigns/send").mock(
            return_value=httpx.Response(
                200,
                json={"id": "send-123", "status": "Queued"},
            )
        )

        resource = CampaignsResource(v2_transport)
        payload = CampaignSend(campaignId=77, contactIds=[1, 2, 3])
        result = resource.send(payload)

        assert result["id"] == "send-123"
        assert result["status"] == "Queued"


class TestCampaignsSummary:
    """Tests for CampaignsResource.summary()."""

    @respx.mock
    def test_summary_returns_campaign_summary(self, v2_transport):
        """summary() should return a CampaignSummary with statistics."""
        respx.get(V2_BASE + "/campaigns/55/summary").mock(
            return_value=httpx.Response(
                200,
                json={
                    "dateSent": "2025-01-15T10:00:00Z",
                    "numUniqueOpens": 150,
                    "numUniqueTextOpens": 10,
                    "numTotalUniqueOpens": 160,
                    "numOpens": 300,
                    "numUnsubscribes": 5,
                    "numTotalOpens": 310,
                    "numClicks": 45,
                    "numRecipients": 1000,
                },
            )
        )

        resource = CampaignsResource(v2_transport)
        summary = resource.summary(55)

        assert isinstance(summary, CampaignSummary)
        assert summary.num_unique_opens == 150
        assert summary.num_recipients == 1000
        assert summary.num_clicks == 45
        assert summary.num_unsubscribes == 5
        assert summary.date_sent == "2025-01-15T10:00:00Z"
