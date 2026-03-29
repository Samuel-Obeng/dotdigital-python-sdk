"""V3 Webhooks resource — CRUD operations for webhooks."""

from __future__ import annotations

from typing import Any

from dotdigital.models.webhooks import Webhook, WebhookCreate
from dotdigital.pagination._cursor import AsyncCursorPaginator, CursorPaginator
from dotdigital.v3.resources._base import AsyncV3Resource, V3Resource


class WebhooksResource(V3Resource):
    """Synchronous webhooks resource (``/webhooks/v3``)."""

    SERVICE_BASE = "/webhooks/v3"

    def list(self, *, page_size: int | None = None) -> CursorPaginator:
        """Return a paginator over all webhooks.

        ``GET /webhooks/v3/webhooks``
        """
        kwargs: dict[str, Any] = {}
        if page_size is not None:
            kwargs["page_size"] = page_size
        return self._paginate(
            self._path("/webhooks"),
            Webhook,
            **kwargs,
        )

    def get_by_id(self, webhook_id: int) -> Webhook:
        """Retrieve a single webhook by ID.

        ``GET /webhooks/v3/webhooks/{webhookId}``
        """
        response = self._transport.request("GET", self._path(f"/webhooks/{webhook_id}"))
        return self._response.parse_model(response, Webhook)

    def create(self, webhook: WebhookCreate | dict[str, Any]) -> Webhook:
        """Create a new webhook.

        ``POST /webhooks/v3/webhooks``
        """
        payload = (
            webhook.model_dump(by_alias=True, exclude_none=True)
            if isinstance(webhook, WebhookCreate)
            else webhook
        )
        response = self._transport.request("POST", self._path("/webhooks"), json=payload)
        return self._response.parse_model(response, Webhook)

    def update(self, webhook_id: int, webhook: WebhookCreate | dict[str, Any]) -> Webhook:
        """Update an existing webhook.

        ``PUT /webhooks/v3/webhooks/{webhookId}``
        """
        payload = (
            webhook.model_dump(by_alias=True, exclude_none=True)
            if isinstance(webhook, WebhookCreate)
            else webhook
        )
        response = self._transport.request("PUT", self._path(f"/webhooks/{webhook_id}"), json=payload)
        return self._response.parse_model(response, Webhook)

    def delete(self, webhook_id: int) -> None:
        """Delete a webhook by ID.

        ``DELETE /webhooks/v3/webhooks/{webhookId}``
        """
        self._transport.request("DELETE", self._path(f"/webhooks/{webhook_id}"))


class AsyncWebhooksResource(AsyncV3Resource):
    """Asynchronous webhooks resource (``/webhooks/v3``)."""

    SERVICE_BASE = "/webhooks/v3"

    def list(self, *, page_size: int | None = None) -> AsyncCursorPaginator:
        """Return an async paginator over all webhooks.

        ``GET /webhooks/v3/webhooks``
        """
        kwargs: dict[str, Any] = {}
        if page_size is not None:
            kwargs["page_size"] = page_size
        return self._paginate(
            self._path("/webhooks"),
            Webhook,
            **kwargs,
        )

    async def get_by_id(self, webhook_id: int) -> Webhook:
        """Retrieve a single webhook by ID.

        ``GET /webhooks/v3/webhooks/{webhookId}``
        """
        response = await self._transport.request("GET", self._path(f"/webhooks/{webhook_id}"))
        return self._response.parse_model(response, Webhook)

    async def create(self, webhook: WebhookCreate | dict[str, Any]) -> Webhook:
        """Create a new webhook.

        ``POST /webhooks/v3/webhooks``
        """
        payload = (
            webhook.model_dump(by_alias=True, exclude_none=True)
            if isinstance(webhook, WebhookCreate)
            else webhook
        )
        response = await self._transport.request("POST", self._path("/webhooks"), json=payload)
        return self._response.parse_model(response, Webhook)

    async def update(self, webhook_id: int, webhook: WebhookCreate | dict[str, Any]) -> Webhook:
        """Update an existing webhook.

        ``PUT /webhooks/v3/webhooks/{webhookId}``
        """
        payload = (
            webhook.model_dump(by_alias=True, exclude_none=True)
            if isinstance(webhook, WebhookCreate)
            else webhook
        )
        response = await self._transport.request("PUT", self._path(f"/webhooks/{webhook_id}"), json=payload)
        return self._response.parse_model(response, Webhook)

    async def delete(self, webhook_id: int) -> None:
        """Delete a webhook by ID.

        ``DELETE /webhooks/v3/webhooks/{webhookId}``
        """
        await self._transport.request("DELETE", self._path(f"/webhooks/{webhook_id}"))
