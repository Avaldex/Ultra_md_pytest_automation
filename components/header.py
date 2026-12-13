import re

from playwright.sync_api import Locator, Page


class Header:
    def __init__(self, page: Page):
        self.page = page
        self.root = page.get_by_role("banner")
        self.address = self.root.get_by_role("navigation").get_by_role(
            "link", name=re.compile("pe hartă")
        )
        self.login = self.root.get_by_role("button").filter(has_text="Logare")
        self.phone, self.contacts = self.dropdown(r"^\+373")
        self.hours, self.schedule = self.dropdown("^Lu ")

    def dropdown(self, pattern: str) -> tuple[Locator, Locator]:
        button = self.page.get_by_role("button", name=re.compile(pattern))
        group = self.root.locator(".header__contacts-dropdown").filter(has=button)
        return group.get_by_role("button"), group.locator(".header__contacts-dropdown-content")

    def open_link(self, label: str):
        self.root.get_by_role("link").filter(has_text=label).click()

    def open_map(self) -> Page:
        with self.page.expect_popup() as popup:
            self.address.click()
        return popup.value
