from playwright.sync_api import Page, Locator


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

    def color_option(self, color_name: str) -> Locator:
        return self.color_options.and_(
            self.page.get_by_title(color_name, exact=True)
        )