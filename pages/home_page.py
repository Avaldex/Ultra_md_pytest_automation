
from playwright.sync_api import Page
from components.search_component import SearchComponent


class HomePage:

    def __init__(self, page: Page):
        self.page = page
        self.search = SearchComponent(page)

    def open(
        self,
        language: str = "ro",
        wait_until: str = "domcontentloaded"
    ):
        urls = {
            "ro": "https://ultra.md/",
            "ru": "https://ultra.md/ru"
        }

        self.page.goto(
            urls[language],
            wait_until=wait_until,
            timeout=60_000
        )
