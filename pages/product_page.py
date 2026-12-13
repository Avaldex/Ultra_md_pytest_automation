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
        self.add_button = page.locator("#purchase-card").get_by_role(
            "button", name="În coș", exact=True
        )

        self.product_grid = page.locator(
            ".product-grid[data-code][data-price]"
        )

    def open(self, url: str) -> None:
        open_page(self.page, url)

    def add_to_cart(self) -> None:
        with self.page.expect_response(
            lambda r: r.url == "https://ultra.md/cart/add-product"
            and r.request.method == "POST"
        ) as added:
            self.add_button.click()
        response = added.value
        assert response.ok, f"Add to cart failed: HTTP {response.status}"
        response.finished()

    def color_option(self, color_name: str) -> Locator:
        return self.color_options.and_(
            self.page.get_by_title(color_name, exact=True)
        )

    def storage_option(self, storage: str) -> Locator:
        return self.storage_options.and_(
            self.page.get_by_text(storage, exact=True)
        )
