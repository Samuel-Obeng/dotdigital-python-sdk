"""Tests for V2 ContactsResource."""

from __future__ import annotations

import httpx
import pytest
import respx

from dotdigital.models.contacts import Contact, ContactCreate
from dotdigital.v2.resources.contacts import ContactsResource


V2_BASE = "https://r1-api.dotdigital.com/v2"


class TestContactsList:
    """Tests for ContactsResource.list()."""

    @respx.mock
    def test_list_returns_contacts(self, v2_transport):
        """list() should return a list of Contact objects."""
        respx.get(V2_BASE + "/contacts").mock(
            return_value=httpx.Response(
                200,
                json=[
                    {"id": 1, "email": "alice@example.com", "status": "Subscribed"},
                    {"id": 2, "email": "bob@example.com", "status": "Subscribed"},
                ],
            )
        )

        resource = ContactsResource(v2_transport)
        contacts = resource.list(select=10, skip=0)

        assert len(contacts) == 2
        assert all(isinstance(c, Contact) for c in contacts)
        assert contacts[0].email == "alice@example.com"
        assert contacts[1].id == 2


class TestContactsGetById:
    """Tests for ContactsResource.get_by_id()."""

    @respx.mock
    def test_get_by_id_returns_contact(self, v2_transport):
        """get_by_id() should return a single Contact."""
        respx.get(V2_BASE + "/contacts/42").mock(
            return_value=httpx.Response(
                200,
                json={
                    "id": 42,
                    "email": "found@example.com",
                    "optInType": "Double",
                    "emailType": "Html",
                    "status": "Subscribed",
                },
            )
        )

        resource = ContactsResource(v2_transport)
        contact = resource.get_by_id(42)

        assert isinstance(contact, Contact)
        assert contact.id == 42
        assert contact.email == "found@example.com"
        assert contact.opt_in_type == "Double"


class TestContactsGetByEmail:
    """Tests for ContactsResource.get_by_email()."""

    @respx.mock
    def test_get_by_email_returns_contact(self, v2_transport):
        """get_by_email() should return a Contact matching the email."""
        respx.get(V2_BASE + "/contacts/test@example.com").mock(
            return_value=httpx.Response(
                200,
                json={
                    "id": 99,
                    "email": "test@example.com",
                    "status": "Subscribed",
                },
            )
        )

        resource = ContactsResource(v2_transport)
        contact = resource.get_by_email("test@example.com")

        assert isinstance(contact, Contact)
        assert contact.id == 99
        assert contact.email == "test@example.com"


class TestContactsCreate:
    """Tests for ContactsResource.create()."""

    @respx.mock
    def test_create_returns_new_contact(self, v2_transport):
        """create() should POST and return the created Contact."""
        respx.post(V2_BASE + "/contacts").mock(
            return_value=httpx.Response(
                200,
                json={
                    "id": 100,
                    "email": "new@example.com",
                    "optInType": "Single",
                    "emailType": "Html",
                    "status": "Subscribed",
                },
            )
        )

        resource = ContactsResource(v2_transport)
        payload = ContactCreate(email="new@example.com", optInType="Single", emailType="Html")
        contact = resource.create(payload)

        assert isinstance(contact, Contact)
        assert contact.id == 100
        assert contact.email == "new@example.com"


class TestContactsDelete:
    """Tests for ContactsResource.delete()."""

    @respx.mock
    def test_delete_sends_request(self, v2_transport):
        """delete() should send a DELETE request for the contact."""
        route = respx.delete(V2_BASE + "/contacts/42").mock(
            return_value=httpx.Response(204)
        )

        resource = ContactsResource(v2_transport)
        resource.delete(42)

        assert route.called
