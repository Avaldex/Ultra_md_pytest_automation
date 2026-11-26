from playwright.sync_api import Page, expect


def test_search_iphone_18_pro_and_select_bordo(page: Page):
    page.goto("https://ultra.md/", wait_until="load", timeout=60_000)

    # Wait until Alpine has initialized the search form's event handlers.
    page.wait_for_function(
        "Boolean(document.querySelector('form[role=search]')?._x_dataStack)",
        timeout=20_000,
    )

    cookie_button = page.get_by_role("button", name="Accept\u0103 doar necesare", exact=True)
    cookie_button.click(timeout=20_000)
    expect(cookie_button).to_be_hidden(timeout=20_000)

    search_input = page.get_by_role("search").get_by_role("textbox")
    search_input.press_sequentially("iphone 18 pro", delay=100)
    expect(search_input).to_have_value("iphone 18 pro")

    # Scope selection to search suggestions and choose the first Bordo model.
    search_results = page.locator(".search-modal__items")
    expect(search_results).to_be_visible(timeout=20_000)

    bordo_product = search_results.get_by_role("link").filter(
        has_text="Smartphone Apple iPhone 18 Pro Bordo"
    ).first
    expect(bordo_product).to_be_visible(timeout=20_000)

    product_url = bordo_product.get_attribute("href")
    assert product_url, "The Bordo search result must have a product URL"
    bordo_product.click()

    expect(page).to_have_url(product_url, timeout=30_000)
    expect(page.get_by_role("heading", level=1)).to_contain_text(
        "Smartphone Apple iPhone 18 Pro Bordo", timeout=20_000
    )




