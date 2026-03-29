# Dotdigital Python SDK

A Python SDK for the [Dotdigital API](https://developer.dotdigital.com/), providing both synchronous and asynchronous clients for the V2 and V3 REST APIs.

## Installation

```bash
pip install dotdigital
```

## Quick Start

### Basic Auth (V2 API user credentials)

```python
from dotdigital import DotdigitalClient, Region

client = DotdigitalClient(
    region=Region.R1,
    username="apiuser@example.com",
    password="your-api-password",
)

# List address books
books = client.v2.address_books.list()
for book in books:
    print(book.name)

# Get a contact via V3
contact = client.v3.contacts.get_by_identifier("email", "user@example.com")
print(contact.email)

client.close()
```

### OAuth2 Authentication

```python
client = DotdigitalClient(
    region=Region.R1,
    client_id="your-client-id",
    client_secret="your-client-secret",
)
```

### Async Usage

```python
import asyncio
from dotdigital import AsyncDotdigitalClient, Region

async def main():
    async with AsyncDotdigitalClient(
        region=Region.R1,
        username="apiuser@example.com",
        password="your-api-password",
    ) as client:
        books = await client.v2.address_books.list()
        for book in books:
            print(book.name)

asyncio.run(main())
```

### Pagination

```python
# V2: Offset-based pagination (automatic)
for contact in client.v2.contacts.list_all():
    print(contact.email)

# V3: Cursor-based pagination (automatic)
for field in client.v3.data_fields.list():
    print(field.name)
```

## API Coverage

### V2 Resources
- **Address Books** — CRUD, contact management
- **Campaigns** — CRUD, send, summary stats
- **Contacts** — CRUD, resubscribe, bulk operations
- **Transactional Email** — send, batch send
- **SMS** — campaigns, send
- **Programs** — list, enrol contacts
- **Segments** — list, refresh
- **Account Info** — account details, server time
- **Scoring** — contact engagement scores

### V3 Resources
- **Contacts** — CRUD by identifier, bulk import/delete
- **Data Fields** — list, create, delete
- **Custom Identifiers** — list, create, delete
- **Insight Data** — import records, list collections
- **Preferences** — list, update per contact
- **Omnichannel** — send SMS, batch messaging
- **Webhooks** — CRUD

## Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/unit/ -v

# Type checking
mypy src/dotdigital/

# Linting
ruff check src/
```

## License

MIT
