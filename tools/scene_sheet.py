"""Puts every scene of the homepage on one sheet, from the top, so that they are judged as a row and not one by one.

    uv run --no-project --with pillow python tools/scene_sheet.py <sheet.jpg> [language, ko]

It reads the page the preview built (.local/site), so the sheet shows what the page shows. A film gives four moments of its length, the light four of its 36 stills.
"""
import io
import os
import re
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOME = os.path.join(ROOT, "assets", "home")
ROW, LEFT, WIDTH = 250, 300, 2500


def scenes(lang):
    """[(section, name)] in the page's order, each once."""
    with open(os.path.join(ROOT, ".local", "site", lang, "index.html"), encoding="utf-8") as f:
        page = f.read()
    found, section = [], ""
    for m in re.finditer(r'<section[^>]*?(?:id="([^"]+)"|class="(end)[^"]*")|assets/home/((?!tiles/)[\w-]+)[@.]', page):
        section = m.group(1) or m.group(2) or section
        if m.group(3):
            name = re.sub(r"-tall$|(?<=H-11)-\d\d$", "", m.group(3))
            if (section, name) not in found:
                found.append((section, name))
    return found


def moments(name):
    if name == "H-11":
        return [Image.open(os.path.join(HOME, "H-11-%02d.webp" % n)) for n in (32, 8, 18, 26)]
    film = os.path.join(HOME, name + ".mp4")
    if not os.path.isfile(film):
        return [Image.open(os.path.join(HOME, name + ".webp"))]
    length = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", film], capture_output=True, text=True, check=True).stdout)
    return [Image.open(io.BytesIO(subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.2f" % (length * (i + .5) / 4), "-i", film, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"],
                                                 capture_output=True, check=True).stdout)) for i in range(4)]


def main(target, lang="ko"):
    rows = scenes(lang)
    sheet = Image.new("RGB", (LEFT + WIDTH, ROW * len(rows)), (60, 60, 64))  # grey: the scenes' own black must be seen to end
    draw, font = ImageDraw.Draw(sheet), ImageFont.truetype("arialbd.ttf", 24)
    for n, (section, name) in enumerate(rows):
        draw.text((10, n * ROW + 96), "%d  %s\n%s" % (n + 1, section, name), font=font, fill="white")
        x, pictures = LEFT, [i.convert("RGB") for i in moments(name)]
        room = (WIDTH - 8 * len(pictures)) / sum(i.width / i.height for i in pictures)
        for i in pictures:
            h = int(min(ROW - 8, room))
            i = i.resize((round(i.width * h / i.height), h), Image.LANCZOS)
            sheet.paste(i, (x, n * ROW + 4))
            x += i.width + 8
    sheet.save(target, quality=90)
    print("%d scenes: %s" % (len(rows), target))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(*sys.argv[1:])
