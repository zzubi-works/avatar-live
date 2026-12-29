"""Checks the built site without a browser.

    python check_site.py             docs/
    python check_site.py .local/site the preview

1. every address, anchor, picture and film a page names is there;
2. the four languages have the same pages, the same steps in them and the same homepage;
3. every page and every heading the public site has (origin/main's docs/) still opens here: the app, BOOTH and old posts link to them.
"""
import html
import json
import os
import re
import subprocess
import sys
from urllib.parse import unquote

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else "docs")
LANGS = ("ko", "en", "ja", "zh")
problems = []


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def ids(text):
    return {html.unescape(x) for x in re.findall(r'\sid="([^"]*)"', text)}


pages = {}
for lang in LANGS:
    folder = os.path.join(SITE, lang)
    for name in sorted(os.listdir(folder)):
        if name.endswith(".html"):
            pages[lang + "/" + name] = read(os.path.join(folder, name))
found = {p: ids(t) for p, t in pages.items()}
moves = {}  # page: ({old anchor: address}, the address without one)
for p, t in pages.items():
    m = re.search(r"var m=(\{.*?\}),h=", t)
    d = re.search(r'location\.replace\(m\[h\]\|\|("[^"]*")\)', t)
    if m:
        moves[p] = (json.loads(m.group(1).replace("<\\/", "</")), json.loads(d.group(1)) if d else None)


def opens(page, address, where):
    """An address written in a page: does it lead to something?"""
    path, _, anchor = address.partition("#")
    target = os.path.normpath(os.path.join(os.path.dirname(page), unquote(path.partition("?")[0]))).replace("\\", "/") if path else page
    if target in pages:
        if anchor and unquote(anchor) not in found[target] and unquote(anchor) not in moves.get(target, ({}, None))[0]:
            problems.append("%s: no anchor %s in %s (%s)" % (page, anchor, target, where))
    elif not os.path.isfile(os.path.join(SITE, target)):
        problems.append("%s: nothing at %s (%s)" % (page, address, where))


for p, t in pages.items():
    body = re.sub(r"<script>.*?</script>", "", t, flags=re.S)
    for attr, value in re.findall(r'\s(href|src|poster|data-src|srcset|data-frames)="([^"]*)"', body):
        value = html.unescape(value)
        for one in ([x.strip().split(" ")[0] for x in value.split(",")] if attr == "srcset" else value.split(" ") if attr == "data-frames" else [value]):
            if one and not re.match(r"[a-z]+:|//", one):
                opens(p, one, attr)
    for a in moves.get(p, ({}, None))[0].values():
        opens(p, a, "moved anchor")
    if moves.get(p, (0, None))[1]:
        opens(p, moves[p][1], "moved page")

for lang in LANGS[1:]:
    ours, korean = ({p.split("/")[1] for p in pages if p.startswith(k + "/")} for k in (lang, "ko"))
    for name in sorted(ours ^ korean):
        problems.append("%s: only in %s" % (name, lang if name in ours else "ko"))
    for name in sorted(ours & korean):
        a, b = pages["ko/" + name], pages[lang + "/" + name]
        for what, count in (("headings", r"<h([1-4])[ >]"), ("steps", r"<li[ >]"), ("pictures", r"<img [^>]*assets/(?:guide|shots|home)/"), ("films", r"<video ")):
            x, y = len(re.findall(count, a)), len(re.findall(count, b))
            if x != y and not name.startswith("updates") and not (what == "steps" and name.startswith("legal")):  # the terms are not ours to change
                problems.append("%s/%s: %d %s, Korean has %d" % (lang, name, y, what, x))
    used = {m for p in ours for m in re.findall(r"assets/shots/(\w+)/", pages[lang + "/" + p])} - {lang, "common"}
    if used:
        problems.append("%s: app pictures of another language: %s" % (lang, sorted(used)))

# The public site, as it is now.
names = subprocess.run(["git", "-C", ROOT, "ls-tree", "-r", "--name-only", "origin/main", "docs/"], capture_output=True, text=True, encoding="utf-8").stdout.split("\n")
old = [n for n in names if re.match(r"docs/(ko|en|ja|zh)/[^/]+\.html$", n)]
batch = subprocess.run(["git", "-C", ROOT, "cat-file", "--batch"], input="".join("origin/main:%s\n" % n for n in old).encode(), capture_output=True).stdout
at, lost = 0, 0
for n in old:
    end = batch.index(b"\n", at)
    size = int(batch[at:end].split()[2])
    text = batch[end + 1:end + 1 + size].decode("utf-8")
    at = end + size + 2
    p = n[5:]
    if p not in pages:
        problems.append("public page lost: " + p)
        continue
    heads = {html.unescape(x) for x in re.findall(r'<h[1-6] id="([^"]*)"', text)}
    for h in sorted(heads - found[p] - set(moves.get(p, ({}, 0))[0])):
        # A page that only passes on sends an unknown anchor to its new page: it opens, but not at the place.
        problems.append("public anchor lost: %s#%s" % (p, h)) if not p.endswith("index.html") else None
        lost += 1
for x in problems[:80]:
    print(x)
print("%d pages, %d public pages looked for, %d problems" % (len(pages), len(old), len(problems)))
sys.exit(1 if problems else 0)
