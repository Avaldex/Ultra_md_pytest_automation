
import json
from playwright.sync_api import BrowserContext


def test_consent_context_has_required_cookies(consent_context: BrowserContext):
    cookies = consent_context.cookies("https://ultra.md/")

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


def test_clean_context_has_no_consent(context: BrowserContext):
    cookies = context.cookies("https://ultra.md/")

    assert not any(
        cookie["name"] == "cookie_consent"
        for cookie in cookies
    )
