"""Pagination examples for the Dotdigital SDK."""

from dotdigital import DotdigitalClient, Region

def main():
    client = DotdigitalClient(
        region=Region.R1,
        username="apiuser@example.com",
        password="your-password",
    )

    # V2: Iterate all contacts using offset pagination
    print("All contacts (auto-paginated):")
    for contact in client.v2.contacts.list_all():
        print(f"  {contact.email}")

    # V2: Paginate address books manually (page by page)
    print("\nAddress books (page by page):")
    paginator = client.v2.address_books.list_all()
    for page in paginator.pages():
        print(f"  Page with {len(page)} items")
        for book in page:
            print(f"    {book.name}")

    # V3: Cursor-based pagination for data fields
    print("\nData fields (v3 cursor pagination):")
    for field in client.v3.data_fields.list():
        print(f"  {field.name} ({field.type})")

    client.close()

if __name__ == "__main__":
    main()
