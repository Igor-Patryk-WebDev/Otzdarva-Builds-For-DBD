import requests
from helpers import Fetch, TestHelper


def check_environment_protection(
    FRONTEND_URL: str,
    BACKEND_URL: str,
) -> bool:
    """Verifies that environment files are not publicly accessible."""

    print("\n---> Environment Protection <---\n")

    test = TestHelper()

    endpoints = {
        "Frontend": f"{FRONTEND_URL}/.env",
        "Backend": f"{BACKEND_URL}/.env",
        "Backend API": f"{BACKEND_URL}/api/.env",
    }

    for name, url in endpoints.items():
        try:
            response = Fetch.get_response(url)

            test.check(
                f"{name} ENV Protection",
                response.status_code in (403, 404),
                response,
            )

        except requests.RequestException as error:
            test.check(f"{name} --> {error}", False)

    test.summary()

    return test.result()
