import pytest
from playwright.sync_api import Page, expect

from pages.promo_page import PromoPage


@pytest.fixture
def promo(consent_page: Page) -> PromoPage:
    promo = PromoPage(consent_page)
    promo.open()
    expect(promo.title).to_have_text("Promoții")
    expect(promo.active_category).to_have_text("Toate")
    expect(promo.cards.first).to_be_visible()
    return promo


@pytest.mark.parametrize(
    "category, promo_type",
    [
        pytest.param("Reduceri", "discount", id="discounts"),
        pytest.param("Rate 0%", "installment", id="zero-interest"),
        pytest.param("Cadou la cumpărare", "gift", id="gifts"),
    ],
)
def test_promo_category_filters_cards(promo: PromoPage, category: str, promo_type: str):
    promo.select_category(category)
    expect(promo.page).to_have_url(f"{promo.URL}?type={promo_type}", timeout=20_000)
    expect(promo.active_category).to_have_text(category)
    expect(promo.labels.first).to_be_visible()
    expect(promo.labels).to_have_text([category] * promo.cards.count())


@pytest.mark.smoke
def test_all_promotions_restores_initial_campaigns(promo: PromoPage):
    expect(promo.links).to_have_count(promo.cards.count())
    initial_urls = promo.campaign_urls()
    assert initial_urls, "No campaigns on the first page"

    promo.select_category("Rate 0%")
    expect(promo.active_category).to_have_text("Rate 0%")
    expect(promo.labels.first).to_have_text("Rate 0%")
    assert promo.campaign_urls() != initial_urls, "Campaign list did not change"

    promo.select_category("Toate")
    expect(promo.page).to_have_url(promo.URL, timeout=20_000)
    expect(promo.active_category).to_have_text("Toate")
    expect(promo.links).to_have_count(len(initial_urls))
    assert promo.campaign_urls() == initial_urls, "Initial campaign list was not restored"
