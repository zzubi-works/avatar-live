# AVATAR LIVE — Website

Product site and user guide for **AVATAR LIVE** by Curious Bobby Co.

**→ https://zzubi-works.github.io/avatar-live/**

한국어 · English · 日本語 · 简体中文

- Purchase: https://curiousbobby.booth.pm/items/8953441
- This repository contains only the website. AVATAR LIVE itself is proprietary software.

## Build

```
uv run --no-project --with markdown --with pillow python build.py            # docs/, stops when a picture is missing
uv run --no-project --with markdown --with pillow python build.py --preview  # .local/site at http://127.0.0.1:8151, missing pictures are numbered blanks
```

| Source | Page |
|---|---|
| `content/<lang>/home.json` | the homepage |
| `content/guide.json` | the guide's groups and the order of its pages |
| `content/<lang>/<page>.md` | the guide, the updates, the terms |
| `content/<lang>/redirects.json` | old addresses and old anchors, and what opens for them now |
| `sitebuild/common.py` | the words of the frame (menus, search, footer) in four languages |
| `assets/home/`, `assets/guide/` | pictures and films of the homepage and the guide |

`sitebuild/` holds the builder: `frame.py` (head, bar, footer, small pages), `home.py`, `guide.py`. The looks are `assets/site.css`
(every page), `home.css` and `docs.css`. GitHub Pages serves `main:/docs`.

A picture is `name.webp`, or `name-<lang>.webp` where the app's screen is in that language; a film is `name.mp4` with `name.av1.mp4`
and its still `name.webp`. `tools/import_media.py` makes all of them from the originals. App screens must be captured in each language.

## The homepage before the guide

```
python tools/home_first.py                   # after build.py: the public site (origin/main) with only its four homepages exchanged, in .local/home-first/docs
uv run --no-project --with pillow python tools/scene_sheet.py sheet.jpg   # after a preview build: every scene of the homepage on one sheet, to judge them as a row
```

It stops when any other public file would change. While 5.1 is not out, photo and video editing say "Coming soon" (`CHAPTERS` in `sitebuild/home.py`).

## Checks

```
python check_site.py                  # links, anchors, files, the four languages, and that every public address still opens
uv run --no-project --with playwright python tools/verify_site.py http://127.0.0.1:8151   # every page in a browser at three widths
```

`make_og.py` redraws the share images from the homepage's title and first picture, in the site's own type (needs playwright).
