"""Tests for V3 ContactsResource."""

from __future__ import annotations

import httpx
import pytest
import respx

from dotdigital.models.contacts import Contact, ContactCreate, ContactPatch
from dotdigital.v3.resources.contacts import ContactsResource


V3_BASE = "https://r1-api.dotdigital.com"


class TestV3ContactsGetByIdentifier:
    """Tests for V3 ContactsResource.get_by_identifier()."""

    @respx.mock
    def test_get_by_identifier_returns_contact(self, v3_transport):
        """get_by_identifier() should return a Contact for the given identifier."""
        respx.get(V3_BASE + "/contacts/v3/contact/test@example.com").mock(
            return_value=httpx.Response(
                200,
                json={
                    "id": 42,
                    "email": "test@example.com",
                    "status": "Subscribed",
                    "identifiers": [{"type": "email", "value": "test@example.com"}],
                },
            )
        )

        resource = ContactsResource(v3_transport)
        contact = resource.get_by_identifier("test@example.com")

        assert isinstance(contact, Contact)
        assert contact.id == 42
        assert contact.email == "test@example.com"
        assert contact.identifiers[0]["type"] == "email"

    @respx.mock
    def test_get_by_identifier_with_custom_id(self, v3_transport):
        """get_by_identifier() should work with custom identifier values."""
        respx.get(V3_BASE + "/contacts/v3/contact/cust-789").mock(
            return_value=httpx.Response(
                200,
                json={
                    "id": 789,
                    "email": "custom@example.com",
                    "identifiers": [
                        {"type": "email", "value": "custom@example.com"},
                        {"type": "customerId", "value": "cust-789"},
                    ],
                },
            )
        )

        resource = ContactsResource(v3_transport)
        contact = resource.get_by_identifier("cust-789")

        assert contact.id == 789
        assert len(contact.identifiers) == 2


class TestV3ContactsCreate:
    """Tests for V3 ContactsResource.create()."""

    @respx.mock
    def test_create_with_model(self, v3_transport):
        """create() should accept a ContactCreate model and return a Contact."""
        respx.post(V3_BASE + "/contacts/v3/contact").mock(
            return_value=httpx.Response(
                200,
                json={
                    "id": 100,
                    "email": "new@example.com",
                    "status": "Subscribed",
                },
            )
        )

        resource = ContactsResource(v3_transport)
        payload = ContactCreate(email="new@example.com")
        contact = resource.create(payload)

        assert isinstance(contact, Contact)
        assert contact.id == 100
        assert contact.email == "new@example.com"

    @respx.mock
    def test_create_with_dict(self, v3_transport):
        """create() should accept a plain dict payload and return a Contact."""
        respx.post(V3_BASE + "/contacts/v3/contact").mock(
            return_value=httpx.Response(
                200,
                json={
                    "id": 101,
                    "email": "dict@example.com",
                    "status": "Subscribed",
                },
            )
        )

        resource = ContactsResource(v3_transport)
        contact = resource.create({"email": "dict@example.com"})

        assert isinstance(contact, Contact)
        assert contact.id == 101


class TestV3ContactsUpdate:
    """Tests for V3 ContactsResource.update()."""

    @respx.mock
    def test_update_patches_contact(self, v3_transport):
        """update() should PATCH and return the updated Contact."""
        respx.patch(V3_BASE + "/contacts/v3/contact/test@example.com").mock(
            return_value=httpx.Response(
                200,
                json={
                    "id": 42,
                    "email": "test@example.com",
                    "status": "Subscribed",
                    "lists": [1, 2],
                },
            )
        )

        resource = ContactsResource(v3_transport)
        patch = ContactPatch(lists=[1, 2])
        contact = resource.update("test@example.com", patch)

        assert isinstance(contact, Contact)
        assert contact.lists == [1, 2]

    @respx.mock
    def test_update_with_dict(self, v3_transport):
        """update() should accept a dict payload."""
        respx.patch(V3_BASE + "/contacts/v3/contact/user@test.com").mock(
            return_value=httpx.Response(
                200,
                json={
                    "id": 50,
                    "email": "user@test.com",
                    "status": "Subscribed",
                },
            )
        )

        resource = ContactsResource(v3_transport)
        contact = resource.update("user@test.com", {"lists": [3]})

        assert contact.id == 50


class TestV3ContactsDelete:
    """Tests for V3 ContactsResource.delete()."""

    @respx.mock
    def test_delete_sends_request(self, v3_transport):
        """delete() should send a DELETE request for the identifier."""
        route = respx.delete(V3_BASE + "/contacts/v3/contact/test@example.com").mock(
            return_value=httpx.Response(204)
        )

        resource = ContactsResource(v3_transport)
        resource.delete("test@example.com")

        assert route.called
