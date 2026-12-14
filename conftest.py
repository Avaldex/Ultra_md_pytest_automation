
import json
from datetime import datetime
from pathlib import Path

import pytest
from playwright.sync_api import BrowserContext, Page

from components.search_component import SearchComponent
from pages.home_page import HomePage

pytest_plugins = ["allure_reporting"]


def pytest_configure(config: pytest.Config) -> None:
    # pytest-playwright clears its output directory at session start.
    if config.option.output == "test-results":
        run_id = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        config.option.output = str(config.rootpath / "test-results" / run_id)


def pytest_collection_modifyitems(items):
    for item in items:
        item.add_marker(pytest.mark.regression)


def pytest_report_header(config: pytest.Config) -> str:
    return f"Playwright artifacts: {config.option.output}"


def pytest_terminal_summary(terminalreporter, config: pytest.Config):
    report = Path(config.option.output) / "footer" / "index.html"
    if report.is_file():
        terminalreporter.write_line(f"Footer review: {report.resolve()}")


@pytest.fixture
def functional_cookies() -> bool:
    return False


@pytest.fixture
def consent_context(context: BrowserContext, functional_cookies: bool) -> BrowserContext:
    preferences = {
        "required": 1,
        "functional": int(functional_cookies),
        "analytics": 0,
        "marketing": 0,
    }
    context.add_cookies([
        {
            "name": "cookie_consent",
            "value": json.dumps(preferences, separators=(",", ":")),
            "url": "https://ultra.md/",
            "secure": True,
            "sameSite": "Lax"
        }
    ])

    return context


@pytest.fixture
def consent_page(consent_context: BrowserContext, page: Page) -> Page:
    return page


@pytest.fixture
def search(consent_page: Page) -> SearchComponent:
    home = HomePage(consent_page)
    home.open("ro", wait_until="load")
    home.search.wait_until_ready()
    return home.search
