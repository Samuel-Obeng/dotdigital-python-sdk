"""Pydantic models for the Dotdigital SDK."""

from dotdigital.models.account_info import AccountInfo
from dotdigital.models.address_books import AddressBook, AddressBookCreate
from dotdigital.models.campaigns import Campaign, CampaignCreate, CampaignSend, CampaignSummary
from dotdigital.models.common import ErrorResponse, PaginatedResponse, PaginationLinks
from dotdigital.models.contacts import Contact, ContactCreate, ContactImport, ContactPatch
from dotdigital.models.custom_identifiers import CustomIdentifier
from dotdigital.models.data_fields import DataField, DataFieldCreate
from dotdigital.models.insight_data import InsightDataCollection, InsightDataImport
from dotdigital.models.omnichannel import OmnichannelMessage, OmnichannelSms
from dotdigital.models.phone_validation import PhoneValidationResult
from dotdigital.models.preferences import ConsentRecord, Preference
from dotdigital.models.programs import Enrolment, Program
from dotdigital.models.scoring import ContactScore
from dotdigital.models.segments import Segment, SegmentRefresh
from dotdigital.models.sms import SmsCampaign, SmsSendRequest, SmsSendResult
from dotdigital.models.transactional_email import SendResult, TransactionalEmailSend
from dotdigital.models.webhooks import Webhook, WebhookCreate

__all__ = [
    "AccountInfo",
    "AddressBook",
    "AddressBookCreate",
    "Campaign",
    "CampaignCreate",
    "CampaignSend",
    "CampaignSummary",
    "ConsentRecord",
    "Contact",
    "ContactCreate",
    "ContactImport",
    "ContactPatch",
    "ContactScore",
    "CustomIdentifier",
    "DataField",
    "DataFieldCreate",
    "ErrorResponse",
    "Enrolment",
    "InsightDataCollection",
    "InsightDataImport",
    "OmnichannelMessage",
    "OmnichannelSms",
    "PaginatedResponse",
    "PaginationLinks",
    "PhoneValidationResult",
    "Preference",
    "Program",
    "Segment",
    "SegmentRefresh",
    "SmsCampaign",
    "SmsSendRequest",
    "SmsSendResult",
    "SendResult",
    "TransactionalEmailSend",
    "Webhook",
    "WebhookCreate",
]
