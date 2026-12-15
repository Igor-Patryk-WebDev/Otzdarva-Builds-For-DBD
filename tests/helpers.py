from typing import Any, Optional

import requests
from requests import Response, Session


class TestHelper:
    """TestHelper is a utility object containing a variety of functions for automated application testing

    Functions:
      check(),
      result(),
      summary(),
    """

    def __init__(self) -> None:
        self.passed = 0
        self.failed = 0
        self.results: list[dict[str, Any]] = []

    def check(
        self, name: str, condition: bool, response: Optional[Response] = None
    ) -> bool:
        """Check evaluates a test condition and updates result counters.

        Args:
          name: Name of a test case.
          condition: Condition determinating wether the test passes.
          response: Optional HTTP response to display the status code.

        Returns:
          True if passes, otherwise False
        """

        status = f"--> {response.status_code}" if response is not None else ""

        if condition:
            print(f"[PASS] {name} {status}")
            self.passed += 1
        else:
            print(f"[FAIL] {name} {status}")
            self.failed += 1

        self.results.append(
            {
                "name": name,
                "passed": condition,
                "statusCode": (response.status_code if response is not None else None),
            }
        )

        return condition

    def get_report(self) -> dict[str, Any]:
        """Returns a structured report of executed checks."""

        return {
            "passed": self.passed,
            "failed": self.failed,
            "success": self.result(),
            "checks": self.results,
        }

    def summary(self) -> None:
        """Summary represents a total of both passed and failed checks"""

        print(f"Passed: {self.passed}")
        print(f"Failed: {self.failed}")

    def result(self) -> bool:
        """Result returns wether all executed checks are passed"""

        return self.failed == 0


class Admin:
    """Manages administrator authentication and HTTP sessions.

    Functions:
      login(),
      logout(),
      check_session(),
      close()
    """

    def __init__(self, BASE_URL: str, username: str, password: str) -> None:
        self.BASE_URL = BASE_URL
        self.payload = {"username": username, "password": password}
        self.session = Session()

    def login(self) -> Response:
        """Authenticates the administrator and establishes a session."""
        return self.session.post(
            f"{self.BASE_URL}/login.php",
            timeout=20,
            json=self.payload,
            allow_redirects=False,
        )

    def logout(self) -> Response:
        """Terminates administrator session"""

        return self.session.post(
            f"{self.BASE_URL}/logout.php", timeout=20, allow_redirects=False
        )

    def check_session(self) -> Response:
        """Retrieves the current authentication status."""

        return self.session.get(
            f"{self.BASE_URL}/session.php", timeout=20, allow_redirects=False
        )

    def close(self) -> None:
        """Closes existing session"""

        self.session.close()


class Find:
    """Provides a json searching functions.

    Functions:
      find_build(),
      find_announcement()
    """

    def __init__(self, BUILDS_URL, ANNOUNCEMENT_URL) -> None:
        self.BUILDS_URL = BUILDS_URL
        self.ANNOUNCEMENT_URL = ANNOUNCEMENT_URL

    @staticmethod
    def find_build(
        data: dict[str, Any],
        category: str,
        group_name: str,
        build_name: str,
    ) -> Optional[dict[str, Any]]:
        """Finds a build by category, character and build name."""

        for group in data.get(category, []):
            if group["name"] == group_name:
                for build in group["builds"]:
                    if build["name"] == build_name:
                        return build

    @staticmethod
    def find_announcement(
        data: dict[str, Any], announcement_id: str
    ) -> Optional[dict[str, Any]]:
        """Finds a announcement by it's unique ID"""

        for announcement in data["alerts"]:
            if announcement["id"] == announcement_id:
                return announcement

    @staticmethod
    def find_group(
        data: dict[str, Any],
        category: str,
        group_name: str,
    ) -> Optional[dict[str, Any]]:
        """Finds a build group by category and group name."""

        for group in data.get(category, []):
            if group["name"] == group_name:
                return group

        return None


class Fetch:
    """Provides utilities for retrieving JSON data."""

    @staticmethod
    def get_json(
        url: str,
        session: Optional[Session] = None,
    ) -> dict[str, Any]:
        """Retrieves JSON data from the specified URL.

        Args:
            session: Active HTTP session.
            url: URL of the JSON resource.

        Returns:
            Dictionary containing the retrieved data.

        Raises:
            HTTPError: If the server returns an HTTP error.
            JSONDecodeError: If the response contains invalid JSON.
            ValueError: If the JSON root is not a dictionary.
        """

        client = session if session is not None else requests

        response = client.get(
            url,
            timeout=20,
            headers={"Cache-Control": "no-cache"},
            allow_redirects=False,
        )

        response.raise_for_status()

        data = response.json()

        if not isinstance(data, dict):
            raise ValueError("Expected a JSON object")

        return data

    @staticmethod
    def get_response(
        url: str,
        session: Optional[Session] = None,
    ) -> Response:
        """Retrieves an HTTP response from the specified URL."""

        client = session if session is not None else requests

        return client.get(
            url,
            timeout=20,
            headers={"Cache-Control": "no-cache"},
            allow_redirects=False,
        )
