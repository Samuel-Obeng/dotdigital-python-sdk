"""Dotdigital SDK exceptions."""

from dotdigital.exceptions._api import (
    APIError,
    AuthenticationError,
    NotFoundError,
    ServerError,
    ValidationError,
)
from dotdigital.exceptions._base import DotdigitalError
from dotdigital.exceptions._rate_limit import RateLimitError
from dotdigital.exceptions._transport import (
    ConnectionError as DotdigitalConnectionError,
)
from dotdigital.exceptions._transport import (
    TimeoutError as DotdigitalTimeoutError,
)
from dotdigital.exceptions._transport import (
    TransportError,
)

__all__ = [
    "APIError",
    "AuthenticationError",
    "DotdigitalConnectionError",
    "DotdigitalError",
    "DotdigitalTimeoutError",
    "NotFoundError",
    "RateLimitError",
    "ServerError",
    "TransportError",
    "ValidationError",
]
