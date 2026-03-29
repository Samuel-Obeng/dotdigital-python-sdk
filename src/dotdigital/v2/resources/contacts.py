"""V2 Contacts resource."""

from __future__ import annotations

from typing import Any

from dotdigital._constants import DEFAULT_PAGE_SIZE
from dotdigital.models.contacts import Contact, ContactCreate
from dotdigital.pagination._offset import AsyncOffsetPaginator, OffsetPaginator
from dotdigital.transport._response import ResponseHandler
from dotdigital.v2.resources._base import AsyncV2Resource, V2Resource


class ContactsResource(V2Resource):
    """Synchronous contacts operations (V2 API)."""

    def list(
        self,
        *,
        select: int = DEFAULT_PAGE_SIZE,
        skip: int = 0,
    ) -> list[Contact]:
        """Retrieve a page of contacts.

        Args:
            select: Number of contacts to return (page size).
            skip: Number of contacts to skip (offset).

        Returns:
            A list of Contact objects.
        """
        response = self._request(
            "GET",
            "/contacts",
            params={"select": select, "skip": skip},
        )
        return ResponseHandler.parse_model_list(response, Contact)

    def list_all(
        self,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> OffsetPaginator[Contact]:
        """Return a paginator that iterates over all contacts.

        Args:
            page_size: Number of contacts per page.

        Returns:
            An OffsetPaginator yielding Contact objects.
        """
        return self._paginate("/contacts", Contact, page_size=page_size)

    def get_by_id(self, contact_id: int) -> Contact:
        """Get a single contact by ID.

        Args:
            contact_id: The contact's numeric ID.

        Returns:
            A Contact object.
        """
        response = self._request("GET", f"/contacts/{contact_id}")
        return ResponseHandler.parse_model(response, Contact)

    def get_by_email(self, email: str) -> Contact:
        """Get a single contact by email address.

        Args:
            email: The contact's email address.

        Returns:
            A Contact object.
        """
        response = self._request("GET", f"/contacts/{email}")
        return ResponseHandler.parse_model(response, Contact)

    def create(self, contact: ContactCreate) -> Contact:
        """Create a new contact.

        Args:
            contact: A ContactCreate payload.

        Returns:
            The created Contact.
        """
        response = self._request(
            "POST",
            "/contacts",
            json=contact.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, Contact)

    def delete(self, contact_id: int) -> None:
        """Delete a contact by ID.

        Args:
            contact_id: The contact's numeric ID.
        """
        self._request("DELETE", f"/contacts/{contact_id}")

    def resubscribe(self, contact: dict[str, Any]) -> Contact:
        """Resubscribe a previously unsubscribed contact.

        Args:
            contact: A dict with the resubscription payload
                     (e.g. ``{"unsubscribedContact": {"email": "..."}}``)

        Returns:
            The resubscribed Contact.
        """
        response = self._request("POST", "/contacts/resubscribe", json=contact)
        return ResponseHandler.parse_model(response, Contact)


class AsyncContactsResource(AsyncV2Resource):
    """Asynchronous contacts operations (V2 API)."""

    async def list(
        self,
        *,
        select: int = DEFAULT_PAGE_SIZE,
        skip: int = 0,
    ) -> list[Contact]:
        """Retrieve a page of contacts.

        Args:
            select: Number of contacts to return (page size).
            skip: Number of contacts to skip (offset).

        Returns:
            A list of Contact objects.
        """
        response = await self._request(
            "GET",
            "/contacts",
            params={"select": select, "skip": skip},
        )
        return ResponseHandler.parse_model_list(response, Contact)

    def list_all(
        self,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> AsyncOffsetPaginator[Contact]:
        """Return an async paginator that iterates over all contacts.

        Args:
            page_size: Number of contacts per page.

        Returns:
            An AsyncOffsetPaginator yielding Contact objects.
        """
        return self._paginate("/contacts", Contact, page_size=page_size)

    async def get_by_id(self, contact_id: int) -> Contact:
        """Get a single contact by ID.

        Args:
            contact_id: The contact's numeric ID.

        Returns:
            A Contact object.
        """
        response = await self._request("GET", f"/contacts/{contact_id}")
        return ResponseHandler.parse_model(response, Contact)

    async def get_by_email(self, email: str) -> Contact:
        """Get a single contact by email address.

        Args:
            email: The contact's email address.

        Returns:
            A Contact object.
        """
        response = await self._request("GET", f"/contacts/{email}")
        return ResponseHandler.parse_model(response, Contact)

    async def create(self, contact: ContactCreate) -> Contact:
        """Create a new contact.

        Args:
            contact: A ContactCreate payload.

        Returns:
            The created Contact.
        """
        response = await self._request(
            "POST",
            "/contacts",
            json=contact.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, Contact)

    async def delete(self, contact_id: int) -> None:
        """Delete a contact by ID.

        Args:
            contact_id: The contact's numeric ID.
        """
        await self._request("DELETE", f"/contacts/{contact_id}")

    async def resubscribe(self, contact: dict[str, Any]) -> Contact:
        """Resubscribe a previously unsubscribed contact.

        Args:
            contact: A dict with the resubscription payload
                     (e.g. ``{"unsubscribedContact": {"email": "..."}}``)

        Returns:
            The resubscribed Contact.
        """
        response = await self._request("POST", "/contacts/resubscribe", json=contact)
        return ResponseHandler.parse_model(response, Contact)
