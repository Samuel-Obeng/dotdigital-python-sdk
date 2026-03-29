"""V3 client that exposes every V3 resource as a lazy property."""

from __future__ import annotations

from dotdigital.transport._http import AsyncHttpTransport, HttpTransport
from dotdigital.v3.resources.contacts import AsyncContactsResource, ContactsResource
from dotdigital.v3.resources.custom_identifiers import (
    AsyncCustomIdentifiersResource,
    CustomIdentifiersResource,
)
from dotdigital.v3.resources.data_fields import AsyncDataFieldsResource, DataFieldsResource
from dotdigital.v3.resources.insight_data import AsyncInsightDataResource, InsightDataResource
from dotdigital.v3.resources.omnichannel import AsyncOmnichannelResource, OmnichannelResource
from dotdigital.v3.resources.preferences import AsyncPreferencesResource, PreferencesResource
from dotdigital.v3.resources.webhooks import AsyncWebhooksResource, WebhooksResource


class V3Client:
    """Synchronous Dotdigital V3 API client.

    Lazily instantiates each resource on first access so that only the
    resources actually used incur any overhead.

    Parameters
    ----------
    transport:
        An :class:`HttpTransport` whose ``base_url`` points at the region
        root (e.g. ``https://r1-api.dotdigital.com``).  Each resource
        prepends its own service path (``/contacts/v3``, etc.).
    """

    def __init__(self, transport: HttpTransport) -> None:
        self._transport = transport
        # Lazy caches — populated on first property access.
        self._contacts: ContactsResource | None = None
        self._data_fields: DataFieldsResource | None = None
        self._custom_identifiers: CustomIdentifiersResource | None = None
        self._insight_data: InsightDataResource | None = None
        self._preferences: PreferencesResource | None = None
        self._omnichannel: OmnichannelResource | None = None
        self._webhooks: WebhooksResource | None = None

    # ------------------------------------------------------------------
    # Resource properties
    # ------------------------------------------------------------------

    @property
    def contacts(self) -> ContactsResource:
        """Contacts resource — create, read, update, delete, bulk import."""
        if self._contacts is None:
            self._contacts = ContactsResource(self._transport)
        return self._contacts

    @property
    def data_fields(self) -> DataFieldsResource:
        """Data-fields resource — list, create, delete."""
        if self._data_fields is None:
            self._data_fields = DataFieldsResource(self._transport)
        return self._data_fields

    @property
    def custom_identifiers(self) -> CustomIdentifiersResource:
        """Custom-identifiers resource — list, create, delete."""
        if self._custom_identifiers is None:
            self._custom_identifiers = CustomIdentifiersResource(self._transport)
        return self._custom_identifiers

    @property
    def insight_data(self) -> InsightDataResource:
        """Insight-data resource — import records, list collections."""
        if self._insight_data is None:
            self._insight_data = InsightDataResource(self._transport)
        return self._insight_data

    @property
    def preferences(self) -> PreferencesResource:
        """Preferences resource — list, update for a contact."""
        if self._preferences is None:
            self._preferences = PreferencesResource(self._transport)
        return self._preferences

    @property
    def omnichannel(self) -> OmnichannelResource:
        """Omnichannel resource — send SMS, batch send."""
        if self._omnichannel is None:
            self._omnichannel = OmnichannelResource(self._transport)
        return self._omnichannel

    @property
    def webhooks(self) -> WebhooksResource:
        """Webhooks resource — CRUD operations."""
        if self._webhooks is None:
            self._webhooks = WebhooksResource(self._transport)
        return self._webhooks


class AsyncV3Client:
    """Asynchronous Dotdigital V3 API client.

    Identical interface to :class:`V3Client` but backed by
    :class:`AsyncHttpTransport` and async resource classes.

    Parameters
    ----------
    transport:
        An :class:`AsyncHttpTransport` whose ``base_url`` points at the
        region root (e.g. ``https://r1-api.dotdigital.com``).
    """

    def __init__(self, transport: AsyncHttpTransport) -> None:
        self._transport = transport
        self._contacts: AsyncContactsResource | None = None
        self._data_fields: AsyncDataFieldsResource | None = None
        self._custom_identifiers: AsyncCustomIdentifiersResource | None = None
        self._insight_data: AsyncInsightDataResource | None = None
        self._preferences: AsyncPreferencesResource | None = None
        self._omnichannel: AsyncOmnichannelResource | None = None
        self._webhooks: AsyncWebhooksResource | None = None

    # ------------------------------------------------------------------
    # Resource properties
    # ------------------------------------------------------------------

    @property
    def contacts(self) -> AsyncContactsResource:
        """Contacts resource — create, read, update, delete, bulk import."""
        if self._contacts is None:
            self._contacts = AsyncContactsResource(self._transport)
        return self._contacts

    @property
    def data_fields(self) -> AsyncDataFieldsResource:
        """Data-fields resource — list, create, delete."""
        if self._data_fields is None:
            self._data_fields = AsyncDataFieldsResource(self._transport)
        return self._data_fields

    @property
    def custom_identifiers(self) -> AsyncCustomIdentifiersResource:
        """Custom-identifiers resource — list, create, delete."""
        if self._custom_identifiers is None:
            self._custom_identifiers = AsyncCustomIdentifiersResource(self._transport)
        return self._custom_identifiers

    @property
    def insight_data(self) -> AsyncInsightDataResource:
        """Insight-data resource — import records, list collections."""
        if self._insight_data is None:
            self._insight_data = AsyncInsightDataResource(self._transport)
        return self._insight_data

    @property
    def preferences(self) -> AsyncPreferencesResource:
        """Preferences resource — list, update for a contact."""
        if self._preferences is None:
            self._preferences = AsyncPreferencesResource(self._transport)
        return self._preferences

    @property
    def omnichannel(self) -> AsyncOmnichannelResource:
        """Omnichannel resource — send SMS, batch send."""
        if self._omnichannel is None:
            self._omnichannel = AsyncOmnichannelResource(self._transport)
        return self._omnichannel

    @property
    def webhooks(self) -> AsyncWebhooksResource:
        """Webhooks resource — CRUD operations."""
        if self._webhooks is None:
            self._webhooks = AsyncWebhooksResource(self._transport)
        return self._webhooks
