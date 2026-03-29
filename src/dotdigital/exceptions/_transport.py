"""Transport-level exceptions for the Dotdigital SDK."""

from __future__ import annotations

from dotdigital.exceptions._base import DotdigitalError


class TransportError(DotdigitalError):
    """Base exception for transport-level errors."""


class ConnectionError(TransportError):  # noqa: A001
    """Failed to connect to the Dotdigital API."""


class TimeoutError(TransportError):  # noqa: A001
    """Request timed out."""
