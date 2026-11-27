from playwright.sync_api import Page


class ProductPage:

    def __init__(self, page: Page):
        self.page = page
        self.title = page.get_by_role("heading", level=1)