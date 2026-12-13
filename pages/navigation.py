from typing import Literal

from playwright.sync_api import Page

WaitUntil = Literal["commit", "domcontentloaded", "load", "networkidle"]


def open_page(
    page: Page,
    url: str,
    wait_until: WaitUntil = "domcontentloaded",
) -> None:
    response = page.goto(url, wait_until=wait_until, timeout=60_000)
    if response is None:
        raise AssertionError(f"No HTTP response for {url}")
    if not response.ok:
        raise AssertionError(
            f"Navigation failed: HTTP {response.status} {response.status_text} "
            f"at {response.url} (requested {url})"
        )
