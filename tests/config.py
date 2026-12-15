import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

BASE_URL = os.environ["BASE_URL"]
SITE_URL = os.environ["SITE_URL"]
SCRAPE_URL = os.environ["SCRAPE_URL"]
BUILDS_URL = os.environ["BUILDS_URL"]
ANNOUNCEMENTS_URL = os.environ["ANNOUNCEMENTS_URL"]

HOST = os.environ["WEB_HOST"]
PASS = os.environ["PASS"]
