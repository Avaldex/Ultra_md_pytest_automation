import re

import pytest
from playwright.sync_api import Page, expect

from components.header import Header
from pages.navigation import open_page


@pytest.fixture
def header(consent_page: Page) -> Header:
    open_page(consent_page, "https://ultra.md/", wait_until="load")
    return Header(consent_page)


@pytest.mark.parametrize(
    "label, path, content",
    [
        ("Promoții", "promo", "Promoții"),
        ("Livrare", "delivery", "Livrare"),
        ("Contacte", "contacts", "Contactele noastre"),
        ("Coș", "cart", "Coșul dvs este gol"),
        ("Favorite", "favorites", "Nu există produse în favorite"),
        ("Comparare", "compare", "Lista de comparație este goală"),
    ],
    ids=["promotions", "delivery", "contacts", "cart", "favorites", "compare"],
)
def test_header_navigation(header: Header, label: str, path: str, content: str):
    header.open_link(label)
    expect(header.page).to_have_url(f"https://ultra.md/{path}", timeout=20_000)
    expect(header.page.get_by_role("main")).to_contain_text(content)


@pytest.mark.smoke
def test_header_login_opens_sign_in_form(header: Header):
    header.login.click()
    for field in ("Email", "Parolă"):
        expect(header.page.get_by_role("textbox", name=field, exact=True)).to_be_visible()


def test_header_address_opens_ultra_in_google_maps(header: Header):
    expect(header.address).to_contain_text("str. Columna 170")
    maps = header.open_map()
    expect(maps).to_have_url(
        re.compile(r"^https://www\.google\.com/maps/place/Ultra/"), timeout=20_000
    )
    # Google localizes the Maps title independently of the storefront.
    expect(maps).to_have_title(re.compile(r"\bUltra\b"), timeout=20_000)


def test_header_contact_and_schedule_dropdowns(header: Header):
    expect(header.contacts).to_be_hidden()
    header.phone.click()
    expect(header.contacts).to_be_visible()
    expect(header.contacts).to_contain_text("Suport clienți")
    expect(header.contacts.locator('a[href^="tel:"]')).to_have_count(3)
    expect(header.schedule).to_be_hidden()
    header.hours.click()
    expect(header.contacts).to_be_hidden()
    expect(header.schedule).to_be_visible()
    for day in ("Luni", "Marți", "Miercuri", "Joi", "Vineri", "Sâmbătă", "Duminică"):
        expect(header.schedule).to_contain_text(re.compile(rf"{day}:\s*\d\d:\d\d-\d\d:\d\d"))
    header.phone.click()
    expect(header.schedule).to_be_hidden()
