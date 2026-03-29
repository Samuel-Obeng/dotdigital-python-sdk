"""V2 API client that exposes all V2 resources."""

from __future__ import annotations

from dotdigital.transport._http import AsyncHttpTransport, HttpTransport
from dotdigital.v2.resources.account_info import AccountInfoResource, AsyncAccountInfoResource
from dotdigital.v2.resources.address_books import AddressBooksResource, AsyncAddressBooksResource
from dotdigital.v2.resources.campaigns import AsyncCampaignsResource, CampaignsResource
from dotdigital.v2.resources.contacts import AsyncContactsResource, ContactsResource
from dotdigital.v2.resources.programs import AsyncProgramsResource, ProgramsResource
from dotdigital.v2.resources.scoring import AsyncScoringResource, ScoringResource
from dotdigital.v2.resources.segments import AsyncSegmentsResource, SegmentsResource
from dotdigital.v2.resources.sms import AsyncSmsResource, SmsResource
from dotdigital.v2.resources.transactional_email import (
    AsyncTransactionalEmailResource,
    TransactionalEmailResource,
)


class V2Client:
    """Synchronous client for the Dotdigital V2 API.

    Each resource is exposed as a lazy property so it is only
    instantiated when first accessed.

    Args:
        transport: An ``HttpTransport`` configured for the V2 base URL.
    """

    def __init__(self, transport: HttpTransport) -> None:
        self._transport = transport
        # Internal cache for lazy-loaded resource instances
        self._contacts: ContactsResource | None = None
        self._address_books: AddressBooksResource | None = None
        self._campaigns: CampaignsResource | None = None
        self._transactional_email: TransactionalEmailResource | None = None
        self._sms: SmsResource | None = None
        self._programs: ProgramsResource | None = None
        self._segments: SegmentsResource | None = None
        self._account_info: AccountInfoResource | None = None
        self._scoring: ScoringResource | None = None

    @property
    def contacts(self) -> ContactsResource:
        """Contacts resource for managing contacts."""
        if self._contacts is None:
            self._contacts = ContactsResource(self._transport)
        return self._contacts

    @property
    def address_books(self) -> AddressBooksResource:
        """Address books resource for managing lists."""
        if self._address_books is None:
            self._address_books = AddressBooksResource(self._transport)
        return self._address_books

    @property
    def campaigns(self) -> CampaignsResource:
        """Campaigns resource for managing and sending campaigns."""
        if self._campaigns is None:
            self._campaigns = CampaignsResource(self._transport)
        return self._campaigns

    @property
    def transactional_email(self) -> TransactionalEmailResource:
        """Transactional email resource for triggered sends."""
        if self._transactional_email is None:
            self._transactional_email = TransactionalEmailResource(self._transport)
        return self._transactional_email

    @property
    def sms(self) -> SmsResource:
        """SMS resource for SMS campaigns and sends."""
        if self._sms is None:
            self._sms = SmsResource(self._transport)
        return self._sms

    @property
    def programs(self) -> ProgramsResource:
        """Programs resource for automations."""
        if self._programs is None:
            self._programs = ProgramsResource(self._transport)
        return self._programs

    @property
    def segments(self) -> SegmentsResource:
        """Segments resource for managing segments."""
        if self._segments is None:
            self._segments = SegmentsResource(self._transport)
        return self._segments

    @property
    def account_info(self) -> AccountInfoResource:
        """Account info resource for account details."""
        if self._account_info is None:
            self._account_info = AccountInfoResource(self._transport)
        return self._account_info

    @property
    def scoring(self) -> ScoringResource:
        """Scoring resource for contact engagement scores."""
        if self._scoring is None:
            self._scoring = ScoringResource(self._transport)
        return self._scoring


class AsyncV2Client:
    """Asynchronous client for the Dotdigital V2 API.

    Each resource is exposed as a lazy property so it is only
    instantiated when first accessed.

    Args:
        transport: An ``AsyncHttpTransport`` configured for the V2 base URL.
    """

    def __init__(self, transport: AsyncHttpTransport) -> None:
        self._transport = transport
        # Internal cache for lazy-loaded resource instances
        self._contacts: AsyncContactsResource | None = None
        self._address_books: AsyncAddressBooksResource | None = None
        self._campaigns: AsyncCampaignsResource | None = None
        self._transactional_email: AsyncTransactionalEmailResource | None = None
        self._sms: AsyncSmsResource | None = None
        self._programs: AsyncProgramsResource | None = None
        self._segments: AsyncSegmentsResource | None = None
        self._account_info: AsyncAccountInfoResource | None = None
        self._scoring: AsyncScoringResource | None = None

    @property
    def contacts(self) -> AsyncContactsResource:
        """Contacts resource for managing contacts."""
        if self._contacts is None:
            self._contacts = AsyncContactsResource(self._transport)
        return self._contacts

    @property
    def address_books(self) -> AsyncAddressBooksResource:
        """Address books resource for managing lists."""
        if self._address_books is None:
            self._address_books = AsyncAddressBooksResource(self._transport)
        return self._address_books

    @property
    def campaigns(self) -> AsyncCampaignsResource:
        """Campaigns resource for managing and sending campaigns."""
        if self._campaigns is None:
            self._campaigns = AsyncCampaignsResource(self._transport)
        return self._campaigns

    @property
    def transactional_email(self) -> AsyncTransactionalEmailResource:
        """Transactional email resource for triggered sends."""
        if self._transactional_email is None:
            self._transactional_email = AsyncTransactionalEmailResource(self._transport)
        return self._transactional_email

    @property
    def sms(self) -> AsyncSmsResource:
        """SMS resource for SMS campaigns and sends."""
        if self._sms is None:
            self._sms = AsyncSmsResource(self._transport)
        return self._sms

    @property
    def programs(self) -> AsyncProgramsResource:
        """Programs resource for automations."""
        if self._programs is None:
            self._programs = AsyncProgramsResource(self._transport)
        return self._programs

    @property
    def segments(self) -> AsyncSegmentsResource:
        """Segments resource for managing segments."""
        if self._segments is None:
            self._segments = AsyncSegmentsResource(self._transport)
        return self._segments

    @property
    def account_info(self) -> AsyncAccountInfoResource:
        """Account info resource for account details."""
        if self._account_info is None:
            self._account_info = AsyncAccountInfoResource(self._transport)
        return self._account_info

    @property
    def scoring(self) -> AsyncScoringResource:
        """Scoring resource for contact engagement scores."""
        if self._scoring is None:
            self._scoring = AsyncScoringResource(self._transport)
        return self._scoring
