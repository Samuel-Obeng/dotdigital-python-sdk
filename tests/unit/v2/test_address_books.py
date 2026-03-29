"""Tests for V2 AddressBooksResource."""

from __future__ import annotations

import httpx
import pytest
import respx

from dotdigital.models.address_books import AddressBook, AddressBookCreate
from dotdigital.v2.resources.address_books import AddressBooksResource


V2_BASE = "https://r1-api.dotdigital.com/v2"


class TestAddressBooksList:
    """Tests for AddressBooksResource.list()."""

    @respx.mock
    def test_list_returns_address_books(self, v2_transport):
        """list() should return a list of AddressBook objects."""
        respx.get(V2_BASE + "/address-books").mock(
            return_value=httpx.Response(
                200,
                json=[
                    {"id": 1, "name": "Newsletter", "visibility": "Public", "contacts": 500},
                    {"id": 2, "name": "VIP List", "visibility": "Private", "contacts": 50},
                ],
            )
        )

        resource = AddressBooksResource(v2_transport)
        books = resource.list(select=10, skip=0)

        assert len(books) == 2
        assert all(isinstance(b, AddressBook) for b in books)
        assert books[0].name == "Newsletter"
        assert books[0].visibility == "Public"
        assert books[0].contacts == 500
        assert books[1].name == "VIP List"


class TestAddressBooksGetById:
    """Tests for AddressBooksResource.get_by_id()."""

    @respx.mock
    def test_get_by_id_returns_address_book(self, v2_transport):
        """get_by_id() should return a single AddressBook."""
        respx.get(V2_BASE + "/address-books/10").mock(
            return_value=httpx.Response(
                200,
                json={
                    "id": 10,
                    "name": "Test Book",
                    "visibility": "Private",
                    "contacts": 123,
                },
            )
        )

        resource = AddressBooksResource(v2_transport)
        book = resource.get_by_id(10)

        assert isinstance(book, AddressBook)
        assert book.id == 10
        assert book.name == "Test Book"
        assert book.contacts == 123


class TestAddressBooksCreate:
    """Tests for AddressBooksResource.create()."""

    @respx.mock
    def test_create_returns_new_address_book(self, v2_transport):
        """create() should POST and return the created AddressBook."""
        respx.post(V2_BASE + "/address-books").mock(
            return_value=httpx.Response(
                200,
                json={
                    "id": 20,
                    "name": "New List",
                    "visibility": "Private",
                    "contacts": 0,
                },
            )
        )

        resource = AddressBooksResource(v2_transport)
        payload = AddressBookCreate(name="New List", visibility="Private")
        book = resource.create(payload)

        assert isinstance(book, AddressBook)
        assert book.id == 20
        assert book.name == "New List"
        assert book.contacts == 0


class TestAddressBooksDelete:
    """Tests for AddressBooksResource.delete()."""

    @respx.mock
    def test_delete_sends_request(self, v2_transport):
        """delete() should send a DELETE request for the address book."""
        route = respx.delete(V2_BASE + "/address-books/10").mock(
            return_value=httpx.Response(204)
        )

        resource = AddressBooksResource(v2_transport)
        resource.delete(10)

        assert route.called
