"""Base model configuration for the Dotdigital SDK."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class DotdigitalModel(BaseModel):
    """Base model with shared config for all Dotdigital models."""

    model_config = ConfigDict(
        populate_by_name=True,
        str_strip_whitespace=True,
        from_attributes=True,
    )
