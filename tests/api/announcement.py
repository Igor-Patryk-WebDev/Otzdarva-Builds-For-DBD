import requests
from helpers import Admin, Fetch, Find, TestHelper


def check_announcements_crud(
    BASE_URL: str, ANNOUNCEMENTS_URL: str, username: str, password: str
) -> bool:
    """Tests announcement CRUD operations and verifies data integrity."""

    test = TestHelper()
    auth = Admin(BASE_URL, username, password)

    ids = []
    print("\n---> Announcements CRUD <---\n")

    announcement_title = "TEST_ANNOUNCEMENT"
    announcement_id = None

    initial_data = None
    create_attempted = False
    logged_in = False

    try:
        response = auth.login()

        logged_in = response.status_code == 200

        if not test.check("Administrator Login", logged_in, response):
            return False

        initial_data = Fetch.get_json(ANNOUNCEMENTS_URL, auth.session)

        if not test.check(
            "Initial Data Loaded",
            isinstance(initial_data, dict)
            and isinstance(initial_data.get("alerts"), list),
        ):
            return False

        ids = [announcement["id"] for announcement in initial_data["alerts"]]

        if not test.check("Unique Announcement IDs", len(ids) == len(set(ids))):
            return False

        existing_announcement = next(
            (
                announcement
                for announcement in initial_data["alerts"]
                if announcement["title"] == announcement_title
            ),
            None,
        )

        if not test.check(
            "Test Announcement Available",
            existing_announcement is None,
        ):
            return False

        createPayload = {
            "title": announcement_title,
            "desc": "Automated CRUD Test",
            "threatLevel": 0,
            "expiresAt": None,
        }

        create_attempted = True

        response = auth.session.post(
            f"{BASE_URL}/save_announcement.php",
            json=createPayload,
            timeout=20,
            allow_redirects=False,
        )

        if not test.check(
            "Create Announcement",
            response.status_code in (200, 201),
            response,
        ):
            return False

        data = Fetch.get_json(ANNOUNCEMENTS_URL, auth.session)

        matches = [
            announcement
            for announcement in data["alerts"]
            if announcement["title"] == announcement_title
        ]

        if not test.check("Find Created Announcement", len(matches) == 1):
            return False

        created_announcement = matches[0]
        announcement_id = created_announcement["id"]

        if not test.check(
            "Verify Announcement Creation",
            all(
                key in created_announcement and created_announcement[key] == value
                for key, value in createPayload.items()
            ),
        ):
            return False

        if not test.check(
            "Verify Announcement ID",
            isinstance(announcement_id, str)
            and bool(announcement_id)
            and announcement_id not in ids,
        ):
            return False

        if not test.check(
            "Verify Creation Date",
            isinstance(created_announcement.get("createdAt"), str)
            and bool(created_announcement["createdAt"]),
        ):
            return False

        deletePayload = {
            "id": announcement_id,
        }

        response = auth.session.post(
            f"{BASE_URL}/delete_announcement.php",
            json=deletePayload,
            timeout=20,
            allow_redirects=False,
        )

        test.check(
            "Delete Announcement",
            response.status_code in (200, 204),
            response,
        )

        final_data = Fetch.get_json(ANNOUNCEMENTS_URL, auth.session)

        deleted_announcement = Find.find_announcement(
            final_data,
            announcement_id,
        )

        test.check(
            "Verify Announcement Deletion",
            deleted_announcement is None,
        )

    except (
        requests.RequestException,
        ValueError,
        KeyError,
        IndexError,
        TypeError,
    ) as error:
        test.check(f"[FAIL] Announcements CRUD --> {error}", False)

    finally:
        if create_attempted:
            try:
                data = Fetch.get_json(ANNOUNCEMENTS_URL, auth.session)

                remaining_announcements = [
                    announcement
                    for announcement in data["alerts"]
                    if announcement["title"] == announcement_title
                ]

                if remaining_announcements:
                    cleanup_ids = [
                        announcement["id"] for announcement in remaining_announcements
                    ]

                    safe_cleanup = (
                        all(item not in ids for item in cleanup_ids)
                        and len(cleanup_ids) == len(set(cleanup_ids))
                        and all(
                            sum(alert["id"] == item for alert in data["alerts"]) == 1
                            for item in cleanup_ids
                        )
                    )

                    if test.check("Safe Cleanup", safe_cleanup):
                        for item in cleanup_ids:
                            deletePayload = {
                                "id": item,
                            }

                            response = auth.session.post(
                                f"{BASE_URL}/delete_announcement.php",
                                json=deletePayload,
                                timeout=20,
                                allow_redirects=False,
                            )

                            test.check(
                                "Cleanup Request",
                                response.status_code in (200, 204),
                                response,
                            )

                data = Fetch.get_json(ANNOUNCEMENTS_URL, auth.session)

                test.check(
                    "Cleanup",
                    not any(
                        announcement["title"] == announcement_title
                        for announcement in data["alerts"]
                    ),
                )

                test.check("Data Integrity", initial_data == data)

            except (
                requests.RequestException,
                ValueError,
                KeyError,
                IndexError,
                TypeError,
            ) as error:
                test.check(f"[FAIL] Cleanup --> {error}", False)

        if logged_in:
            try:
                response = auth.logout()

                test.check(
                    "Administrator Logout",
                    response.status_code in (200, 204),
                    response,
                )

            except requests.RequestException as error:
                test.check(f"[FAIL] Logout --> {error}", False)

        auth.close()
        test.summary()

    return test.result()
