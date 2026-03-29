"""V2 Programs resource."""

from __future__ import annotations

from dotdigital._constants import DEFAULT_PAGE_SIZE
from dotdigital.models.programs import Enrolment, Program
from dotdigital.pagination._offset import AsyncOffsetPaginator, OffsetPaginator
from dotdigital.transport._response import ResponseHandler
from dotdigital.v2.resources._base import AsyncV2Resource, V2Resource


class ProgramsResource(V2Resource):
    """Synchronous program / automation operations (V2 API)."""

    def list(
        self,
        *,
        select: int = DEFAULT_PAGE_SIZE,
        skip: int = 0,
    ) -> list[Program]:
        """Retrieve a page of programs.

        Args:
            select: Number of programs to return.
            skip: Number of programs to skip.

        Returns:
            A list of Program objects.
        """
        response = self._request(
            "GET",
            "/programs",
            params={"select": select, "skip": skip},
        )
        return ResponseHandler.parse_model_list(response, Program)

    def list_all(
        self,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> OffsetPaginator[Program]:
        """Return a paginator that iterates over all programs.

        Args:
            page_size: Number of programs per page.

        Returns:
            An OffsetPaginator yielding Program objects.
        """
        return self._paginate("/programs", Program, page_size=page_size)

    def get_by_id(self, program_id: int) -> Program:
        """Get a single program by ID.

        Args:
            program_id: The program's numeric ID.

        Returns:
            A Program object.
        """
        response = self._request("GET", f"/programs/{program_id}")
        return ResponseHandler.parse_model(response, Program)

    def enrol(self, enrolment: Enrolment) -> Enrolment:
        """Enrol contacts into a program.

        Args:
            enrolment: An Enrolment payload specifying the program and
                       contacts / address book.

        Returns:
            The Enrolment result.
        """
        response = self._request(
            "POST",
            "/programs/enrolments",
            json=enrolment.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, Enrolment)


class AsyncProgramsResource(AsyncV2Resource):
    """Asynchronous program / automation operations (V2 API)."""

    async def list(
        self,
        *,
        select: int = DEFAULT_PAGE_SIZE,
        skip: int = 0,
    ) -> list[Program]:
        """Retrieve a page of programs.

        Args:
            select: Number of programs to return.
            skip: Number of programs to skip.

        Returns:
            A list of Program objects.
        """
        response = await self._request(
            "GET",
            "/programs",
            params={"select": select, "skip": skip},
        )
        return ResponseHandler.parse_model_list(response, Program)

    def list_all(
        self,
        *,
        page_size: int = DEFAULT_PAGE_SIZE,
    ) -> AsyncOffsetPaginator[Program]:
        """Return an async paginator that iterates over all programs.

        Args:
            page_size: Number of programs per page.

        Returns:
            An AsyncOffsetPaginator yielding Program objects.
        """
        return self._paginate("/programs", Program, page_size=page_size)

    async def get_by_id(self, program_id: int) -> Program:
        """Get a single program by ID.

        Args:
            program_id: The program's numeric ID.

        Returns:
            A Program object.
        """
        response = await self._request("GET", f"/programs/{program_id}")
        return ResponseHandler.parse_model(response, Program)

    async def enrol(self, enrolment: Enrolment) -> Enrolment:
        """Enrol contacts into a program.

        Args:
            enrolment: An Enrolment payload specifying the program and
                       contacts / address book.

        Returns:
            The Enrolment result.
        """
        response = await self._request(
            "POST",
            "/programs/enrolments",
            json=enrolment.model_dump(by_alias=True, exclude_none=True),
        )
        return ResponseHandler.parse_model(response, Enrolment)
