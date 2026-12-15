import requests
from helpers import Admin, TestHelper


def check_authentication(BASE_URL: str, username: str, password: str) -> bool:
    """Checks if session is created properly"""
    print("\n---> Authentication <---\n")

    test = TestHelper()
    auth = Admin(BASE_URL, username, password)
    fail = Admin(BASE_URL, "invalid_user", "invalid_password")

    try:
        response = auth.check_session()

        test.check(
            "Initial session",
            response.status_code == 401
            and response.json().get("authenticated") is False,
            response,
        )

        # FAIL
        response = fail.login()

        test.check(
            "Invalid credentials rejected", response.status_code == 401, response
        )

        response = fail.check_session()

        test.check(
            "Invalid session rejected",
            response.status_code == 401
            and response.json().get("authenticated") is False,
            response,
        )

        # SUCCESS
        response = auth.login()

        test.check("Administrator Login", response.status_code == 200, response)

        response = auth.check_session()

        test.check(
            "Administrator Session",
            response.status_code == 200
            and response.json().get("authenticated") is True,
            response,
        )

        response = auth.logout()

        test.check("Administrator Logout", response.status_code in (200, 204), response)

        response = auth.check_session()

        test.check("Session terminated", response.status_code == 401, response)

    except (requests.RequestException, ValueError) as error:
        test.check(f"[FAIL] Authentication -> {error}", False)

    finally:
        auth.close()
        fail.close()

        test.summary()

    return test.result()
