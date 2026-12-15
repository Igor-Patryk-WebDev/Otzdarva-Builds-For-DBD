import requests
from helpers import Fetch, TestHelper

links = {
    "killers": {
        "characters": "https://deadbydaylight.wiki.gg/wiki/Killers",
        "perks": "https://deadbydaylight.wiki.gg/wiki/Killer_Perks",
    },
    "survivors": {
        "characters": "https://deadbydaylight.wiki.gg/wiki/Survivors",
        "perks": "https://deadbydaylight.wiki.gg/wiki/Survivor_Perks",
    },
    "other": {
        "baseLink": "https://deadbydaylight.wiki.gg",
        "patchNotes": "https://deadbydaylight.wiki.gg/wiki/Patches",
    },
}


def check_wiki() -> bool:
    """Checks connection to WIKI"""
    print("\n==> Connection <==")

    test = TestHelper()

    for category, page in links.items():
        for key, url in page.items():
            try:
                response = Fetch.get_response(url)

                test.check(
                    "Wiki connection",
                    response.status_code == 200,
                    response,
                )

            except requests.RequestException as error:
                test.check(f"[FAIL] {category}: {key} --> {error}", False)

    test.summary()
    return test.result()
