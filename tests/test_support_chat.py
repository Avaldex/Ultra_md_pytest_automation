import pytest
from playwright.sync_api import Page, expect

from components.support_chat import SupportChat
from pages.navigation import open_page


@pytest.fixture
def functional_cookies() -> bool:
    # TalkMe requires functional cookies in this module only.
    return True


def test_hover_reveals_support_channels_and_opens_online_chat(consent_page: Page):
    open_page(consent_page, "https://ultra.md/compare", wait_until="load")
    chat = SupportChat(consent_page)
    expect(chat.launcher).to_be_visible(timeout=25_000)
    online = chat.launcher.inner_text().strip().startswith("Suntem online")
    expect(chat.options).to_be_hidden()
    chat.launcher.hover()
    expect(chat.options).to_be_visible()
    for label in ("Viber", "Telegram", "Scrie opinia"):
        expect(chat.option(label)).to_be_visible()
    if online:
        print("TalkMe: live chat")
        expect(chat.option("Comandă apel")).to_be_visible()
        expect(chat.option("Online-chat")).to_be_visible()
        chat.open("Online-chat")
        expect(chat.message).to_be_visible(timeout=15_000)
        expect(chat.message).to_be_editable()
    else:
        print("TalkMe: question form")
        expect(chat.option("Adresați-ne întrebarea")).to_be_visible()
        chat.open("Adresați-ne întrebarea")
        expect(chat.question).to_be_visible(timeout=15_000)
        expect(chat.question).to_be_editable()
        for name in ("Telefonul tău mobil", "E-mailul dvs."):
            expect(chat.root.get_by_role("textbox", name=name)).to_be_editable()
