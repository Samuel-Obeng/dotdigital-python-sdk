"""Constants for the Dotdigital SDK."""

from __future__ import annotations

from enum import Enum


class Region(str, Enum):
    """Dotdigital API regions."""

    R1 = "r1-api.dotdigital.com"
    R2 = "r2-api.dotdigital.com"
    R3 = "r3-api.dotdigital.com"


class RateLimitTier(str, Enum):
    """Rate limit tiers returned by the API."""

    TIER_1 = "Tier 1"
    TIER_2 = "Tier 2"
    TIER_3 = "Tier 3"
    TIER_4 = "Tier 4"


# URL templates
V2_BASE_URL = "https://{region}/v2"
V3_BASE_URL = "https://{region}"

# Default configuration
DEFAULT_TIMEOUT = 30.0
DEFAULT_MAX_RETRIES = 3
DEFAULT_RETRY_BACKOFF_FACTOR = 0.5
DEFAULT_PAGE_SIZE = 1000
DEFAULT_V3_PAGE_SIZE = 100

# Rate limit header names
RATE_LIMIT_REMAINING_HEADER = "X-RateLimit-Remaining"
RATE_LIMIT_LIMIT_HEADER = "X-RateLimit-Limit"
RATE_LIMIT_RESET_HEADER = "X-RateLimit-Reset"
RATE_LIMIT_TIER_HEADER = "X-RateLimit-Tier"
