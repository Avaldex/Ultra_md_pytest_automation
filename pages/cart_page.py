from playwright.sync_api import Locator, Page

from pages.navigation import open_page


class CartPage:
    URL = "https://ultra.md/cart"

    def __init__(self, page: Page):
        self.page = page
        main = page.get_by_role("main")
        self.main = main
        self.quantity = main.get_by_role("spinbutton")
        self.line_total = main.locator(".cart-item__current-price")
        rows = main.locator(".cart-summary__row")
        self.subtotal = rows.filter(has_text="produse în valoare de")
        self.total = rows.filter(has=page.get_by_text("Total", exact=True))
        self.plus = main.locator(r'button[x-on\:click^="increaseQuantity"]')
        self.minus = main.locator(r'button[x-on\:click^="decreaseQuantity"]')
        self.remove = main.locator(".cart-item__button--trash")
        self.empty = main.get_by_text("Coșul dvs este gol", exact=True)

    def product_link(self, name: str) -> Locator:
        return self.main.get_by_role("link", name=name, exact=True)

    def open(self):
        open_page(self.page, self.URL, wait_until="load")

    def update(self, button: Locator):
        with self.page.expect_response(
            lambda r: r.request.is_navigation_request() and r.url == self.URL
        ) as navigation:
            button.click()
        response = navigation.value
        assert response.ok, f"Cart refresh failed: HTTP {response.status}"
        self.page.wait_for_load_state("load")
