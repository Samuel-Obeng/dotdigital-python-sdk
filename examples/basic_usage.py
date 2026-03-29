"""Basic synchronous usage of the Dotdigital SDK."""

from dotdigital import DotdigitalClient, Region

def main():
    client = DotdigitalClient(
        region=Region.R1,
        username="apiuser@example.com",
        password="your-password",
    )

    # List address books
    books = client.v2.address_books.list()
    for book in books:
        print(f"Address Book: {book.name} (ID: {book.id})")

    # Get a specific contact
    contact = client.v2.contacts.get_by_email("user@example.com")
    print(f"Contact: {contact.email}, Status: {contact.status}")

    # Create a new address book
    from dotdigital.models import AddressBookCreate
    new_book = client.v2.address_books.create(
        AddressBookCreate(name="My New List", visibility="Private")
    )
    print(f"Created: {new_book.name}")

    # V3: Get contact by identifier
    v3_contact = client.v3.contacts.get_by_identifier("email", "user@example.com")
    print(f"V3 Contact: {v3_contact}")

    client.close()

if __name__ == "__main__":
    main()
