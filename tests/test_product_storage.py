import re

from playwright.sync_api import Page, expect
from pages.product_page import ProductPage


def read_price(product: ProductPage) -> int:

    expect(product.current_price).to_be_visible()
    expect(product.currency).to_be_visible()
    expect(product.currency).to_have_text("lei")

    price_text = product.current_price.inner_text()
    normalized_price = " ".join(price_text.split())

    assert re.fullmatch(
        r"(?:[0-9]+|[0-9]{1,3}(?: [0-9]{3})+) lei",
        normalized_price
    ), f"Invalid price format: {price_text}"

    ui_price = int(
        "".join(price_text.replace("lei", "").split())
    )

    expect(product.product_grid).to_have_count(1)

    dom_price = product.product_grid.get_attribute(
        "data-price"
    )

    assert dom_price, "Missing data-price"

    assert ui_price > 0, "Price must be positive"

    assert ui_price == int(dom_price), (
        f"UI price {ui_price} differs from DOM price {dom_price}"
    )

    return ui_price


def test_product_storage_price_update(consent_page: Page):

    page = consent_page
    product = ProductPage(page)

    page.goto(
        "https://ultra.md/telefoane/smartphone/"
        "apple-iphone-18-pro-12-gb-2048-gb-5g-bordo",
        wait_until="domcontentloaded",
        timeout=60_000
    )

    storage_codes = {
        "256": "272317",
        "512": "272321",
        "1024": "272309",
        "2048": "272313"
    }

    expect(product.storage_options).to_have_count(4)
    expect(product.selected_storage).to_have_count(1)
    expect(product.selected_storage).to_have_text("2048")

    expect(product.selected_color).to_have_attribute(
        "title", "Bordo"
    )

    expect(product.product_grid).to_have_attribute(
        "data-code", storage_codes["2048"]
    )

    old_price = read_price(product)

    print(f"Initial storage: 2048 GB, price: {old_price} lei")

    for storage in storage_codes:

        storage_option = product.storage_option(storage)

        expect(storage_option).to_be_visible()

        expected_url = storage_option.get_attribute("href")

        assert expected_url, f"Missing URL for {storage} GB"

        storage_option.click()

        expect(page).to_have_url(
            expected_url, timeout=30_000
        )

        expect(product.selected_storage).to_have_count(1)

        expect(product.selected_storage).to_have_text(
            storage
        )

        expect(product.selected_color).to_have_attribute(
            "title", "Bordo"
        )

        expect(product.title).to_contain_text(
            "iPhone 18 Pro"
        )

        expect(product.product_grid).to_have_attribute(
            "data-code", storage_codes[storage]
        )

        new_price = read_price(product)

        if new_price != old_price:
            print(
                f"{storage} GB: price changed "
                f"from {old_price} to {new_price} lei"
            )
        else:
            print(
                f"{storage} GB: price remains "
                f"{new_price} lei"
            )

        old_price = new_price
