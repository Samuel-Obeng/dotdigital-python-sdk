"""V3 Data Fields resource — manage contact data fields."""

from __future__ import annotations

from typing import Any

from dotdigital.models.data_fields import DataField, DataFieldCreate
from dotdigital.pagination._cursor import AsyncCursorPaginator, CursorPaginator
from dotdigital.v3.resources._base import AsyncV3Resource, V3Resource


class DataFieldsResource(V3Resource):
    """Synchronous data-fields resource (``/contacts/v3``)."""

    SERVICE_BASE = "/contacts/v3"

    def list(self, *, page_size: int | None = None) -> CursorPaginator:
        """Return a paginator over all data fields.

        ``GET /contacts/v3/data-fields``
        """
        kwargs: dict[str, Any] = {}
        if page_size is not None:
            kwargs["page_size"] = page_size
        return self._paginate(
            self._path("/data-fields"),
            DataField,
            **kwargs,
        )

    def create(self, data_field: DataFieldCreate | dict[str, Any]) -> DataField:
        """Create a new data field.

        ``POST /contacts/v3/data-fields``
        """
        payload = (
            data_field.model_dump(by_alias=True, exclude_none=True)
            if isinstance(data_field, DataFieldCreate)
            else data_field
        )
        response = self._transport.request("POST", self._path("/data-fields"), json=payload)
        return self._response.parse_model(response, DataField)

    def delete(self, name: str) -> None:
        """Delete a data field by name.

        ``DELETE /contacts/v3/data-fields/{name}``
        """
        self._transport.request("DELETE", self._path(f"/data-fields/{name}"))


class AsyncDataFieldsResource(AsyncV3Resource):
    """Asynchronous data-fields resource (``/contacts/v3``)."""

    SERVICE_BASE = "/contacts/v3"

    def list(self, *, page_size: int | None = None) -> AsyncCursorPaginator:
        """Return an async paginator over all data fields.

        ``GET /contacts/v3/data-fields``
        """
        kwargs: dict[str, Any] = {}
        if page_size is not None:
            kwargs["page_size"] = page_size
        return self._paginate(
            self._path("/data-fields"),
            DataField,
            **kwargs,
        )

    async def create(self, data_field: DataFieldCreate | dict[str, Any]) -> DataField:
        """Create a new data field.

        ``POST /contacts/v3/data-fields``
        """
        payload = (
            data_field.model_dump(by_alias=True, exclude_none=True)
            if isinstance(data_field, DataFieldCreate)
            else data_field
        )
        response = await self._transport.request("POST", self._path("/data-fields"), json=payload)
        return self._response.parse_model(response, DataField)

    async def delete(self, name: str) -> None:
        """Delete a data field by name.

        ``DELETE /contacts/v3/data-fields/{name}``
        """
        await self._transport.request("DELETE", self._path(f"/data-fields/{name}"))
