from urllib.parse import urljoin

import pytest
from playwright.sync_api import Page, expect

from components.catalog_menu import CatalogMenu
from pages.catalog_page import CatalogPage
from pages.home_page import HomePage


class SwappedWifiShortcut(AssertionError):
    """NET-001: the shortcut opens the opposite Wi-Fi category."""


AMPLIFIERS = ("Amplificatoare Wi-Fi", "/internet-si-retea/amplificatoare-wi-fi")
ADAPTERS = ("Adaptoare Wi-Fi", "/internet-si-retea/adaptoare-wi-fi")


@pytest.mark.xfail(
    raises=SwappedWifiShortcut,
    reason="NET-001: swapped Wi-Fi shortcuts under Computere și Laptopuri",
    strict=True,
)
@pytest.mark.parametrize(
    "expected, opposite",
    [
        pytest.param(AMPLIFIERS, ADAPTERS, id="amplifiers"),
        pytest.param(ADAPTERS, AMPLIFIERS, id="adapters"),
    ],
)
def test_wifi_shortcut_opens_matching_category(
    consent_page: Page, expected: tuple[str, str], opposite: tuple[str, str]
):
    page = consent_page
    home = HomePage(page)
    home.open("ro", wait_until="load")
    home.search.wait_until_ready()
    menu = CatalogMenu(page)
    menu.open()
    expect(menu.menu).to_be_visible()
    menu.hover_category("Computere și Laptopuri")
    expect(menu.active_tab).to_contain_text("Internet și rețea")

    label, path = expected
    other_label, other_path = opposite
    expected_url = urljoin(page.url, path)
    swapped_url = urljoin(page.url, other_path)
    link = menu.active_shortcut(label)
    expect(link).to_be_visible()
    href = link.get_attribute("href")
    assert href, f"Missing href for {label}"
    target = urljoin(page.url, href)

    with page.expect_response(
        lambda r: r.request.is_navigation_request()
        and r.frame == page.main_frame
        and not 300 <= r.status < 400
    ) as navigation:
        link.click()
    response = navigation.value
    assert response.ok, f"HTTP {response.status} at {response.url}"
    catalog = CatalogPage(page)
    expect(catalog.title).to_be_visible()
    if target == swapped_url and page.url == swapped_url:
        expect(catalog.title).to_have_text(other_label)
        raise SwappedWifiShortcut(
            f"NET-001: {label} expected {expected_url}, "
            f"but href={href} opened {page.url} with heading {other_label!r}"
        )

    expect(page).to_have_url(expected_url)
    expect(catalog.title).to_have_text(label)
    assert target == expected_url, f"{label}: unexpected href={href}"
