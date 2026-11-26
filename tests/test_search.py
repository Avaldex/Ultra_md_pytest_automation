
from playwright.sync_api import Page, expect


def test_search_input_can_be_cleared(consent_page: Page):
    page = consent_page

    page.goto(
        "https://ultra.md/ru",
        wait_until="domcontentloaded"
    )

    search_form = page.get_by_role("search")

    search_input = search_form.get_by_placeholder(
        "Искать товары...",
        exact=True
    )

    search_input.fill("iPhone")
    expect(search_input).to_have_value("iPhone")

    search_form.locator("button.js-clear").click()
    expect(search_input).to_have_value("")
