"""Dotdigital Python SDK — sync and async clients for the Dotdigital API."""

from dotdigital._constants import Region
from dotdigital._version import __version__
from dotdigital.client import AsyncDotdigitalClient, DotdigitalClient

__all__ = [
    "AsyncDotdigitalClient",
    "DotdigitalClient",
    "Region",
    "__version__",
]
