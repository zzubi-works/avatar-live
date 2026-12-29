"""Makes the small pictures that run through the DLC cards of the homepage (assets/home/tiles/), from the pictures of the products themselves.

    uv run --no-project --with pillow python tools/make_tiles.py <.avatar-live-lab> <the BOOTH upload folder>

rooms      the rooms of the 3D packs and of the Christmas studio (site-51/media/rooms), and the eleven 2D rooms (bg2d/packs/baked): 4:3
reactions  the seventeen live reactions, cut to where each happens: 4:3
frames     the forty-six moving frames, cut out of their product pictures: 16:9; one of each pack is a film (name.mp4)
Which stands where is WALLS in sitebuild/home.py.
"""
import glob
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

from PIL import Image

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "home", "tiles")
FLAT = {"lofi": "night", "strawberry": "day", "sakura": "day", "gaming": "evening", "library": "evening", "green": "day", "xmas": "evening", "bedroom": "night", "attic": "day", "radio": "night", "party": "evening"}
# picture, and left, top and width of the cut as parts of the picture
TOYS = {"petting": ("01-1", .2, 0, .66), "freeze": ("01-1", .18, .18, .6), "hammer": ("04-1", .22, .16, .6), "breath-heart": ("01-1", .16, .08, .66), "claw": ("04-1", .22, 0, .62), "name-gift": ("01-1", .2, 0, .7),
        "heart-balloon": ("01-2", .24, 0, .64), "snow-pile": ("01-1", .2, .2, .58), "bubble": ("01-1", .22, .08, .6), "name-jar": ("04-1", .32, .1, .675), "toss": ("04-1", .2, .12, .62), "name-letters": ("01-1", .2, .14, .6),
        "friend": ("01-1", .2, .12, .6), "name-stamp": ("01-1", .02, 0, .72), "sleepy": ("01-1", .2, .16, .6), "name-note": ("01-1", .2, .18, .58), "heartbeat": ("01-1", .2, .12, .62)}
FILMS = {"1-04": 1, "2-05": 2, "3-02": 3, "4-04": 4, "5-06": 5, "6-05": 6}  # these frames are the ones their pack's film shows


def save(im, kind, name, size):
    im.convert("RGB").resize(size, Image.LANCZOS).save(os.path.join(OUT, kind, name + ".webp"), quality=80, method=6)


def room(job):
    path, name = job
    with Image.open(path) as im:
        w = round(im.height * 4 / 3)
        save(im.crop(((im.width - w) // 2, 0, (im.width - w) // 2 + w, im.height)), "rooms", name, (480, 360))


def toy(job):
    base, name = job
    shot, x, y, w = TOYS[name]
    with Image.open(os.path.join(base, name, shot + ".png")) as im:
        cw = im.width * w
        ch = cw * 3 / 4
        x, y = min(im.width * x, im.width - cw), min(im.height * y, im.height - ch)
        save(im.crop((round(x), round(y), round(x + cw), round(y + ch))), "reactions", name, (480, 360))


def frame(job):
    path, name = job
    with Image.open(path) as im:  # 2048 square, the frame's picture stands at the same place in all of them
        save(im.crop((34, 541, 2014, 1655)), "frames", name, (560, 315))


def film(job):
    path, name = job
    stem = os.path.join(OUT, "frames", name)
    cut = "[0:v]fps=30,scale=640:-2:flags=lanczos,format=yuv420p,split[a][b];[a]trim=0.4,setpts=PTS-STARTPTS[a1];[b]trim=0:0.4,setpts=PTS-STARTPTS[b1];[a1][b1]xfade=duration=0.4:offset=4.2,format=yuv420p"
    for out, how in ((stem + ".mp4", ["h264_nvenc", "-cq", "31"]), (stem + ".av1.mp4", ["av1_nvenc", "-cq", "40"])):
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", path, "-filter_complex", cut, "-an", "-c:v", how[0], "-preset", "p7", "-tune", "hq", "-rc", "vbr", *how[1:], "-b:v", "0", "-movflags", "+faststart", out], check=True)


def main(lab, booth):
    for kind in ("rooms", "reactions", "frames"):
        os.makedirs(os.path.join(OUT, kind), exist_ok=True)
    packs = sorted(glob.glob(os.path.join(booth, "4-*", "*", "")))
    rooms = [(p, os.path.basename(p)[:-4]) for p in glob.glob(os.path.join(lab, "site-51", "media", "rooms", "*.png"))]
    rooms += [(os.path.join(lab, "bg2d", "packs", "baked", "bg2d-" + n, "backgrounds", n, "preview-%s.jpg" % t), "2d-" + n) for n, t in FLAT.items()]
    frames = [(p, "%d-%s" % (k, os.path.basename(p)[:2])) for k, d in enumerate(packs, 1) for p in sorted(glob.glob(os.path.join(d, "1-사진", "*.png")))[1:]]  # the first picture is the cover
    with ThreadPoolExecutor(4) as x:
        for work, jobs in ((room, rooms), (toy, [(os.path.join(lab, "interaction-dlc", "상품-작업", "정지화면"), n) for n in TOYS]), (frame, frames)):
            list(x.map(work, jobs))
    with ThreadPoolExecutor(2) as x:
        list(x.map(film, [(glob.glob(os.path.join(packs[k - 1], "1-영상", "*.mp4"))[0], n) for n, k in FILMS.items()]))
    print(len(rooms), "rooms", len(TOYS), "reactions", len(frames), "frames")


if __name__ == "__main__":
    main(*sys.argv[1:])
