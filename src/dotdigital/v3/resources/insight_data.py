"""V3 Insight Data resource — import records and list collections."""

from __future__ import annotations

from typing import Any

from dotdigital.models.insight_data import InsightDataCollection, InsightDataImport
from dotdigital.pagination._cursor import AsyncCursorPaginator, CursorPaginator
from dotdigital.v3.resources._base import AsyncV3Resource, V3Resource


class InsightDataResource(V3Resource):
    """Synchronous insight-data resource (``/insightData/v3``)."""

    SERVICE_BASE = "/insightData/v3"

    def import_records(
        self,
        collection_name: str,
        records: list[dict[str, Any]],
    ) -> InsightDataImport:
        """Import records into an insight data collection.

        ``POST /insightData/v3/{collectionName}/import``
        """
        response = self._transport.request(
            "POST",
            self._path(f"/{collection_name}/import"),
            json=records,
        )
        return self._response.parse_model(response, InsightDataImport)

    def list_collections(self, *, page_size: int | None = None) -> CursorPaginator:
        """Return a paginator over insight data collections.

        ``GET /insightData/v3/collections``
        """
        kwargs: dict[str, Any] = {}
        if page_size is not None:
            kwargs["page_size"] = page_size
        return self._paginate(
            self._path("/collections"),
            InsightDataCollection,
            **kwargs,
        )


class AsyncInsightDataResource(AsyncV3Resource):
    """Asynchronous insight-data resource (``/insightData/v3``)."""

    SERVICE_BASE = "/insightData/v3"

    async def import_records(
        self,
        collection_name: str,
        records: list[dict[str, Any]],
    ) -> InsightDataImport:
        """Import records into an insight data collection.

        ``POST /insightData/v3/{collectionName}/import``
        """
        response = await self._transport.request(
            "POST",
            self._path(f"/{collection_name}/import"),
            json=records,
        )
        return self._response.parse_model(response, InsightDataImport)

    def list_collections(self, *, page_size: int | None = None) -> AsyncCursorPaginator:
        """Return an async paginator over insight data collections.

        ``GET /insightData/v3/collections``
        """
        kwargs: dict[str, Any] = {}
        if page_size is not None:
            kwargs["page_size"] = page_size
        return self._paginate(
            self._path("/collections"),
            InsightDataCollection,
            **kwargs,
        )
