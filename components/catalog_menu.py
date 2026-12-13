
import re

from playwright.sync_api import Page, Locator


class CatalogMenu:

    def __init__(self, page: Page):
        self.page = page

        self.open_button = page.get_by_role(
            "button", name=re.compile(r"Deschide.*catalog")
        )

        self.menu = page.locator(".catalog-menu-dialog")
        self.active_tab = self.menu.locator(".catalog-menu-dialog__tab.active")
        self.wifi_adapter_link = self.active_tab.locator(
            'a[href="/internet-si-retea/adaptoare-wi-fi"]'
        )

    def open(self):
        self.open_button.click()

    def hover_category(self, category_name: str):
        self.menu.locator(".catalog-menu__btn").filter(
            has_text=category_name
        ).hover()

    def category_link(self, category_name: str) -> Locator:
        return self.menu.get_by_role(
            "link", name=category_name, exact=True
        )

    def active_shortcut(self, label: str) -> Locator:
        return self.active_tab.get_by_role("link", name=label, exact=True)

    def open_category(self, category_name: str):
        self.category_link(category_name).click()
