"""V2 Address Books resource."""

from __future__ import annotations

from dotdigital._constants import DEFAULT_PAGE_SIZE
from dotdigital.models.address_books import AddressBook, AddressBookCreate
from dotdigital.models.contacts import Contact
from dotdigital.pagination._offset import AsyncOffsetPaginator, OffsetPaginator
from dotdigital.transport._response import ResponseHandler
from dotdigital.v2.resources._base import AsyncV2Resource, V2Resource


class AddressBooksResource(V2Resource):
    """Synchronous address book operations (V2 API)."""

    def list(
        self,
        *,
        select: int = DEFAULT_PAGE_SIZE,
        skip: int = 0,
    ) -> list[AddressBook]:
        """Retrieve a page of address books.

        Args:
            select: Number of address books to return.
            skip: Number of address books to skip.

        Returns:
            A list of AddressBook objects.
        """
        response = self._request(
            "GET",
            "/address-books",
            params={"select": select, "skip": skip},
        )
        return ResponseHandler.parse_model_list(response, AddressBook)

    def list_all(
        self,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> OffsetPaginator[AddressBook]:
        """Return a paginator that iterates over all address books.

        Args:
            page_size: Number of address books per page.

        Returns:
            An OffsetPaginator yielding AddressBook objects.
        """
        return self._paginate("/address-books", AddressBook, page_size=page_size)

    def get_by_id(self, address_book_id: int) -> AddressBook:
        """Get a single address book by ID.

        Args:
            address_book_id: The address book's numeric ID.

        Returns:
            An AddressBook object.
        """
        response = self._request("GET", f"/address-books/{address_book_id}")
        return ResponseHandler.parse_model(response, AddressBook)

    def create(self, address_book: AddressBookCreate) -> AddressBook:
        """Create a new address book.

        Args:
            address_book: An AddressBookCreate payload.

        Returns:
            The created AddressBook.
        """
        response = self._request(
            "POST",
            "/address-books",
            json=address_book.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, AddressBook)

    def update(self, address_book_id: int, address_book: AddressBookCreate) -> AddressBook:
        """Update an existing address book.

        Args:
            address_book_id: The address book's numeric ID.
            address_book: An AddressBookCreate payload with updated fields.

        Returns:
            The updated AddressBook.
        """
        response = self._request(
            "PUT",
            f"/address-books/{address_book_id}",
            json=address_book.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, AddressBook)

    def delete(self, address_book_id: int) -> None:
        """Delete an address book.

        Args:
            address_book_id: The address book's numeric ID.
        """
        self._request("DELETE", f"/address-books/{address_book_id}")

    def list_contacts(
        self,
        address_book_id: int,
        *,
        select: int = DEFAULT_PAGE_SIZE,
        skip: int = 0,
    ) -> list[Contact]:
        """List contacts in an address book.

        Args:
            address_book_id: The address book's numeric ID.
            select: Number of contacts to return.
            skip: Number of contacts to skip.

        Returns:
            A list of Contact objects.
        """
        response = self._request(
            "GET",
            f"/address-books/{address_book_id}/contacts",
            params={"select": select, "skip": skip},
        )
        return ResponseHandler.parse_model_list(response, Contact)

    def list_all_contacts(
        self,
        address_book_id: int,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> OffsetPaginator[Contact]:
        """Return a paginator for all contacts in an address book.

        Args:
            address_book_id: The address book's numeric ID.
            page_size: Number of contacts per page.

        Returns:
            An OffsetPaginator yielding Contact objects.
        """
        return self._paginate(
            f"/address-books/{address_book_id}/contacts",
            Contact,
            page_size=page_size,
        )

    def add_contact(self, address_book_id: int, contact_id: int) -> None:
        """Add a contact to an address book.

        Args:
            address_book_id: The address book's numeric ID.
            contact_id: The contact's numeric ID.
        """
        self._request(
            "POST",
            f"/address-books/{address_book_id}/contacts",
            json={"id": contact_id},
        )

    def delete_contact(self, address_book_id: int, contact_id: int) -> None:
        """Remove a contact from an address book.

        Args:
            address_book_id: The address book's numeric ID.
            contact_id: The contact's numeric ID.
        """
        self._request(
            "DELETE",
            f"/address-books/{address_book_id}/contacts/{contact_id}",
        )


class AsyncAddressBooksResource(AsyncV2Resource):
    """Asynchronous address book operations (V2 API)."""

    async def list(
        self,
        *,
        select: int = DEFAULT_PAGE_SIZE,
        skip: int = 0,
    ) -> list[AddressBook]:
        """Retrieve a page of address books.

        Args:
            select: Number of address books to return.
            skip: Number of address books to skip.

        Returns:
            A list of AddressBook objects.
        """
        response = await self._request(
            "GET",
            "/address-books",
            params={"select": select, "skip": skip},
        )
        return ResponseHandler.parse_model_list(response, AddressBook)

    def list_all(
        self,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> AsyncOffsetPaginator[AddressBook]:
        """Return an async paginator that iterates over all address books.

        Args:
            page_size: Number of address books per page.

        Returns:
            An AsyncOffsetPaginator yielding AddressBook objects.
        """
        return self._paginate("/address-books", AddressBook, page_size=page_size)

    async def get_by_id(self, address_book_id: int) -> AddressBook:
        """Get a single address book by ID.

        Args:
            address_book_id: The address book's numeric ID.

        Returns:
            An AddressBook object.
        """
        response = await self._request("GET", f"/address-books/{address_book_id}")
        return ResponseHandler.parse_model(response, AddressBook)

    async def create(self, address_book: AddressBookCreate) -> AddressBook:
        """Create a new address book.

        Args:
            address_book: An AddressBookCreate payload.

        Returns:
            The created AddressBook.
        """
        response = await self._request(
            "POST",
            "/address-books",
            json=address_book.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, AddressBook)

    async def update(self, address_book_id: int, address_book: AddressBookCreate) -> AddressBook:
        """Update an existing address book.

        Args:
            address_book_id: The address book's numeric ID.
            address_book: An AddressBookCreate payload with updated fields.

        Returns:
            The updated AddressBook.
        """
        response = await self._request(
            "PUT",
            f"/address-books/{address_book_id}",
            json=address_book.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, AddressBook)

    async def delete(self, address_book_id: int) -> None:
        """Delete an address book.

        Args:
            address_book_id: The address book's numeric ID.
        """
        await self._request("DELETE", f"/address-books/{address_book_id}")

    async def list_contacts(
        self,
        address_book_id: int,
        *,
        select: int = DEFAULT_PAGE_SIZE,
        skip: int = 0,
    ) -> list[Contact]:
        """List contacts in an address book.

        Args:
            address_book_id: The address book's numeric ID.
            select: Number of contacts to return.
            skip: Number of contacts to skip.

        Returns:
            A list of Contact objects.
        """
        response = await self._request(
            "GET",
            f"/address-books/{address_book_id}/contacts",
            params={"select": select, "skip": skip},
        )
        return ResponseHandler.parse_model_list(response, Contact)

    def list_all_contacts(
        self,
        address_book_id: int,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> AsyncOffsetPaginator[Contact]:
        """Return an async paginator for all contacts in an address book.

        Args:
            address_book_id: The address book's numeric ID.
            page_size: Number of contacts per page.

        Returns:
            An AsyncOffsetPaginator yielding Contact objects.
        """
        return self._paginate(
            f"/address-books/{address_book_id}/contacts",
            Contact,
            page_size=page_size,
        )

    async def add_contact(self, address_book_id: int, contact_id: int) -> None:
        """Add a contact to an address book.

        Args:
            address_book_id: The address book's numeric ID.
            contact_id: The contact's numeric ID.
        """
        await self._request(
            "POST",
            f"/address-books/{address_book_id}/contacts",
            json={"id": contact_id},
        )

    async def delete_contact(self, address_book_id: int, contact_id: int) -> None:
        """Remove a contact from an address book.

        Args:
            address_book_id: The address book's numeric ID.
            contact_id: The contact's numeric ID.
        """
        await self._request(
            "DELETE",
            f"/address-books/{address_book_id}/contacts/{contact_id}",
        )
