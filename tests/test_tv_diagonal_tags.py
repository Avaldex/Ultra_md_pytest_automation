import re

import pytest
from playwright.sync_api import Page, expect

from components.catalog_menu import CatalogMenu
from pages.catalog_page import CatalogPage
from pages.home_page import HomePage


class DiagonalRangeMismatch(AssertionError):
    """The catalog returned a TV outside the selected diagonal range."""


@pytest.mark.xfail(
    raises=DiagonalRangeMismatch,
    reason="TV-001: TV diagonal tags show out-of-range products",
    strict=True,
)
@pytest.mark.parametrize(
    "tag, minimum, maximum",
    [
        pytest.param("24* - 27*", 24, 27, id="24-27"),
        pytest.param("28* - 38*", 28, 38, id="28-38"),
        pytest.param("49* - 54*", 49, 54, id="49-54"),
        pytest.param("55* - 64*", 55, 64, id="55-64"),
        pytest.param("64* și mai mult", 64, None, id="64-plus"),
    ],
)
def test_tv_diagonal_tag_filters_products(
    consent_page: Page, tag: str, minimum: int, maximum: int | None
):
    home = HomePage(consent_page)
    home.open("ro", wait_until="load")
    home.search.wait_until_ready()
    menu = CatalogMenu(consent_page)
    menu.open()
    expect(menu.menu).to_be_visible()
    menu.hover_category("Televizoare, Audio, Foto")
    link = menu.category_link(tag)
    expect(link).to_be_visible()
    href = link.get_attribute("href")
    with consent_page.expect_response(
        lambda r: r.request.is_navigation_request()
        and r.frame == consent_page.main_frame
        and not 300 <= r.status < 400
    ) as navigation:
        link.click()
    response = navigation.value
    assert response.ok, f"HTTP {response.status} at {response.url}"
    consent_page.wait_for_load_state("load")

    catalog = CatalogPage(consent_page)
    expect(catalog.title).to_contain_text("Televizoare")
    expect(catalog.product_titles.first).to_be_visible(timeout=20_000)
    titles = catalog.product_titles.all_inner_texts()
    assert titles, f"No products for {tag}"
    mismatches = []
    for title in titles:
        match = re.match(r'^([0-9]+(?:[.,][0-9]+)?)"\s', title.strip())
        assert match, f"Cannot read TV diagonal from {title!r}"
        size = float(match[1].replace(",", "."))
        if size < minimum or (maximum is not None and size > maximum):
            mismatches.append(title)

    if mismatches:
        raise DiagonalRangeMismatch(
            f"TV-001: {tag} returned {len(mismatches)}/{len(titles)} "
            f"out-of-range TVs. Examples: {mismatches[:3]}. "
            f"href={href}, URL={consent_page.url}, "
            f"selected diagonals={catalog.checked_diagonals.count()}"
        )
