
from playwright.sync_api import Page, expect
from pages.home_page import HomePage
from pages.product_page import ProductPage


def test_search_iphone_18_pro_and_select_bordo(consent_page: Page):
    page = consent_page
    home = HomePage(page)

    home.open("ro", wait_until="load")

    # Wait for Alpine search initialization.
    page.wait_for_function(
        "Boolean(document.querySelector('form[role=search]')?._x_dataStack)",
        timeout=20_000,
    )

    home.search.type_text("iphone 18 pro")
    expect(home.search.input).to_have_value("iphone 18 pro")

    expect(home.search.results).to_be_visible(timeout=20_000)

    bordo_product = home.search.find_product(
        "Smartphone Apple iPhone 18 Pro Bordo"
    )

    expect(bordo_product).to_be_visible(timeout=20_000)

    product_url = bordo_product.get_attribute("href")
    assert product_url, "The Bordo search result must have a product URL"

    bordo_product.click()

    product = ProductPage(page)

    expect(page).to_have_url(product_url, timeout=30_000)

    expect(product.title).to_contain_text(
        "Smartphone Apple iPhone 18 Pro Bordo",
        timeout=20_000
    )

    page.screenshot(
        path="screenshots/iphone_bordo_product.png",
        full_page=True
    )
