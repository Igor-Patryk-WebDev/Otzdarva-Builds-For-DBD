import sys

from api.announcement import check_announcements_crud
from api.api_connection import check_api_connection
from api.crud import check_crud
from config import (
    ANNOUNCEMENTS_URL,
    BASE_URL,
    BUILDS_URL,
    HOST,
    PASS,
    SITE_URL,
)
from security.authentication import check_authentication
from security.authorization import check_authorization
from security.environment_protection import check_environment_protection
from security.session_manipulation import check_session_manipulation

BACKEND_URL = BASE_URL.removesuffix("/api")


def run_tests(username: str, password: str) -> bool:
    """Executes critical application and security tests."""

    passed = 0
    failed = 0

    tests = [
        (
            "API Connection",
            check_api_connection,
            (BASE_URL,),
        ),
        (
            "Builds CRUD",
            check_crud,
            (BASE_URL, BUILDS_URL, username, password),
        ),
        (
            "Announcements CRUD",
            check_announcements_crud,
            (BASE_URL, ANNOUNCEMENTS_URL, username, password),
        ),
        (
            "Authentication",
            check_authentication,
            (BASE_URL, username, password),
        ),
        (
            "Authorization",
            check_authorization,
            (BASE_URL,),
        ),
        (
            "Environment Protection",
            check_environment_protection,
            (SITE_URL, BACKEND_URL),
        ),
        (
            "Session Manipulation",
            check_session_manipulation,
            (BASE_URL, username, password),
        ),
    ]

    results = []

    for name, function, args in tests:
        try:
            result = function(*args)

            if result is True:
                passed += 1
            else:
                failed += 1

            results.append((name, result is True))

        except Exception as error:
            print(f"[FAIL] {name} --> {error}")
            failed += 1

            results.append((name, False))

    print("\n---> CRITICAL TEST REPORT <---\n")

    for name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"[{status}] {name}")

    print(f"\nTotal Modules: {passed + failed}")
    print(f"Passed Modules: {passed}")
    print(f"Failed Modules: {failed}")

    return failed == 0


if __name__ == "__main__":
    sys.exit(0 if run_tests(HOST, PASS) else 1)
