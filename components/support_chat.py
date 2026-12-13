from playwright.sync_api import Locator, Page


class SupportChat:
    def __init__(self, page: Page):
        self.root = page.locator(".online-chat-root")
        self.launcher = self.root.get_by_role("button", name="Suntem online")
        self.options = self.root.get_by_role("list")
        self.message = self.root.get_by_role("textbox", name="Trimiteți mesaj...")

    def option(self, label: str) -> Locator:
        return self.options.get_by_text(label, exact=True)

    def open(self):
        self.option("Online-chat").click()
