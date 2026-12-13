from html import escape
from pathlib import Path

from playwright.sync_api import Page


class FooterGallery:
    def __init__(self, folder: Path):
        self.folder = folder
        self.folder.mkdir(parents=True, exist_ok=True)
        self.entries = []

    def start(self, section: str, label: str, target: str):
        number = len(self.entries) + 1
        self.entries.append(
            f"<article><h2>{number:02} · {escape(section)} / {escape(label)}</h2>"
            f"<p>Expected URL · {escape(target)}</p><div>"
        )

    def before(self, page: Page):
        name = f"{len(self.entries):02}-before.png"
        page.screenshot(
            path=self.folder / name,
            animations="disabled",
            style="footer a:hover { outline: 3px solid #ffda38 !important; outline-offset: 3px; }",
        )
        self.entries[-1] += self.image(name, "Before click")
        self.save()

    def failure(self, page: Page, error: Exception):
        if not page.is_closed():
            name = f"{len(self.entries):02}-failure.png"
            page.screenshot(path=self.folder / name, animations="disabled")
            self.entries[-1] += self.image(name, "Failure · " + page.url)
        self.entries[-1] += f'<strong style="color:#a11">Failed · {escape(str(error)[:300])}</strong>'
        self.save()

    def after(self, page: Page, title: str):
        name = f"{len(self.entries):02}-after.png"
        page.screenshot(path=self.folder / name, animations="disabled")
        self.entries[-1] += self.image(name, title + " · " + page.url)
        self.save()

    @staticmethod
    def image(name: str, caption: str) -> str:
        return (
            f'<figure><figcaption>{escape(caption)}</figcaption>'
            f'<a href="{name}"><img src="{name}" alt="{escape(caption)}"></a></figure>'
        )

    def save(self):
        html = """<!doctype html><html lang="en"><meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>Footer navigation review</title>
        <style>
        body{font:16px system-ui;background:#eef3f8;color:#12284a;margin:3%}
        article{background:white;border-radius:14px;padding:20px;margin:22px 0}
        h2{margin:0;font-size:20px}p,figcaption{overflow-wrap:anywhere;color:#435777}
        div{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px}
        figure{margin:0;display:flex;flex-direction:column;justify-content:space-between}
        img{width:100%;margin-top:10px;cursor:zoom-in;border:1px solid #dae2ed}
        @media(max-width:800px){div{grid-template-columns:1fr}}
        </style><body><h1>Footer navigation review</h1>
        <p>Click an image to see it at full size. The yellow outline marks the selected link.</p>"""
        html += "".join(entry + "</div></article>" for entry in self.entries)
        (self.folder / "index.html").write_text(html + "</body></html>", encoding="utf-8")
