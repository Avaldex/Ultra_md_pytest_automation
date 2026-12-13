
import pytest
from playwright.sync_api import Page, expect

from components.search_component import SearchComponent
from pages.home_page import HomePage


def test_search_input_can_be_cleared(consent_page: Page):
    home = HomePage(consent_page)
    home.open("ru")

    home.search.fill("iPhone")
    expect(home.search.input).to_have_value("iPhone")

    home.search.clear()
    expect(home.search.input).to_have_value("")


@pytest.mark.parametrize(
    "query",
    ["iphone 18 pro", "IPHONE 18 PRO", "iPhOnE 18 Pro"],
    ids=["lowercase", "uppercase", "mixed-case"],
)
def test_search_is_case_insensitive(search: SearchComponent, query: str):
    search.type_text(query)
    expect(search.input).to_have_value(query)
    product = search.find_product("Smartphone Apple iPhone 18 Pro Bordo")
    expect(product).to_be_visible(timeout=20_000)


@pytest.mark.smoke
def test_search_results_update_after_query_change(search: SearchComponent):
    search.type_text("iphone 18 pro")
    previous_product = search.find_product("iPhone")
    expect(previous_product).to_be_visible(timeout=20_000)

    search.fill("samsung galaxy")
    expect(search.input).to_have_value("samsung galaxy")
    expect(search.find_product("Samsung Galaxy")).to_be_visible(timeout=20_000)
    expect(previous_product).to_have_count(0)


def test_search_results_close_on_escape(search: SearchComponent):
    query = "iphone"
    initial_url = search.page.url
    search.type_text(query)
    expect(search.find_product("iPhone")).to_be_visible(timeout=20_000)
    expect(search.modal).to_be_visible()

    search.press_escape()

    expect(search.modal).to_be_hidden()
    expect(search.results).to_be_hidden()
    expect(search.input).to_have_value(query)
    expect(search.page).to_have_url(initial_url)
