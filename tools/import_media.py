"""Makes the site's files from the originals of the filming list.

    uv run --no-project --with pillow python tools/import_media.py <folder of originals> [H-05 G-012 ...]
    uv run --no-project --with pillow python tools/import_media.py --tall <original> home/<name> [lines, 900] [shape, 4/5] [middle, 0.5]
    uv run --no-project --with pillow python tools/import_media.py --lamp <folder with H-11-00.png to H-11-35.png> [shape, 0.9444] [middle, 0.4785]
    uv run --no-project --with pillow python tools/import_media.py --one <original> <home|guide>/<name> [start] [seconds] [still]

H-* go to assets/home/, G-* to assets/guide/ (lower case, as the guide's text writes them). A picture becomes name.webp with name@640/@960/@1600.webp
beside it; a film name.mp4 and name.av1.mp4 (1080 lines, no sound) with its first frame, or the one at [still] seconds, as name.webp. Files that are newer than their original are kept.
--tall adds name-tall.mp4, a 4:5 (or another shape) of a wide film, for phones. "middle" is where the cut's middle stands across the original, 0 to 1.
"""
import os
import re
import subprocess
import sys

from PIL import Image

ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets")


def picture(im, stem, widest=2560):
    if im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGB")
    if im.width > widest:
        im = im.resize((widest, round(im.height * widest / im.width)), Image.LANCZOS)
    os.makedirs(os.path.dirname(stem), exist_ok=True)
    im.save(stem + ".webp", quality=84, method=6)
    for w in (640, 960, 1600):
        if w < im.width:
            im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save("%s@%d.webp" % (stem, w), quality=82, method=6)


def film(src, stem, start=None, seconds=None, still=None):
    os.makedirs(os.path.dirname(stem), exist_ok=True)
    cut = (["-ss", start] if start else []) + (["-t", seconds] if seconds else [])
    base = ["ffmpeg", "-v", "error", "-y"] + cut + ["-i", src]
    size = ["-an", "-vf", "scale=-2:'min(1080,ih)':flags=lanczos,format=yuv420p", "-movflags", "+faststart"]
    subprocess.run(base + size + ["-c:v", "h264_nvenc", "-preset", "p7", "-tune", "hq", "-rc", "vbr", "-cq", "29", "-b:v", "0", "-maxrate", "6M", "-bufsize", "12M", stem + ".mp4"], check=True)
    subprocess.run(base + size + ["-c:v", "av1_nvenc", "-preset", "p7", "-tune", "hq", "-rc", "vbr", "-cq", "38", "-b:v", "0", "-maxrate", "3500k", "-bufsize", "7M", stem + ".av1.mp4"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", still or "0", "-i", stem + ".mp4", "-frames:v", "1", stem + ".tmp.png"], check=True)
    with Image.open(stem + ".tmp.png") as im:
        im.convert("RGB").save(stem + ".webp", quality=80, method=6)
    os.remove(stem + ".tmp.png")


def one(src, target, start=None, seconds=None, still=None):
    stem = os.path.join(ASSETS, *target.split("/"))
    made = stem + (".mp4" if src.lower().endswith((".mp4", ".mov", ".webm")) else ".webp")
    if not (start or still) and os.path.isfile(made) and os.path.getmtime(made) > os.path.getmtime(src):
        return
    if made.endswith(".mp4"):
        film(src, stem, start, seconds, still)
    else:
        with Image.open(src) as im:
            picture(im, stem, 1600 if re.search(r"H-11-\d\d$", target) else 2560)
    print("%s  %d KB" % (os.path.relpath(made, ASSETS), os.path.getsize(made) // 1024))


def tall(src, target, lines="900", shape="4/5", middle="0.5"):
    stem = os.path.join(ASSETS, *target.split("/")) + "-tall"
    base = ["ffmpeg", "-v", "error", "-y", "-i", src, "-an", "-vf", "crop=ih*%s:ih:iw*%s-ow/2:0,scale=-2:%s:flags=lanczos,format=yuv420p" % (shape, middle, lines), "-movflags", "+faststart", "-preset", "p7", "-tune", "hq", "-rc", "vbr", "-b:v", "0"]
    subprocess.run(base + ["-c:v", "h264_nvenc", "-cq", "31", "-maxrate", "2200k", "-bufsize", "4400k", stem + ".mp4"], check=True)
    subprocess.run(base + ["-c:v", "av1_nvenc", "-cq", "41", "-maxrate", "1100k", "-bufsize", "2200k", stem + ".av1.mp4"], check=True)


def lamp(folder, shape="0.9444", middle="0.4785"):
    """The light's 36 stills, cut to the avatar. The camera's film goes round clockwise; the page's map counts the other way (home.js), so the numbers are turned.
    A wider shape (1.1) leaves room for an arm: the sides are not faded, so an arm that leaves the box is cut off straight."""
    for n in range(36):
        with Image.open(os.path.join(folder, "H-11-%02d.png" % ((36 - n) % 36))) as im:
            half, x = 1304 * float(shape) / 2, im.width * float(middle)
            still, stem = im.convert("RGB").crop((round(x - half), 136, round(x + half), 1440)).resize((round(1200 * float(shape)), 1200), Image.LANCZOS), os.path.join(ASSETS, "home", "H-11-%02d" % n)
        if n == 32:  # the one the page begins with, in smaller sizes too
            picture(still, stem)
        else:
            still.save(stem + ".webp", quality=84, method=6)


def main(args):
    sys.stdout.reconfigure(encoding="utf-8")
    if args[0] == "--tall":
        return tall(*args[1:])
    if args[0] == "--lamp":
        return lamp(*args[1:])
    if args[0] == "--one":
        return one(*args[1:])
    for f in sorted(os.listdir(args[0])):
        name, ext = os.path.splitext(f)
        if ext.lower() not in (".png", ".jpg", ".mp4", ".mov", ".webm") or (args[1:] and not any(name == a or name.startswith(a + "-") for a in args[1:])):
            continue
        if name.startswith("H-"):
            one(os.path.join(args[0], f), "home/" + name)
        elif name.startswith("G-"):
            one(os.path.join(args[0], f), "guide/" + name.lower())


if __name__ == "__main__":
    main(sys.argv[1:])
