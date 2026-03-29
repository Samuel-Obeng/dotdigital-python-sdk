"""V2 Scoring resource."""

from __future__ import annotations

from dotdigital.models.scoring import ContactScore
from dotdigital.transport._response import ResponseHandler
from dotdigital.v2.resources._base import AsyncV2Resource, V2Resource


class ScoringResource(V2Resource):
    """Synchronous contact scoring operations (V2 API)."""

    def get_contact_score(self, contact_id: int) -> ContactScore:
        """Get the engagement score for a contact.

        Args:
            contact_id: The contact's numeric ID.

        Returns:
            A ContactScore object.
        """
        response = self._request("GET", f"/scoring/{contact_id}")
        return ResponseHandler.parse_model(response, ContactScore)


class AsyncScoringResource(AsyncV2Resource):
    """Asynchronous contact scoring operations (V2 API)."""

    async def get_contact_score(self, contact_id: int) -> ContactScore:
        """Get the engagement score for a contact.

        Args:
            contact_id: The contact's numeric ID.

        Returns:
            A ContactScore object.
        """
        response = await self._request("GET", f"/scoring/{contact_id}")
        return ResponseHandler.parse_model(response, ContactScore)
