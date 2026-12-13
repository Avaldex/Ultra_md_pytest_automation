import unicodedata

import pytest
from playwright.sync_api import Page, expect

from components.catalog_menu import CatalogMenu
from pages.home_page import HomePage


KNOWN_LABEL = "Wi-Fi адаптеры"
EXPECTED_LABEL = "Adaptoare Wi-Fi"


class KnownAdapterTranslationError(AssertionError):
    """LOC-001 is present in the Romanian office equipment menu."""


pytestmark = pytest.mark.xfail(
    raises=KnownAdapterTranslationError,
    reason="LOC-001: Russian Wi-Fi adapter label in the Romanian menu",
    strict=True,
)


@pytest.fixture
def romanian_menu(consent_page: Page) -> CatalogMenu:
    home = HomePage(consent_page)
    home.open("ro", wait_until="load")
    expect(consent_page.locator("html")).to_have_attribute("lang", "ro")
    home.search.wait_until_ready()
    menu = CatalogMenu(consent_page)
    menu.open()
    expect(menu.menu).to_be_visible()
    menu.hover_category("Echipamente pentru birou")
    expect(menu.active_tab).to_contain_text("Internet și rețea")
    expect(menu.wifi_adapter_link).to_be_visible()
    return menu


def test_wifi_adapter_label_is_localized_in_romanian(romanian_menu: CatalogMenu):
    link = romanian_menu.wifi_adapter_link
    if link.inner_text().strip() == KNOWN_LABEL:
        raise KnownAdapterTranslationError(
            f"LOC-001: expected {EXPECTED_LABEL!r}, found {KNOWN_LABEL!r}"
        )
    expect(link).to_have_text(EXPECTED_LABEL)


def test_romanian_catalog_menu_has_no_cyrillic_characters(romanian_menu: CatalogMenu):
    # textContent includes the inactive catalog tabs as well.
    text = romanian_menu.menu.text_content()
    assert text and text.strip(), "Catalog menu has no text"
    known = romanian_menu.wifi_adapter_link.inner_text().strip() == KNOWN_LABEL
    if known:
        text = text.replace(KNOWN_LABEL, "", 1)

    unexpected = [
        line.strip() for line in text.splitlines()
        if any("CYRILLIC" in unicodedata.name(char, "") for char in line)
    ]
    assert not unexpected, f"Unexpected Cyrillic in Romanian menu: {unexpected}"
    if known:
        raise KnownAdapterTranslationError(f"LOC-001: {KNOWN_LABEL!r}")
