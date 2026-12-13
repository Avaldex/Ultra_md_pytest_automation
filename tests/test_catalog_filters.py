import re

import pytest
from playwright.sync_api import Page, expect

from pages.catalog_page import CatalogPage


@pytest.fixture
def tv_catalog(consent_page: Page) -> CatalogPage:
    catalog = CatalogPage(consent_page)
    catalog.open_televisions()
    expect(catalog.title).to_have_text("Televizoare")
    catalog.show_all_diagonals()
    return catalog


def apply_diagonals(catalog: CatalogPage, *sizes: int) -> None:
    for size in sizes:
        catalog.select_diagonal(size)
        expect(catalog.diagonal_checkbox(size)).to_be_checked()

    catalog.apply_filters()
    expect(catalog.page).not_to_have_url(catalog.TV_URL, timeout=30_000)
    expect(catalog.checked_diagonals).to_have_count(len(sizes))
    for size in sizes:
        expect(catalog.diagonal_checkbox(size)).to_be_checked()

    titles = catalog.product_titles
    expect(titles.first).to_be_visible(timeout=20_000)
    allowed = "|".join(map(str, sizes))
    pattern = re.compile(rf'^(?:{allowed})"\s')
    expect(titles).to_have_text([pattern] * titles.count())


@pytest.mark.smoke
def test_catalog_single_diagonal_filter(tv_catalog: CatalogPage):
    apply_diagonals(tv_catalog, 55)


def test_catalog_reset_all_filters(tv_catalog: CatalogPage):
    apply_diagonals(tv_catalog, 55, 65)
    tv_catalog.reset_filters()

    expect(tv_catalog.page).to_have_url(tv_catalog.TV_URL, timeout=30_000)
    expect(tv_catalog.diagonal_title).to_be_visible()
    expect(tv_catalog.checked_diagonals).to_have_count(0)
    other_sizes = tv_catalog.product_titles.filter(
        has_text=re.compile(r'^(?!(?:55|65)")\d+"\s')
    )
    expect(other_sizes.first).to_be_visible(timeout=20_000)
