from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from components.footer import Footer
from pages.promo_page import PromoPage
from footer_gallery import FooterGallery


INFO = "Informație"
PROMO = "Promoții și Certificate"
POPULAR = "Categorii populare"
CERTIFICATES = "certificate-si-carduri-cadou"


@pytest.fixture(scope="module")
def gallery(pytestconfig: pytest.Config) -> FooterGallery:
    return FooterGallery(Path(pytestconfig.option.output) / "footer")


@pytest.mark.parametrize(
    "section, label, path, heading",
    [
        (INFO, "Contactele noastre", "contacts", None),
        (INFO, "Livrare", "delivery", None),
        (
            INFO, "Politica de confidențialitate",
            "page/politica-de-confidentialitate",
            "Politica privind protecția datelor cu caracter personal",
        ),
        (INFO, "Politica cookies", "cookies", None),
        (INFO, "Returnare si Garantie", "page/returnare-si-garantie", "Returnare si garantie"),
        (INFO, "Metode de plată", "payment-methods", None),
        (INFO, "Ultra Credit", "credit", None),
        (INFO, "Cariera", "cariera", "Cariera ta la Ultra"),
        (PROMO, "Promoții", "promo", None),
        (PROMO, "Certificate cadou", f"{CERTIFICATES}/certificate-cadou", None),
        (PROMO, "Certificate de instalare", f"{CERTIFICATES}/certificate-de-instalare", None),
        (PROMO, "Certificate promotionale", f"{CERTIFICATES}/certificate-promotionale", None),
        (POPULAR, "Telefoane", "telefoane/smartphone", "Smartphone"),
        (POPULAR, "Laptopuri", "tehnica-computer/laptopuri", None),
        (POPULAR, "Televizoare", "televizoare-si-accesorii/televizoare", None),
        (POPULAR, "Frigidere", "electrocasnice-mari-pentru-bucatarie/frigidere", None),
        (POPULAR, "Aspiratoare", "ingrijire-locuinta/aspiratoare", None),
        (POPULAR, "Mașini de Spălat Rufe", "spalare-si-uscare/masini-de-spalat-rufe", None),
    ],
    ids=[
        "contacts", "delivery", "privacy", "cookies", "returns", "payment", "credit",
        "careers", "promotions", "gift-certificates", "installation-certificates",
        "promotional-certificates", "phones", "laptops", "tvs", "fridges",
        "vacuum-cleaners", "washing-machines",
    ],
)
def test_footer_navigation(
    consent_page: Page, section: str, label: str, path: str, heading: str | None,
    gallery: FooterGallery,
):
    page = consent_page
    expected_url = f"https://ultra.md/{path}"
    gallery.start(section, label, expected_url)
    try:
        check_navigation(page, gallery, section, label, expected_url, heading or label)
    except Exception as error:
        gallery.failure(page, error)
        raise


def check_navigation(
    page: Page, gallery: FooterGallery, section: str, label: str,
    expected_url: str, heading: str,
):
    PromoPage(page).open()
    link = Footer(page).link(section, label)
    expect(link).to_be_visible()
    expect(link).to_have_js_property("href", expected_url)
    link.hover()
    gallery.before(page)

    # Require a real navigation even when Promoții reloads the current page.
    with page.expect_response(
        lambda r: r.request.is_navigation_request() and r.frame == page.main_frame
    ) as navigation:
        link.click()
    response = navigation.value
    assert response.ok, f"{label}: HTTP {response.status} at {response.url}"
    expect(page).to_have_url(expected_url)
    title = page.get_by_role("heading", level=1)
    expect(title).to_be_visible()
    page.wait_for_load_state("load")
    gallery.after(page, title.inner_text())
    expect(title).to_have_text(heading)
