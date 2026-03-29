"""Tests for CursorPaginator."""

from __future__ import annotations

import httpx
import respx

from dotdigital.auth import BasicAuth
from dotdigital.models.webhooks import Webhook
from dotdigital.pagination._cursor import CursorPaginator
from dotdigital.transport import HttpTransport

BASE_URL = "https://r1-api.dotdigital.com"


def _make_transport() -> HttpTransport:
    auth = BasicAuth(username="user@example.com", password="pass")
    return HttpTransport(base_url=BASE_URL, auth=auth, max_retries=0)


class TestCursorPaginator:

    @respx.mock
    def test_iterates_with_marker_based_pagination(self):
        call_count = 0

        def side_effect(request: httpx.Request) -> httpx.Response:
            nonlocal call_count
            call_count += 1
            if call_count == 1:
                return httpx.Response(200, json={
                    "items": [
                        {"id": 1, "name": "Hook A", "url": "https://a.com", "event": "contact.created", "enabled": True},
                        {"id": 2, "name": "Hook B", "url": "https://b.com", "event": "contact.updated", "enabled": True},
                    ],
                    "links": {
                        "next": BASE_URL + "/webhooks/v3/webhooks?limit=2&marker=abc123",
                    },
                })
            else:
                return httpx.Response(200, json={
                    "items": [
                        {"id": 3, "name": "Hook C", "url": "https://c.com", "event": "contact.deleted", "enabled": False},
                    ],
                    "links": {},
                })

        respx.get(url__startswith=BASE_URL + "/webhooks/v3/webhooks").mock(side_effect=side_effect)

        transport = _make_transport()
        paginator = CursorPaginator(
            transport=transport, path="/webhooks/v3/webhooks", model_class=Webhook, page_size=2,
        )
        items = list(paginator)
        assert len(items) == 3
        assert all(isinstance(w, Webhook) for w in items)
        assert [w.id for w in items] == [1, 2, 3]
        assert items[0].name == "Hook A"
        assert items[2].enabled is False
        transport.close()

    @respx.mock
    def test_stops_when_no_next_link(self):
        respx.get(url__startswith=BASE_URL + "/webhooks/v3/webhooks").mock(
            return_value=httpx.Response(200, json={
                "items": [
                    {"id": 1, "name": "Only Hook", "url": "https://only.com", "event": "send", "enabled": True},
                ],
                "links": {},
            })
        )
        transport = _make_transport()
        paginator = CursorPaginator(
            transport=transport, path="/webhooks/v3/webhooks", model_class=Webhook, page_size=10,
        )
        items = list(paginator)
        assert len(items) == 1
        assert items[0].name == "Only Hook"
        transport.close()

    @respx.mock
    def test_stops_when_empty_items(self):
        respx.get(url__startswith=BASE_URL + "/webhooks/v3/webhooks").mock(
            return_value=httpx.Response(200, json={"items": [], "links": {}})
        )
        transport = _make_transport()
        paginator = CursorPaginator(
            transport=transport, path="/webhooks/v3/webhooks", model_class=Webhook, page_size=10,
        )
        items = list(paginator)
        assert len(items) == 0
        transport.close()

    @respx.mock
    def test_pages_iterator(self):
        call_count = 0

        def side_effect(request: httpx.Request) -> httpx.Response:
            nonlocal call_count
            call_count += 1
            if call_count == 1:
                return httpx.Response(200, json={
                    "items": [
                        {"id": 1, "name": "A", "url": "https://a.com", "event": "e1", "enabled": True},
                        {"id": 2, "name": "B", "url": "https://b.com", "event": "e2", "enabled": True},
                    ],
                    "links": {"next": BASE_URL + "/webhooks/v3/webhooks?limit=2&marker=page2"},
                })
            else:
                return httpx.Response(200, json={
                    "items": [
                        {"id": 3, "name": "C", "url": "https://c.com", "event": "e3", "enabled": False},
                    ],
                    "links": {},
                })

        respx.get(url__startswith=BASE_URL + "/webhooks/v3/webhooks").mock(side_effect=side_effect)

        transport = _make_transport()
        paginator = CursorPaginator(
            transport=transport, path="/webhooks/v3/webhooks", model_class=Webhook, page_size=2,
        )
        pages = list(paginator.pages())
        assert len(pages) == 2
        assert len(pages[0]) == 2
        assert len(pages[1]) == 1
        transport.close()
