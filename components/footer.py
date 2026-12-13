from playwright.sync_api import Locator, Page


class Footer:
    def __init__(self, page: Page):
        self.page = page
        self.root = page.get_by_role("contentinfo")
        self.columns = self.root.locator(".footer__navigation-item--dropdown")

    def link(self, section: str, label: str) -> Locator:
        column = self.columns.filter(has=self.page.get_by_text(section, exact=True))
        return column.get_by_role("link", name=label, exact=True)
