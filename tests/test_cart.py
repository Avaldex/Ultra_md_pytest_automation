from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.product_page import ProductPage


PRODUCT_NAME = "Smartphone Apple iPhone 18 Pro Bordo"
PRODUCT_URL = (
    "https://ultra.md/telefoane/smartphone/"
    "apple-iphone-18-pro-12-gb-2048-gb-5g-bordo"
)


def check_cart(cart: CartPage, quantity: int, unit_price: int):
    amount = f"{unit_price * quantity:,} lei".replace(",", " ")
    expect(cart.product_link(PRODUCT_NAME)).to_have_attribute("href", PRODUCT_URL)
    expect(cart.quantity).to_have_value(str(quantity))
    expect(cart.line_total).to_have_text(amount)
    expect(cart.subtotal).to_have_text(f"{quantity} produse în valoare de {amount}")
    expect(cart.total).to_have_text(f"Total {amount}")
    print(f"Cart: {quantity} x {unit_price} lei = {amount}")


@pytest.mark.smoke
def test_cart_add_increase_decrease_and_remove(consent_page: Page, output_path: str):
    product = ProductPage(consent_page)
    product.open(PRODUCT_URL)
    expect(product.current_price).to_be_visible()
    raw_price = product.product_grid.get_attribute("data-price")
    assert raw_price, "Missing product price"
    unit_price = int(raw_price)
    assert unit_price > 0
    expect(product.current_price).to_have_text(f"{unit_price:,} lei".replace(",", " "))
    product.add_to_cart()

    cart = CartPage(consent_page)
    cart.open()
    for action, quantity, step in [
        (None, 1, "01-added"),
        (cart.plus, 2, "02-increased"),
        (cart.minus, 1, "03-decreased"),
    ]:
        if action is not None:
            cart.update(action)
        check_cart(cart, quantity, unit_price)
        consent_page.screenshot(path=Path(output_path) / f"{step}.png")

    cart.update(cart.remove)
    expect(cart.empty).to_be_visible()
    expect(cart.product_link(PRODUCT_NAME)).to_have_count(0)
    expect(cart.quantity).to_have_count(0)
    consent_page.screenshot(path=Path(output_path) / "04-empty.png")
