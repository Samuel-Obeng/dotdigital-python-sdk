"""Tests for V3 WebhooksResource."""

from __future__ import annotations

import httpx
import pytest
import respx

from dotdigital.models.webhooks import Webhook, WebhookCreate
from dotdigital.v3.resources.webhooks import WebhooksResource


V3_BASE = "https://r1-api.dotdigital.com"


class TestWebhooksList:
    """Tests for WebhooksResource.list()."""

    @respx.mock
    def test_list_returns_paginator_that_yields_webhooks(self, v3_transport):
        """list() should return a CursorPaginator that yields Webhook objects."""
        respx.get(V3_BASE + "/webhooks/v3/webhooks").mock(
            return_value=httpx.Response(
                200,
                json={
                    "items": [
                        {
                            "id": 1,
                            "name": "Contact Created Hook",
                            "url": "https://hooks.example.com/created",
                            "event": "contact.created",
                            "enabled": True,
                        },
                        {
                            "id": 2,
                            "name": "Contact Updated Hook",
                            "url": "https://hooks.example.com/updated",
                            "event": "contact.updated",
                            "enabled": False,
                        },
                    ],
                    "links": {},
                },
            )
        )

        resource = WebhooksResource(v3_transport)
        paginator = resource.list()
        webhooks = list(paginator)

        assert len(webhooks) == 2
        assert all(isinstance(w, Webhook) for w in webhooks)
        assert webhooks[0].name == "Contact Created Hook"
        assert webhooks[1].enabled is False


class TestWebhooksGetById:
    """Tests for WebhooksResource.get_by_id()."""

    @respx.mock
    def test_get_by_id_returns_webhook(self, v3_transport):
        """get_by_id() should return a single Webhook."""
        respx.get(V3_BASE + "/webhooks/v3/webhooks/5").mock(
            return_value=httpx.Response(
                200,
                json={
                    "id": 5,
                    "name": "My Webhook",
                    "url": "https://hooks.example.com/my",
                    "event": "contact.deleted",
                    "enabled": True,
                },
            )
        )

        resource = WebhooksResource(v3_transport)
        webhook = resource.get_by_id(5)

        assert isinstance(webhook, Webhook)
        assert webhook.id == 5
        assert webhook.name == "My Webhook"
        assert webhook.event == "contact.deleted"
        assert webhook.enabled is True


class TestWebhooksCreate:
    """Tests for WebhooksResource.create()."""

    @respx.mock
    def test_create_with_model(self, v3_transport):
        """create() should accept a WebhookCreate model and return a Webhook."""
        respx.post(V3_BASE + "/webhooks/v3/webhooks").mock(
            return_value=httpx.Response(
                201,
                json={
                    "id": 10,
                    "name": "New Webhook",
                    "url": "https://hooks.example.com/new",
                    "event": "contact.created",
                    "enabled": True,
                },
            )
        )

        resource = WebhooksResource(v3_transport)
        payload = WebhookCreate(
            name="New Webhook",
            url="https://hooks.example.com/new",
            event="contact.created",
            enabled=True,
        )
        webhook = resource.create(payload)

        assert isinstance(webhook, Webhook)
        assert webhook.id == 10
        assert webhook.name == "New Webhook"

    @respx.mock
    def test_create_with_dict(self, v3_transport):
        """create() should accept a plain dict payload and return a Webhook."""
        respx.post(V3_BASE + "/webhooks/v3/webhooks").mock(
            return_value=httpx.Response(
                201,
                json={
                    "id": 11,
                    "name": "Dict Webhook",
                    "url": "https://hooks.example.com/dict",
                    "event": "send.complete",
                    "enabled": False,
                },
            )
        )

        resource = WebhooksResource(v3_transport)
        webhook = resource.create({
            "name": "Dict Webhook",
            "url": "https://hooks.example.com/dict",
            "event": "send.complete",
            "enabled": False,
        })

        assert isinstance(webhook, Webhook)
        assert webhook.id == 11
        assert webhook.enabled is False


class TestWebhooksDelete:
    """Tests for WebhooksResource.delete()."""

    @respx.mock
    def test_delete_sends_request(self, v3_transport):
        """delete() should send a DELETE request for the webhook ID."""
        route = respx.delete(V3_BASE + "/webhooks/v3/webhooks/5").mock(
            return_value=httpx.Response(204)
        )

        resource = WebhooksResource(v3_transport)
        resource.delete(5)

        assert route.called
