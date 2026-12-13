
import logging
import re

from playwright.sync_api import Page, expect
from pages.home_page import HomePage
from pages.catalog_page import CatalogPage
from components.catalog_menu import CatalogMenu


logger = logging.getLogger(__name__)


def test_tv_diagonal_from_50_to_65_inches(consent_page: Page):
    page = consent_page

    def log_response(response):
        if response.request.is_navigation_request() or "/counters?" in response.url:
            logger.info("HTTP %s %s", response.status, response.url)

    page.on("response", log_response)

    home = HomePage(page)
    home.open("ro", wait_until="load")

    page.wait_for_function(
        "Boolean(document.querySelector('form[role=search]')?._x_dataStack)"
    )

    catalog_menu = CatalogMenu(page)

    logger.info("Open catalog menu")
    catalog_menu.open()
    expect(catalog_menu.menu).to_be_visible()

    catalog_menu.hover_category("Televizoare, Audio, Foto")
    logger.info("Open TV category")
    catalog_menu.open_category("Televizoare")

    catalog = CatalogPage(page)

    category_url = "https://ultra.md/televizoare-si-accesorii/televizoare"

    expect(page).to_have_url(category_url)
    expect(catalog.title).to_have_text("Televizoare")

    catalog.diagonal_filter.scroll_into_view_if_needed()
    expect(catalog.diagonal_title).to_be_in_viewport()

    logger.info("Expand diagonal options")
    catalog.show_all_diagonals()

    sizes = (50, 55, 58, 60, 65)

    for size in sizes:
        checkbox = catalog.diagonal_checkbox(size)
        label = catalog.diagonal_label(size)

        logger.info("Select %s-inch diagonal", size)
        with page.expect_response(
            lambda response: "/category/134/counters?" in response.url
        ) as counter_response:
            label.click()

        response = counter_response.value
        response.finished()

        assert response.ok, (
            f"Filter counters returned HTTP {response.status}"
        )

        expect(checkbox).to_be_checked()

    expect(catalog.checked_diagonals).to_have_count(5)

    logger.info("Apply diagonal filters %s", sizes)
    catalog.apply_filters()

    expect(page).not_to_have_url(category_url, timeout=30_000)

    expect(catalog.product_titles).not_to_have_count(
        0, timeout=20_000
    )

    allowed_diagonal = re.compile(r'^(?:50|55|58|60|65)"\s')

    expect(catalog.product_titles).to_have_text(
        [allowed_diagonal] * catalog.product_titles.count(),
        timeout=20_000
    )

    for size in sizes:
        expect(catalog.diagonal_checkbox(size)).to_be_checked()
