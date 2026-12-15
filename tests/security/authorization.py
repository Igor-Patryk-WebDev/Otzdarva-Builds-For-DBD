import requests
from helpers import TestHelper

endpoints = [
    "/save_build.php",
    "/update_build.php",
    "/delete_build.php",
    "/reorder_builds.php",
    "/save_announcement.php",
    "/delete_announcement.php",
    "/request_scrape.php",
]


def check_authorization(BASE_URL: str) -> bool:
    """Checks if user without administrator permission can access secured endpoints"""
    print("---> Authorization <---")

    test = TestHelper()
    session = requests.Session()

    try:
        for link in endpoints:
            response = session.post(f"{BASE_URL}{link}", timeout=20)

            test.check(
                f"Not Authorized: {link}", response.status_code in (401, 403), response
            )

    except (requests.RequestException, ValueError) as error:
        test.check(f"Authorization --> {error}", False)

    finally:
        session.close()
        test.summary()

    return test.result()
