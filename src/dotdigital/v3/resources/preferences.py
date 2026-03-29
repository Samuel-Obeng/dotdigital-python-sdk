"""V3 Preferences resource — manage contact consent preferences."""

from __future__ import annotations

from typing import Any

from dotdigital.models.preferences import ConsentRecord, Preference
from dotdigital.pagination._cursor import AsyncCursorPaginator, CursorPaginator
from dotdigital.v3.resources._base import AsyncV3Resource, V3Resource


class PreferencesResource(V3Resource):
    """Synchronous preferences resource (``/contacts/v3``)."""

    SERVICE_BASE = "/contacts/v3"

    def list(self, *, page_size: int | None = None) -> CursorPaginator:
        """Return a paginator over all preferences.

        ``GET /contacts/v3/preferences``
        """
        kwargs: dict[str, Any] = {}
        if page_size is not None:
            kwargs["page_size"] = page_size
        return self._paginate(
            self._path("/preferences"),
            Preference,
            **kwargs,
        )

    def update_for_contact(
        self,
        identifier: str,
        preferences: list[ConsentRecord] | list[dict[str, Any]],
    ) -> None:
        """Update preference opt-ins for a contact.

        ``PUT /contacts/v3/contact/{identifier}/preferences``
        """
        payload = [
            p.model_dump(by_alias=True, exclude_none=True) if isinstance(p, ConsentRecord) else p
            for p in preferences
        ]
        self._transport.request(
            "PUT",
            self._path(f"/contact/{identifier}/preferences"),
            json=payload,
        )


class AsyncPreferencesResource(AsyncV3Resource):
    """Asynchronous preferences resource (``/contacts/v3``)."""

    SERVICE_BASE = "/contacts/v3"

    def list(self, *, page_size: int | None = None) -> AsyncCursorPaginator:
        """Return an async paginator over all preferences.

        ``GET /contacts/v3/preferences``
        """
        kwargs: dict[str, Any] = {}
        if page_size is not None:
            kwargs["page_size"] = page_size
        return self._paginate(
            self._path("/preferences"),
            Preference,
            **kwargs,
        )

    async def update_for_contact(
        self,
        identifier: str,
        preferences: list[ConsentRecord] | list[dict[str, Any]],
    ) -> None:
        """Update preference opt-ins for a contact.

        ``PUT /contacts/v3/contact/{identifier}/preferences``
        """
        payload = [
            p.model_dump(by_alias=True, exclude_none=True) if isinstance(p, ConsentRecord) else p
            for p in preferences
        ]
        await self._transport.request(
            "PUT",
            self._path(f"/contact/{identifier}/preferences"),
            json=payload,
        )
