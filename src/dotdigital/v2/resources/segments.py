"""V2 Segments resource."""

from __future__ import annotations

from dotdigital._constants import DEFAULT_PAGE_SIZE
from dotdigital.models.segments import Segment, SegmentRefresh
from dotdigital.pagination._offset import AsyncOffsetPaginator, OffsetPaginator
from dotdigital.transport._response import ResponseHandler
from dotdigital.v2.resources._base import AsyncV2Resource, V2Resource


class SegmentsResource(V2Resource):
    """Synchronous segment operations (V2 API)."""

    def list(
        self,
        *,
        select: int = DEFAULT_PAGE_SIZE,
        skip: int = 0,
    ) -> list[Segment]:
        """Retrieve a page of segments.

        Args:
            select: Number of segments to return.
            skip: Number of segments to skip.

        Returns:
            A list of Segment objects.
        """
        response = self._request(
            "GET",
            "/segments",
            params={"select": select, "skip": skip},
        )
        return ResponseHandler.parse_model_list(response, Segment)

    def list_all(
        self,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> OffsetPaginator[Segment]:
        """Return a paginator that iterates over all segments.

        Args:
            page_size: Number of segments per page.

        Returns:
            An OffsetPaginator yielding Segment objects.
        """
        return self._paginate("/segments", Segment, page_size=page_size)

    def refresh(self, segment_id: int) -> SegmentRefresh:
        """Refresh a segment.

        Args:
            segment_id: The segment's numeric ID.

        Returns:
            A SegmentRefresh result.
        """
        response = self._request("POST", f"/segments/refresh/{segment_id}")
        return ResponseHandler.parse_model(response, SegmentRefresh)


class AsyncSegmentsResource(AsyncV2Resource):
    """Asynchronous segment operations (V2 API)."""

    async def list(
        self,
        *,
        select: int = DEFAULT_PAGE_SIZE,
        skip: int = 0,
    ) -> list[Segment]:
        """Retrieve a page of segments.

        Args:
            select: Number of segments to return.
            skip: Number of segments to skip.

        Returns:
            A list of Segment objects.
        """
        response = await self._request(
            "GET",
            "/segments",
            params={"select": select, "skip": skip},
        )
        return ResponseHandler.parse_model_list(response, Segment)

    def list_all(
        self,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> AsyncOffsetPaginator[Segment]:
        """Return an async paginator that iterates over all segments.

        Args:
            page_size: Number of segments per page.

        Returns:
            An AsyncOffsetPaginator yielding Segment objects.
        """
        return self._paginate("/segments", Segment, page_size=page_size)

    async def refresh(self, segment_id: int) -> SegmentRefresh:
        """Refresh a segment.

        Args:
            segment_id: The segment's numeric ID.

        Returns:
            A SegmentRefresh result.
        """
        response = await self._request("POST", f"/segments/refresh/{segment_id}")
        return ResponseHandler.parse_model(response, SegmentRefresh)
