
from playwright.sync_api import Page, Locator


class CatalogPage:

    def __init__(self, page: Page):
        self.page = page

        self.title = page.get_by_role("heading", level=1)

        self.diagonal_title = page.get_by_text(
            "Diagonala ecranului (inch)", exact=True
        )

        self.diagonal_filter = page.locator(".filter").filter(
            has=self.diagonal_title
        )

        self.show_more_button = self.diagonal_filter.locator(
            ".filter-checkbox__show-more"
        )

        self.apply_button = page.locator("form.filters").get_by_role(
            "button", name="Aplic\u0103", exact=True
        )

        self.product_titles = page.locator(
            ".product-cards .product-card__title"
        )

        self.checked_diagonals = self.diagonal_filter.locator(
            'input[type="checkbox"]:checked'
        )

    def diagonal_checkbox(self, size: int) -> Locator:
        return self.diagonal_filter.locator(
            f'input[type="checkbox"][title="{size} "]'
        )

    def diagonal_label(self, size: int) -> Locator:
        return self.diagonal_filter.locator("label").filter(
            has=self.page.locator(
                f'input[type="checkbox"][title="{size} "]'
            )
        )

    def show_all_diagonals(self):
        self.show_more_button.click()

    def apply_filters(self):
        self.apply_button.click()
