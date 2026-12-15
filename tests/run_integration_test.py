import sys

from config import SCRAPE_URL
from integration.scraper_output import check_scraper_output
from integration.wiki import check_wiki


def run_integration_tests() -> bool:
    """Executes non-critical integration tests."""

    passed = 0
    failed = 0

    tests = [
        ("Wiki Connection", check_wiki, ()),
        ("Scraper Output", check_scraper_output, (SCRAPE_URL,)),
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

    print("\n---> INTEGRATION TEST REPORT <---\n")

    for name, result in results:
        if result:
            print(f"[PASS] {name}")
        else:
            print(f"[FAIL] {name}")

    print(f"\nTotal Modules: {passed + failed}")
    print(f"Passed Modules: {passed}")
    print(f"Failed Modules: {failed}")

    return failed == 0


if __name__ == "__main__":
    sys.exit(0 if run_integration_tests() else 1)
