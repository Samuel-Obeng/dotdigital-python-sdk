"""Tests for OffsetPaginator."""

from __future__ import annotations

import httpx
import respx

from dotdigital.auth import BasicAuth
from dotdigital.models.contacts import Contact
from dotdigital.pagination._offset import OffsetPaginator
from dotdigital.transport import HttpTransport

BASE_URL = "https://r1-api.dotdigital.com/v2"


def _make_transport() -> HttpTransport:
    auth = BasicAuth(username="user@example.com", password="pass")
    return HttpTransport(base_url=BASE_URL, auth=auth, max_retries=0)


class TestOffsetPaginator:

    @respx.mock
    def test_iterates_through_multiple_pages(self):
        call_count = 0

        def side_effect(request: httpx.Request) -> httpx.Response:
            nonlocal call_count
            call_count += 1
            if call_count == 1:
                return httpx.Response(200, json=[
                    {"id": 1, "email": "a@test.com"},
                    {"id": 2, "email": "b@test.com"},
                ])
            elif call_count == 2:
                return httpx.Response(200, json=[
                    {"id": 3, "email": "c@test.com"},
                    {"id": 4, "email": "d@test.com"},
                ])
            else:
                return httpx.Response(200, json=[
                    {"id": 5, "email": "e@test.com"},
                ])

        respx.get(url__startswith=BASE_URL + "/contacts").mock(side_effect=side_effect)

        transport = _make_transport()
        paginator = OffsetPaginator(
            transport=transport, path="/contacts", model_class=Contact, page_size=2,
        )
        items = list(paginator)
        assert len(items) == 5
        assert all(isinstance(c, Contact) for c in items)
        assert [c.id for c in items] == [1, 2, 3, 4, 5]
        transport.close()

    @respx.mock
    def test_stops_on_empty_page(self):
        respx.get(url__startswith=BASE_URL + "/contacts").mock(
            return_value=httpx.Response(200, json=[])
        )
        transport = _make_transport()
        paginator = OffsetPaginator(
            transport=transport, path="/contacts", model_class=Contact, page_size=10,
        )
        items = list(paginator)
        assert len(items) == 0
        transport.close()

    @respx.mock
    def test_stops_on_partial_page(self):
        respx.get(url__startswith=BASE_URL + "/contacts").mock(
            return_value=httpx.Response(200, json=[{"id": 1, "email": "only@test.com"}])
        )
        transport = _make_transport()
        paginator = OffsetPaginator(
            transport=transport, path="/contacts", model_class=Contact, page_size=5,
        )
        items = list(paginator)
        assert len(items) == 1
        assert items[0].email == "only@test.com"
        transport.close()

    @respx.mock
    def test_pages_iterator(self):
        call_count = 0

        def side_effect(request: httpx.Request) -> httpx.Response:
            nonlocal call_count
            call_count += 1
            if call_count == 1:
                return httpx.Response(200, json=[
                    {"id": 1, "email": "a@test.com"},
                    {"id": 2, "email": "b@test.com"},
                ])
            else:
                return httpx.Response(200, json=[{"id": 3, "email": "c@test.com"}])

        respx.get(url__startswith=BASE_URL + "/contacts").mock(side_effect=side_effect)

        transport = _make_transport()
        paginator = OffsetPaginator(
            transport=transport, path="/contacts", model_class=Contact, page_size=2,
        )
        pages = list(paginator.pages())
        assert len(pages) == 2
        assert len(pages[0]) == 2
        assert len(pages[1]) == 1
        transport.close()
