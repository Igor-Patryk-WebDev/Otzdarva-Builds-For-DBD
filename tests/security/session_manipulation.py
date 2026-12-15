import secrets

import requests
from config import *
from helpers import Admin, TestHelper


def check_session_manipulation(BASE_URL: str, username: str, password: str):
    """Verifies resistance to session manipulation and invalid session reuse."""
    print("\n---> Session Manipulation <---\n")

    test = TestHelper()
    auth = Admin(BASE_URL, username, password)
    manipulated_session = requests.Session()

    logged_in = False

    try:
        response = auth.login()
        logged_in = response.status_code == 200
        if not test.check("Administrator Login", logged_in, response):
            return False

        session_id = auth.session.cookies.get("PHPSESSID")

        if not session_id:
            test.check("Session Cookie Exists", False)
            return False

        test.check("Session Cookie Exists", True)

        modified_id = session_id[:-1] + ("a" if session_id[:-1] != "a" else "b")

        test.check(
            "Original session validation",
            response.status_code == 200,
            response,
        )

        manipulated_session.cookies.set("PHPSESSID", modified_id)

        response = manipulated_session.get(
            f"{BASE_URL}/session.php", timeout=20, allow_redirects=False
        )

        test.check(
            "Modified session rejected",
            response.status_code == 401
            and response.json().get("authenticated") is False,
            response,
        )

        manipulated_session.cookies.clear()
        manipulated_session.cookies.set("PHPSESSID", secrets.token_hex(16))

        response = manipulated_session.get(
            f"{BASE_URL}/session.php", timeout=20, allow_redirects=False
        )

        test.check(
            "Fake session rejected",
            response.status_code == 401
            and response.json().get("authenticated") is False,
            response,
        )

        manipulated_session.cookies.clear()

        response = manipulated_session.get(
            f"{BASE_URL}/session.php", timeout=20, allow_redirects=False
        )

        test.check(
            "Missing session rejected",
            response.status_code == 401
            and response.json().get("authenticated") is False,
            response,
        )

        response = auth.check_session()

        test.check(
            "Original session still valid",
            response.status_code == 200
            and response.json().get("authenticated") is True,
            response,
        )

        response = auth.logout()

        logout_success = response.status_code in (200, 204)

        if not test.check(
            "Administrator Logout",
            logout_success,
            response,
        ):
            return False

        logged_in = False

        manipulated_session.cookies.clear()

        manipulated_session.cookies.set(
            "PHPSESSID",
            session_id,
        )

        response = manipulated_session.get(
            f"{BASE_URL}/session.php",
            timeout=20,
            allow_redirects=False,
        )

        test.check(
            "Expired Session Rejected",
            response.status_code == 401
            and response.json().get("authenticated") is False,
            response,
        )

    except (requests.RequestException, ValueError) as error:
        test.check(f"Couldn't login --> {error}", False)

    finally:
        auth.close()
        manipulated_session.close()

        test.summary()

    return test.result()
