
import json
from playwright.sync_api import Page


def test_consent_page_has_required_cookies(consent_page: Page):
    cookies = consent_page.context.cookies("https://ultra.md/")

    consent = next(
        (cookie for cookie in cookies
         if cookie["name"] == "cookie_consent"),
        None
    )

    assert consent is not None

    assert json.loads(consent["value"]) == {
        "required": 1,
        "functional": 0,
        "analytics": 0,
        "marketing": 0
    }


def test_clean_page_has_no_consent(page: Page):
    cookies = page.context.cookies("https://ultra.md/")

    assert not any(
        cookie["name"] == "cookie_consent"
        for cookie in cookies
    )
