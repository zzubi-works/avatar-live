"""Makes the share images (assets/brand/og-<lang>.jpg, 1200x630): the homepage's first screen, the avatar over its title.

    uv run --no-project --with playwright --with pillow --with markdown python make_og.py

The words are content/<lang>/home.json's hero.title, the picture assets/home/H-01.webp. The browser draws them, so that they stand in the site's own type.
"""
import asyncio
import base64
import io
import os
import re

from PIL import Image
from playwright.async_api import async_playwright

from sitebuild.common import LANGS, esc, load

ROOT = os.path.dirname(os.path.abspath(__file__))
PAGE = """<!doctype html><html lang="%s"><meta charset="utf-8"><link rel="stylesheet" href="%s"><style>%s
html, body { width: 1200px; height: 630px; overflow: hidden; background: #000; color: #f5f5f7; }
img { position: absolute; left: 172px; top: 0; width: 856px; max-width: none; -webkit-mask-image: linear-gradient(#000 74%%, transparent); } /* the chin stays above the words */
i { position: absolute; inset: 0; background: linear-gradient(transparent 325px, rgba(0, 0, 0, .7) 375px, rgba(0, 0, 0, .9) 540px, #000); }
div { position: absolute; inset: auto 60px 46px; text-align: center; font-weight: 600; letter-spacing: -.028em; }
div:is(:lang(ja), :lang(zh-Hans)) { letter-spacing: -.01em; }
span { display: block; width: fit-content; margin: 0 auto; white-space: nowrap; transform-origin: 50%% 100%%; }
.tools { margin-bottom: 12px; color: #d2d2d7; font-size: 38px; line-height: 1.3; } .big { font-size: 72px; line-height: 1.18; }
</style><img src="data:image/webp;base64,%s"><i></i><div><span class="tools">%s</span>%s</div>"""
FIT = """async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode()));
for (const kind of ['tools', 'big']) { const all = [...document.querySelectorAll('.' + kind)]; let size = kind == 'big' ? 72 : 38;
  while (all.some(x => x.scrollWidth > 1080 || x.offsetWidth > 1080)) { size--; all.forEach(x => x.style.fontSize = size + 'px'); } }
await document.fonts.ready; return [getComputedStyle(document.querySelector('.big')).fontSize, [...document.fonts].filter(f => f.status == 'loaded').map(f => f.family)[0]]; }"""


def lines(text):
    """A long title stands on two lines, broken after its first sentence."""
    parts = [p.strip() for p in re.findall(r".+?(?:[.?!。？！]\s*|$)", text) if p.strip()]
    wide = sum(2 if ord(c) > 0x2E80 else 1 for c in text)
    return parts if len(parts) == 2 and wide > 34 else [text]


async def main():
    with open(os.path.join(ROOT, "assets", "home", "H-01.webp"), "rb") as f:
        picture = base64.b64encode(f.read()).decode()
    with open(os.path.join(ROOT, "assets", "site.css"), encoding="utf-8") as f:
        css = f.read()
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        for lang, about in LANGS.items():
            small, big = (x.replace("\u2060", "").replace("\u200b", "") for x in load(lang, "home.json")["hero"]["title"])
            page = await browser.new_page(viewport={"width": 1200, "height": 630})
            await page.set_content(PAGE % (about["html"], about["font"], css, picture, esc(small), "".join('<span class="big">%s</span>' % esc(x) for x in lines(big))), wait_until="networkidle")
            print("og-%s.jpg" % lang, await page.evaluate(FIT))
            shot = Image.open(io.BytesIO(await page.screenshot())).convert("RGB")
            shot.save(os.path.join(ROOT, "assets", "brand", "og-%s.jpg" % lang), quality=88, optimize=True, progressive=True)
            await page.close()
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
