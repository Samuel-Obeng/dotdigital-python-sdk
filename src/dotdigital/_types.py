"""Shared type aliases for the Dotdigital SDK."""

from __future__ import annotations

from typing import Any

# Common type aliases
JsonDict = dict[str, Any]
JsonList = list[JsonDict]
Headers = dict[str, str]
QueryParams = dict[str, str | int | bool | None]
