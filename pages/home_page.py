
from playwright.sync_api import Page
from components.search_component import SearchComponent
from pages.navigation import WaitUntil, open_page


class HomePage:

    def __init__(self, page: Page):
        self.page = page
        self.search = SearchComponent(page)

    def open(
        self,
        language: str = "ro",
        wait_until: WaitUntil = "domcontentloaded"
    ):
        urls = {
            "ro": "https://ultra.md/",
            "ru": "https://ultra.md/ru"
        }

        open_page(self.page, urls[language], wait_until)
