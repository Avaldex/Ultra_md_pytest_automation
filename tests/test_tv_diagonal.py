import re

from playwright.sync_api import Page, expect


def test_tv_diagonal_from_50_to_65_inches(page: Page):
    page.goto("https://ultra.md/", wait_until="load", timeout=60_000)
    page.wait_for_function(
        "Boolean(document.querySelector('form[role=search]')?._x_dataStack)"
    )

    cookie_button = page.get_by_role(
        "button", name="Accept\u0103 doar necesare", exact=True
    )
    cookie_button.click(timeout=20_000)
    expect(cookie_button).to_be_hidden(timeout=20_000)

    page.get_by_role("button", name=re.compile(r"Deschide.*catalog")).click()
    catalog_menu = page.locator(".catalog-menu-dialog")
    expect(catalog_menu).to_be_visible()
    catalog_menu.locator(".catalog-menu__btn").filter(
        has_text="Televizoare, Audio, Foto"
    ).hover()
    catalog_menu.locator("a").filter(
        has_text=re.compile(r"^\s*Televizoare\s*$")
    ).click()

    category_url = "https://ultra.md/televizoare-si-accesorii/televizoare"
    expect(page).to_have_url(category_url)
    expect(page.get_by_role("heading", level=1)).to_have_text("Televizoare")

    diagonal_title = page.get_by_text("Diagonala ecranului (inch)", exact=True)
    diagonal_filter = page.locator(".filter").filter(has=diagonal_title)
    diagonal_filter.scroll_into_view_if_needed()
    expect(diagonal_title).to_be_in_viewport()
    diagonal_filter.locator(".filter-checkbox__show-more").click()

    # These are all available sizes within the inclusive 50-65 inch range.
    sizes = (50, 55, 58, 60, 65)
    for size in sizes:
        checkbox = diagonal_filter.locator(f'input[type="checkbox"][title="{size} "]')
        label = diagonal_filter.locator("label").filter(
            has=page.locator(f'input[type="checkbox"][title="{size} "]')
        )
        with page.expect_response(
            lambda response: "/category/134/counters?" in response.url
        ) as counter_response:
            label.click()
        response = counter_response.value
        response.finished()
        assert response.ok, f"Filter counters returned HTTP {response.status}"
        expect(checkbox).to_be_checked()

    expect(diagonal_filter.locator('input[type="checkbox"]:checked')).to_have_count(5)
    page.locator("form.filters").get_by_role(
        "button", name="Aplic\u0103", exact=True
    ).click()
    expect(page).not_to_have_url(category_url, timeout=30_000)

    # Validate every product displayed on the first results page.
    product_titles = page.locator(".product-cards .product-card__title")
    expect(product_titles).not_to_have_count(0, timeout=20_000)
    allowed_diagonal = re.compile(r'^(?:50|55|58|60|65)"\s')
    expect(product_titles).to_have_text(
        [allowed_diagonal] * product_titles.count(), timeout=20_000
    )
    for size in sizes:
        expect(
            diagonal_filter.locator(f'input[type="checkbox"][title="{size} "]')
        ).to_be_checked()

