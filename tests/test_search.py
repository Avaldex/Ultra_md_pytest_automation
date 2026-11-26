from playwright.sync_api import Page, expect


def test_search_input_can_be_cleared(page: Page):
    page.goto("https://ultra.md/ru", wait_until="domcontentloaded")

    cookie_button = page.get_by_role(
        "button", name="Принять только необходимые", exact=True
    )
    page.add_locator_handler(cookie_button, cookie_button.click)

    search_form = page.get_by_role("search")
    search_input = search_form.get_by_placeholder("Искать товары...", exact=True)

    search_input.fill("iPhone")
    expect(search_input).to_have_value("iPhone")

    search_form.locator("button.js-clear").click()
    expect(search_input).to_have_value("")
