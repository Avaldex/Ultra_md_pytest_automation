from playwright.sync_api import Page, Locator
from pages.navigation import open_page


class ProductPage:

    def __init__(self, page: Page):
        self.page = page
        self.title = page.get_by_role("heading", level=1)

        self.color_options = page.locator(
            ".product-color a.product-color__item"
        )

        self.selected_color = page.locator(
            "#description .product-color a.product-color__item.checked"
        )

        self.main_image = page.locator(
            '#gallery button.product-gallery__slide-btn[data-index="0"] img'
        )

        self.storage_options = page.locator(
            "#description .product-details__specs a.badge--spec"
        )

        self.selected_storage = page.locator(
            "#description .product-details__specs a.badge--spec.active"
        )

        self.current_price = page.locator(
            "#purchase-card .product-purchase-card__new-price"
        )

        self.currency = self.current_price.locator("span")

        self.product_grid = page.locator(
            ".product-grid[data-code][data-price]"
        )

    def open(self, url: str) -> None:
        open_page(self.page, url)

    def color_option(self, color_name: str) -> Locator:
        return self.color_options.and_(
            self.page.get_by_title(color_name, exact=True)
        )

    def storage_option(self, storage: str) -> Locator:
        return self.storage_options.and_(
            self.page.get_by_text(storage, exact=True)
        )
