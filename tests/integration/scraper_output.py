import requests
from helpers import Fetch, TestHelper

REQUIRED_FIELDS = {
    "perks": ["name", "iconUrl", "description", "obtainment"],
    "characters": ["name", "portraitUrl"],
    "profiles": ["name", "portraitUrl"],
}


def check_scraper_output(SCRAPE_URL: str) -> bool:
    """Validates scraper output structure and required data fields."""

    print("\n==> Scraper Output <==")

    test = TestHelper()

    try:
        data = Fetch.get_json(SCRAPE_URL)

        test.check("JSON structure", True)

        for category in ["killers", "survivors"]:
            for key, fields in REQUIRED_FIELDS.items():
                items = data.get(category, {})

                if isinstance(items, dict):
                    items = items.get(key)

                if not isinstance(items, list) or not items:
                    test.check(
                        f"{category}: {key} -> Empty or invalid",
                        False,
                    )
                    continue

                valid = all(
                    isinstance(item, dict)
                    and all(
                        isinstance(item.get(field), str) and item[field].strip()
                        for field in fields
                    )
                    for item in items
                )

                test.check(f"{category}: {key}", valid)

    except (requests.RequestException, ValueError) as error:
        test.check(f"Scraper Output --> {error}", False)

    finally:
        test.summary()

    return test.result()
