
from playwright.sync_api import Page, Locator


class SearchComponent:

    def __init__(self, page: Page):
        self.page = page
        self.search_form = page.get_by_role("search")
        self.input = self.search_form.get_by_role("textbox")
        self.clear_button = self.search_form.locator("button.js-clear")
        self.results = page.locator(".search-modal__items")

    def fill(self, text: str):
        self.input.fill(text)

    def type_text(self, text: str, delay: int = 100):
        self.input.press_sequentially(text, delay=delay)

    def clear(self):
        self.clear_button.click()

    def find_product(self, product_name: str) -> Locator:
        return self.results.get_by_role("link").filter(
            has_text=product_name
        ).first
