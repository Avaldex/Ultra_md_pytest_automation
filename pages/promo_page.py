from playwright.sync_api import Page

from pages.navigation import open_page


class PromoPage:
    URL = "https://ultra.md/promo"

    def __init__(self, page: Page):
        self.page = page
        main = page.get_by_role("main")
        self.title = main.get_by_role("heading", level=1)
        self.categories = main.locator(".promo-list__categories-buttons")
        self.active_category = self.categories.locator("button.active")
        self.cards = main.locator(".promo-list__inner .promo-card")
        self.labels = self.cards.locator(".promo-card__label")
        self.links = self.cards.locator("a.promo-card__image")

    def open(self):
        open_page(self.page, self.URL, wait_until="load")

    def select_category(self, name: str):
        self.categories.get_by_role("button", name=name, exact=True).click()

    def campaign_urls(self) -> list[str]:
        return self.links.evaluate_all("links => links.map(link => link.href)")
