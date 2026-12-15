from copy import deepcopy

from helpers import Admin, Fetch, Find, TestHelper
from requests.exceptions import RequestException


def check_crud(
    BASE_URL: str,
    BUILDS_URL: str,
    username: str,
    password: str,
) -> bool:
    """Tests build CRUD operations and verifies data integrity."""

    print("\n---> Builds CRUD <---\n")

    test = TestHelper()
    auth = Admin(BASE_URL, username, password)

    category = "killers"
    group_name = "Universal Builds"
    build_name = "TEST_BUILD"

    initial_data = None
    create_attempted = False
    logged_in = False

    delete_payload = {
        "characterName": group_name,
        "buildName": build_name,
    }

    try:
        response = auth.login()

        logged_in = response.status_code == 200

        if not test.check(
            "Administrator Login",
            logged_in,
            response,
        ):
            return False

        initial_data = Fetch.get_json(BUILDS_URL, auth.session)

        test.check("Initial Data Loaded", True)

        existing_build = Find.find_build(
            initial_data,
            category,
            group_name,
            build_name,
        )

        if not test.check(
            "Test Build Available",
            existing_build is None,
        ):
            return False

        group = Find.find_group(
            initial_data,
            category,
            group_name,
        )

        if group is None:
            test.check("Build Group Available", False)
            return False

        test.check("Build Group Available", True)

        if not test.check(
            "Template Build Available",
            isinstance(group.get("builds"), list) and bool(group["builds"]),
        ):
            return False

        test_build = deepcopy(group["builds"][0])

        test_build["name"] = build_name
        test_build["notes"] = ["Automated CRUD Test"]

        expected_build = {
            "name": build_name,
            "perks": [
                {
                    "name": perk["name"],
                    "alts": [{"name": alt["name"]} for alt in perk.get("alts", [])],
                }
                for perk in test_build["perks"]
            ],
            "notes": test_build["notes"],
        }

        create_payload = {
            "characterName": group_name,
            "buildName": build_name,
            "perks": test_build["perks"],
            "notes": test_build["notes"],
        }

        create_attempted = True

        response = auth.session.post(
            f"{BASE_URL}/save_build.php",
            json=create_payload,
            timeout=20,
            allow_redirects=False,
        )

        if not test.check(
            "Create Build",
            response.status_code == 200,
            response,
        ):
            return False

        data = Fetch.get_json(BUILDS_URL, auth.session)

        created_build = Find.find_build(
            data,
            category,
            group_name,
            build_name,
        )

        if not test.check(
            "Verify Build Creation",
            created_build == expected_build,
        ):
            return False

        updated_build = deepcopy(expected_build)

        updated_build["notes"] = ["Updated by CRUD Test"]

        update_payload = {
            "characterName": group_name,
            "oldBuildName": build_name,
            "buildName": build_name,
            "perks": updated_build["perks"],
            "notes": updated_build["notes"],
        }

        response = auth.session.post(
            f"{BASE_URL}/update_build.php",
            json=update_payload,
            timeout=20,
            allow_redirects=False,
        )

        if not test.check(
            "Update Build",
            response.status_code == 200,
            response,
        ):
            return False

        data = Fetch.get_json(BUILDS_URL, auth.session)

        build = Find.find_build(
            data,
            category,
            group_name,
            build_name,
        )

        if not test.check(
            "Verify Build Update",
            build == updated_build,
        ):
            return False

        group = Find.find_group(
            data,
            category,
            group_name,
        )

        if group is None:
            test.check("Find Group Before Reorder", False)
            return False

        reordered_builds = deepcopy(group["builds"])

        test_index = next(
            index
            for index, build in enumerate(reordered_builds)
            if build["name"] == build_name
        )

        target_index = 0 if test_index != 0 else len(reordered_builds) - 1

        reordered_builds.insert(
            target_index,
            reordered_builds.pop(test_index),
        )

        reorder_payload = {
            "characterName": group_name,
            "builds": reordered_builds,
        }

        response = auth.session.post(
            f"{BASE_URL}/reorder_builds.php",
            json=reorder_payload,
            timeout=20,
            allow_redirects=False,
        )

        if not test.check(
            "Reorder Builds",
            response.status_code == 200,
            response,
        ):
            return False

        data = Fetch.get_json(BUILDS_URL, auth.session)

        group = Find.find_group(
            data,
            category,
            group_name,
        )

        if not test.check(
            "Verify Reorder",
            group is not None and group["builds"] == reordered_builds,
        ):
            return False

        response = auth.session.post(
            f"{BASE_URL}/delete_build.php",
            json=delete_payload,
            timeout=20,
            allow_redirects=False,
        )

        test.check(
            "Delete Build",
            response.status_code == 200,
            response,
        )

        final_data = Fetch.get_json(
            BUILDS_URL,
            auth.session,
        )

        build = Find.find_build(
            final_data,
            category,
            group_name,
            build_name,
        )

        test.check(
            "Verify Build Deletion",
            build is None,
        )

    except (
        RequestException,
        ValueError,
        KeyError,
        IndexError,
        StopIteration,
        TypeError,
    ) as error:
        test.check(f"CRUD --> {error}", False)

    finally:
        if create_attempted:
            try:
                data = Fetch.get_json(
                    BUILDS_URL,
                    auth.session,
                )

                remaining_build = Find.find_build(
                    data,
                    category,
                    group_name,
                    build_name,
                )

                if remaining_build is not None:
                    response = auth.session.post(
                        f"{BASE_URL}/delete_build.php",
                        json=delete_payload,
                        timeout=20,
                        allow_redirects=False,
                    )

                    test.check(
                        "Cleanup Request",
                        response.status_code == 200,
                        response,
                    )

                    data = Fetch.get_json(
                        BUILDS_URL,
                        auth.session,
                    )

                    test.check(
                        "Cleanup",
                        Find.find_build(
                            data,
                            category,
                            group_name,
                            build_name,
                        )
                        is None,
                    )

                test.check(
                    "Data Integrity",
                    initial_data == data,
                )

            except (
                RequestException,
                ValueError,
                KeyError,
                IndexError,
                TypeError,
            ) as error:
                test.check(f"Cleanup --> {error}", False)

        if logged_in:
            try:
                response = auth.logout()

                test.check(
                    "Administrator Logout",
                    response.status_code in (200, 204),
                    response,
                )

            except RequestException as error:
                test.check(f"Logout --> {error}", False)

        auth.close()
        test.summary()

    return test.result()
