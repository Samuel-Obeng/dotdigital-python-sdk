"""V3 Contacts resource — manage individual contacts and bulk operations."""

from __future__ import annotations

from typing import Any

from dotdigital.models.contacts import Contact, ContactCreate, ContactImport, ContactPatch
from dotdigital.v3.resources._base import AsyncV3Resource, V3Resource


class ContactsResource(V3Resource):
    """Synchronous contacts resource (``/contacts/v3``)."""

    SERVICE_BASE = "/contacts/v3"

    # ------------------------------------------------------------------
    # Single-contact operations
    # ------------------------------------------------------------------

    def get_by_identifier(self, identifier: str) -> Contact:
        """Retrieve a contact by any identifier (email, mobile, custom).

        ``GET /contacts/v3/contact/{identifier}``
        """
        response = self._transport.request("GET", self._path(f"/contact/{identifier}"))
        return self._response.parse_model(response, Contact)

    def create(self, contact: ContactCreate | dict[str, Any]) -> Contact:
        """Create a new contact.

        ``POST /contacts/v3/contact``
        """
        if isinstance(contact, ContactCreate):
            payload = contact.model_dump(by_alias=True, exclude_none=True)
        else:
            payload = contact
        response = self._transport.request("POST", self._path("/contact"), json=payload)
        return self._response.parse_model(response, Contact)

    def update(self, identifier: str, patch: ContactPatch | dict[str, Any]) -> Contact:
        """Patch/update an existing contact.

        ``PATCH /contacts/v3/contact/{identifier}``
        """
        payload = patch.model_dump(by_alias=True, exclude_none=True) if isinstance(patch, ContactPatch) else patch
        response = self._transport.request("PATCH", self._path(f"/contact/{identifier}"), json=payload)
        return self._response.parse_model(response, Contact)

    def delete(self, identifier: str) -> None:
        """Delete a contact by identifier.

        ``DELETE /contacts/v3/contact/{identifier}``
        """
        self._transport.request("DELETE", self._path(f"/contact/{identifier}"))

    # ------------------------------------------------------------------
    # Bulk operations
    # ------------------------------------------------------------------

    def bulk_import(self, contacts: list[dict[str, Any]]) -> ContactImport:
        """Import a batch of contacts.

        ``POST /contacts/v3/contacts/import``
        """
        response = self._transport.request("POST", self._path("/contacts/import"), json=contacts)
        return self._response.parse_model(response, ContactImport)

    def bulk_delete(self, identifiers: list[str]) -> None:
        """Delete multiple contacts by their identifiers.

        ``POST /contacts/v3/contacts/delete``
        """
        self._transport.request("POST", self._path("/contacts/delete"), json=identifiers)


class AsyncContactsResource(AsyncV3Resource):
    """Asynchronous contacts resource (``/contacts/v3``)."""

    SERVICE_BASE = "/contacts/v3"

    # ------------------------------------------------------------------
    # Single-contact operations
    # ------------------------------------------------------------------

    async def get_by_identifier(self, identifier: str) -> Contact:
        """Retrieve a contact by any identifier (email, mobile, custom).

        ``GET /contacts/v3/contact/{identifier}``
        """
        response = await self._transport.request("GET", self._path(f"/contact/{identifier}"))
        return self._response.parse_model(response, Contact)

    async def create(self, contact: ContactCreate | dict[str, Any]) -> Contact:
        """Create a new contact.

        ``POST /contacts/v3/contact``
        """
        if isinstance(contact, ContactCreate):
            payload = contact.model_dump(by_alias=True, exclude_none=True)
        else:
            payload = contact
        response = await self._transport.request("POST", self._path("/contact"), json=payload)
        return self._response.parse_model(response, Contact)

    async def update(self, identifier: str, patch: ContactPatch | dict[str, Any]) -> Contact:
        """Patch/update an existing contact.

        ``PATCH /contacts/v3/contact/{identifier}``
        """
        payload = patch.model_dump(by_alias=True, exclude_none=True) if isinstance(patch, ContactPatch) else patch
        response = await self._transport.request("PATCH", self._path(f"/contact/{identifier}"), json=payload)
        return self._response.parse_model(response, Contact)

    async def delete(self, identifier: str) -> None:
        """Delete a contact by identifier.

        ``DELETE /contacts/v3/contact/{identifier}``
        """
        await self._transport.request("DELETE", self._path(f"/contact/{identifier}"))

    # ------------------------------------------------------------------
    # Bulk operations
    # ------------------------------------------------------------------

    async def bulk_import(self, contacts: list[dict[str, Any]]) -> ContactImport:
        """Import a batch of contacts.

        ``POST /contacts/v3/contacts/import``
        """
        response = await self._transport.request("POST", self._path("/contacts/import"), json=contacts)
        return self._response.parse_model(response, ContactImport)

    async def bulk_delete(self, identifiers: list[str]) -> None:
        """Delete multiple contacts by their identifiers.

        ``POST /contacts/v3/contacts/delete``
        """
        await self._transport.request("POST", self._path("/contacts/delete"), json=identifiers)
