"""Unified Dotdigital client wrapping V2 and V3 APIs."""

from __future__ import annotations

from dotdigital._base_client import ClientConfig
from dotdigital._constants import DEFAULT_MAX_RETRIES, DEFAULT_TIMEOUT, Region
from dotdigital.transport._http import AsyncHttpTransport, HttpTransport
from dotdigital.v2.client import AsyncV2Client, V2Client
from dotdigital.v3.client import AsyncV3Client, V3Client


class DotdigitalClient:
    """Synchronous client for both Dotdigital V2 and V3 APIs.

    Usage::

        client = DotdigitalClient(
            region=Region.R1,
            username="apiuser@example.com",
            password="secret",
        )
        books = client.v2.address_books.list()
        contact = client.v3.contacts.get_by_identifier("email", "user@example.com")
    """

    def __init__(
        self,
        *,
        region: str | Region = Region.R1,
        username: str | None = None,
        password: str | None = None,
        client_id: str | None = None,
        client_secret: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
    ) -> None:
        config = ClientConfig(
            region=region,
            username=username,
            password=password,
            client_id=client_id,
            client_secret=client_secret,
            timeout=timeout,
            max_retries=max_retries,
        )
        self._v2_transport = HttpTransport(
            base_url=config.v2_base_url,
            auth=config.auth,
            timeout=config.timeout,
            max_retries=config.max_retries,
        )
        self._v3_transport = HttpTransport(
            base_url=config.v3_base_url,
            auth=config.auth,
            timeout=config.timeout,
            max_retries=config.max_retries,
        )
        self._v2: V2Client | None = None
        self._v3: V3Client | None = None

    @property
    def v2(self) -> V2Client:
        if self._v2 is None:
            self._v2 = V2Client(self._v2_transport)
        return self._v2

    @property
    def v3(self) -> V3Client:
        if self._v3 is None:
            self._v3 = V3Client(self._v3_transport)
        return self._v3

    def close(self) -> None:
        self._v2_transport.close()
        self._v3_transport.close()

    def __enter__(self) -> DotdigitalClient:
        return self

    def __exit__(self, *args: object) -> None:
        self.close()


class AsyncDotdigitalClient:
    """Asynchronous client for both Dotdigital V2 and V3 APIs.

    Usage::

        async with AsyncDotdigitalClient(
            region=Region.R1,
            username="apiuser@example.com",
            password="secret",
        ) as client:
            books = await client.v2.address_books.list()
            contact = await client.v3.contacts.get_by_identifier("email", "user@example.com")
    """

    def __init__(
        self,
        *,
        region: str | Region = Region.R1,
        username: str | None = None,
        password: str | None = None,
        client_id: str | None = None,
        client_secret: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
    ) -> None:
        config = ClientConfig(
            region=region,
            username=username,
            password=password,
            client_id=client_id,
            client_secret=client_secret,
            timeout=timeout,
            max_retries=max_retries,
        )
        self._v2_transport = AsyncHttpTransport(
            base_url=config.v2_base_url,
            auth=config.auth,
            timeout=config.timeout,
            max_retries=config.max_retries,
        )
        self._v3_transport = AsyncHttpTransport(
            base_url=config.v3_base_url,
            auth=config.auth,
            timeout=config.timeout,
            max_retries=config.max_retries,
        )
        self._v2: AsyncV2Client | None = None
        self._v3: AsyncV3Client | None = None

    @property
    def v2(self) -> AsyncV2Client:
        if self._v2 is None:
            self._v2 = AsyncV2Client(self._v2_transport)
        return self._v2

    @property
    def v3(self) -> AsyncV3Client:
        if self._v3 is None:
            self._v3 = AsyncV3Client(self._v3_transport)
        return self._v3

    async def close(self) -> None:
        await self._v2_transport.close()
        await self._v3_transport.close()

    async def __aenter__(self) -> AsyncDotdigitalClient:
        return self

    async def __aexit__(self, *args: object) -> None:
        await self.close()
