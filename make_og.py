"""Makes the share images (assets/brand/og-<lang>.jpg, 1200x630): the homepage's first screen, the avatar on the dark stage over its title.

    uv run --no-project --with pillow python make_og.py

The words are content/<lang>/home.json's hero.title, the picture assets/home/H-01.webp. The fonts are Windows' own for each script.
"""
import json
import os
import re

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
BRAND = os.path.join(ROOT, "assets", "brand")
FONTS = {"ko": "malgunbd.ttf", "en": "segoeuib.ttf", "ja": "YuGothB.ttc", "zh": "msyhbd.ttc"}
W, H = 1200, 630


def font(lang, size):
    return ImageFont.truetype(os.path.join(r"C:\Windows\Fonts", FONTS[lang]), size)


def fit(lang, text, size, width):
    while font(lang, size).getlength(text) > width:
        size -= 1
    return font(lang, size)


def lines(text, lang):
    """A title that would come out small stands on two lines, broken after its first sentence."""
    parts = [p.strip() for p in re.findall(r".+?(?:[.?!。？！]\s*|$)", text) if p.strip()]
    return parts if len(parts) == 2 and font(lang, 60).getlength(text) > W - 120 else [text]


def og(lang, visual):
    title = json.load(open(os.path.join(ROOT, "content", lang, "home.json"), encoding="utf-8"))["hero"]["title"]
    title = [x.replace("\u2060", "").replace("\u200b", "") for x in title]
    im = Image.new("RGB", (W, H))
    im.paste(visual, ((W - visual.width) // 2, -14))  # the chin stays above the words
    shade = Image.new("L", (1, H))
    for y in range(H):
        shade.putpixel((0, y), round(255 * min(1, max(0, (y - 262) / 150)) ** .8))
    im.paste(Image.new("RGB", (W, H)), (0, 0), shade.resize((W, H)))
    draw = ImageDraw.Draw(im)
    big = lines(title[1], lang)
    f = min((fit(lang, x, 72, W - 120) for x in big), key=lambda f: f.size)
    y = H - 62
    for x in reversed(big):
        draw.text((W / 2, y), x, font=f, fill=(245, 245, 247), anchor="ms")
        y -= round(f.size * 1.22)
    draw.text((W / 2, y - 6), title[0], font=fit(lang, title[0], 38, W - 120), fill=(210, 210, 215), anchor="ms")
    im.save(os.path.join(BRAND, "og-%s.jpg" % lang), quality=88, optimize=True, progressive=True)
    print("og-%s.jpg" % lang, f.size)


if __name__ == "__main__":
    picture = Image.open(os.path.join(ROOT, "assets", "home", "H-01.webp")).convert("RGB")
    picture = picture.resize((round(W * .84), round(picture.height * W * .84 / picture.width)), Image.LANCZOS)
    for language in FONTS:
        og(language, picture)
