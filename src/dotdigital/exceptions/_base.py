"""Base exception for the Dotdigital SDK."""

from __future__ import annotations


class DotdigitalError(Exception):
    """Base exception for all Dotdigital SDK errors."""

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)
