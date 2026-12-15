import requests
from helpers import Fetch, TestHelper


def check_api_connection(BASE_URL: str) -> bool:
    """Verifies API connecion"""
    print("\n==> API Connection <==")

    test = TestHelper()

    try:
        response = Fetch.get_response(f"{BASE_URL}/session.php")
        test.check("API Connection", response.status_code in (200, 401), response)

    except (requests.RequestException, ValueError) as error:
        print(f"[FAIL] API Connection -> {error}")
        return False
    finally:
        test.summary()

    return test.result()
