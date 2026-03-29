"""Asynchronous usage of the Dotdigital SDK."""

import asyncio
from dotdigital import AsyncDotdigitalClient, Region

async def main():
    async with AsyncDotdigitalClient(
        region=Region.R1,
        username="apiuser@example.com",
        password="your-password",
    ) as client:
        # List address books
        books = await client.v2.address_books.list()
        for book in books:
            print(f"Address Book: {book.name} (ID: {book.id})")

        # Get a contact
        contact = await client.v2.contacts.get_by_email("user@example.com")
        print(f"Contact: {contact.email}")

        # V3: List data fields
        for field in client.v3.data_fields.list():
            print(f"Field: {field.name}")

if __name__ == "__main__":
    asyncio.run(main())
