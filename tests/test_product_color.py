from playwright.sync_api import Page, expect
from pages.product_page import ProductPage


def test_product_color_switching(consent_page: Page):
    page = consent_page
    product = ProductPage(page)

    page.goto(
        "https://ultra.md/telefoane/smartphone/"
        "apple-iphone-18-pro-12-gb-2048-gb-5g-bordo",
        wait_until="domcontentloaded",
        timeout=60_000
    )

    expect(product.color_options).to_have_count(4)
    expect(product.selected_color).to_have_count(1)
    expect(product.selected_color).to_have_attribute(
        "title", "Bordo"
    )

    expect(product.main_image).to_be_visible()

    expect(product.main_image).to_have_js_property(
        "complete", True, timeout=20_000
    )

    assert product.main_image.evaluate(
        "(img) => img.naturalWidth"
    ) > 0, "Initial image is not loaded"

    colors = [
        "Negru",
        "Argintiu",
        "Albastru deschis",
        "Bordo"
    ]

    for color in colors:

        old_image = product.main_image.get_attribute("src")
        assert old_image, "Initial image has no src"

        color_option = product.color_option(color)

        expect(color_option).to_be_visible()

        expected_url = color_option.get_attribute("href")
        assert expected_url, f"Missing URL for {color}"

        color_option.click()

        expect(page).to_have_url(
            expected_url, timeout=30_000
        )

        expect(product.selected_color).to_have_count(1)

        expect(product.selected_color).to_have_attribute(
            "title", color
        )

        expect(product.title).to_contain_text("iPhone 18 Pro")

        expect(product.main_image).to_be_visible()

        expect(product.main_image).not_to_have_attribute(
            "src", old_image, timeout=20_000
        )

        new_image = product.main_image.get_attribute("src")
        assert new_image, f"Missing image src for {color}"

        expect(product.main_image).to_have_js_property(
            "complete", True, timeout=20_000
        )

        assert product.main_image.evaluate(
            "(img) => img.naturalWidth"
        ) > 0, f"Image is not loaded for {color}"

        print(f"Color {color}: image changed and loaded")