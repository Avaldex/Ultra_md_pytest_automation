
import pytest
from playwright.sync_api import Page


@pytest.fixture
def consent_page(page: Page) -> Page:
    page.context.add_cookies([
        {
            "name": "cookie_consent",
            "value": '{"required":1,"functional":0,"analytics":0,"marketing":0}',
            "url": "https://ultra.md/",
            "secure": True,
            "sameSite": "Lax"
        }
    ])

    return page
