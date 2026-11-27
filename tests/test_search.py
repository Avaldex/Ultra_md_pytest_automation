
from playwright.sync_api import Page, expect
from pages.home_page import HomePage


def test_search_input_can_be_cleared(consent_page: Page):
    home = HomePage(consent_page)
    home.open("ru")

    home.search.fill("iPhone")
    expect(home.search.input).to_have_value("iPhone")

    home.search.clear()
    expect(home.search.input).to_have_value("")
