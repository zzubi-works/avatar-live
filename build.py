"""Builds the Avatar Live website into docs/ (GitHub Pages serves main:/docs).

    uv run --no-project --with markdown --with pillow python build.py              docs/, fails when a picture is missing (--without-missing leaves the guide's out)
    uv run --no-project --with markdown --with pillow python build.py --preview    .local/site and a server for it; missing pictures are numbered blanks

content/guide.json            the guide's groups and the order of its pages
content/<lang>/home.json      -> <lang>/index.html          (the homepage)
content/<lang>/<page>.md      -> <lang>/<page>.html         (the guide, the updates, the terms)
content/<lang>/redirects.json -> <lang>/<old page>.html     (old addresses, and old anchors of pages that are still there)
assets/                       -> assets/
"""
import argparse
import functools
import hashlib
import http.server
import json
import os
import re
import shutil
import sys

from sitebuild import guide, home
from sitebuild.common import ASSETS, BASE, BASE_PATH, LANGS, LEGAL, ROOT, T, UPDATES, load, write
from sitebuild.frame import footer, head, header, missing_page, moved_page, root_page

# The day the texts were last changed: under a guide page, and in the sitemap.
UPDATED = "2026-12-31"
UNUSED = shutil.ignore_patterns("H-24-[2-9]-*")  # in assets/ but on no page: they do not go out with the site
ONLY = [x for x in os.environ.get("SITE_LANGS", "").split(",") if x]  # a preview of some languages


def shell(lang, page, title, desc, body, titles, pages_of, crumbs, extra="", cls="doc"):
    langs = [k for k in LANGS if page in pages_of[k]]
    return "%s\n<body class=\"%s\">\n%s\n%s\n%s\n</body>\n</html>\n" % (
        head(lang, page, title, desc, ["site.css", "docs.css"], ["site.js", "docs.js"], langs, extra=extra), cls,
        header(lang, page, pages_of), body, footer(lang, page, titles, pages_of, crumbs))


def describe(body, title):
    m = re.search(r"<p>(.*?)</p>", body, re.S)
    words = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", m.group(1))).strip() if m else title
    return words[:150] + "…" if len(words) > 150 else words


def build(out, preview):
    if os.path.isdir(out):
        for name in os.listdir(out):  # the folder itself stays: another program may be holding it
            path = os.path.join(out, name)
            shutil.rmtree(path) if os.path.isdir(path) else os.remove(path)
    shutil.copytree(ASSETS, os.path.join(out, "assets"), ignore=UNUSED)
    texts = {lang: guide.pages(lang) for lang in LANGS}
    moved = {lang: {old: guide.moved_anchors(t) for old, t in load(lang, "redirects.json").items()} for lang in LANGS}
    pages_of = {lang: {"index.html"} | {n + ".html" for n in texts[lang]} for lang in LANGS}
    guide.SEARCH_VERSION = hashlib.sha256("".join(p.title + str(p.meta) + p.text for l in LANGS for p in texts[l].values()).encode()).hexdigest()[:10]
    groups = {p: g for g in guide.contents() for p in g["pages"]}
    addresses = []
    for lang in ONLY or LANGS:
        names, t, folder = texts[lang], T[lang], os.path.join(out, lang)
        titles = {n: p.title for n, p in names.items()}
        write(os.path.join(folder, "index.html"), home.page(lang, titles, pages_of))
        addresses.append("%s/index.html" % lang)
        found = {}
        for name, page in names.items():
            kind = "legal" if name in LEGAL else "updates" if name in UPDATES else "guide"
            if kind == "guide" and name not in groups:
                raise SystemExit("content/guide.json does not list %s" % name)
            body, heads, found[name] = guide.render(page, kind, names)
            desc = describe(body, page.title)
            if kind == "legal":
                body, crumbs = guide.legal_page(page, body, names), [(None, t["legal"]), (None, page.title)]
            elif kind == "updates":
                body, crumbs = guide.updates_page(page, body, heads), [(None, page.title)]
            else:
                body = guide.guide_page(page, body, heads, names, UPDATED)
                crumbs = [("01-getting-started.html", t["f_guide"])] + ([] if name == "01-getting-started" else [(None, groups[name]["title"][lang]), (None, page.title)])
            # Anchors that moved away from a page that is still there.
            anchors = moved[lang].get(name, (None, {}))[1]
            extra = '\n<script>(function(){var m=%s,h="";try{h=decodeURIComponent(location.hash.slice(1))}catch(e){}if(m[h])location.replace(m[h])})()</script>' % json.dumps(
                anchors, ensure_ascii=False).replace("</", "<\\/") if anchors else ""
            title = "%s — %s" % (page.title, t["guide"] if kind == "guide" else "Avatar Live")
            write(os.path.join(folder, name + ".html"), shell(lang, name + ".html", title, desc, body, titles, pages_of, crumbs, extra, "doc p-" + kind))
            addresses.append("%s/%s.html" % (lang, name))
        write(os.path.join(folder, "search.json"), guide.search_index(lang, {n: p for n, p in names.items() if n in groups}, found))
        for old, (to, anchors) in moved[lang].items():
            if old in names:
                continue
            if not to:
                raise SystemExit("%s/redirects.json: %s has no page and no \"to\"" % (lang, old))
            write(os.path.join(folder, old + ".html"), moved_page(lang, to, anchors, titles[to.partition(".html")[0]]))
    write(os.path.join(out, "index.html"), root_page())
    write(os.path.join(out, "404.html"), missing_page("" if preview else BASE_PATH, {k: {n: p.title for n, p in texts[k].items()} for k in LANGS}, pages_of, guide.SEARCH_VERSION))
    write(os.path.join(out, "sitemap.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n' %
          "".join("<url><loc>%s/%s</loc><lastmod>%s</lastmod></url>\n" % (BASE, a, UPDATED) for a in addresses))
    write(os.path.join(out, "robots.txt"), "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % BASE)
    write(os.path.join(out, ".nojekyll"), "")
    if home.waiting:
        print("  the homepage goes without, until they are filmed: %s" % " ".join(sorted(home.waiting)))
    for lang, page, src in sorted(guide.missing):
        print("  no picture yet: %s/%s %s" % (lang, page, src))
    print("built %d pages into %s, %d pictures missing" % (len(addresses), os.path.relpath(out, ROOT), len(guide.missing)))
    return not guide.missing


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send_error(self, code, message=None, explain=None):
        page = os.path.join(self.directory, "404.html")
        if code == 404 and os.path.isfile(page):
            with open(page, "rb") as f:
                data = f.read()
            self.send_response(404)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
        else:
            super().send_error(code, message, explain)


class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 128  # several browsers at once; with the usual 5 a page loses its styles


def serve(folder, port):
    Server(("127.0.0.1", port), functools.partial(Quiet, directory=folder)).serve_forever()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--preview", action="store_true", help="build into .local/site and serve it")
    parser.add_argument("--build-only", action="store_true", help="with --preview: do not serve")
    parser.add_argument("--without-missing", action="store_true", help="leave out the guide's pictures that are not there yet, and count that as whole")
    parser.add_argument("--serve", action="store_true", help="only serve the last preview")
    parser.add_argument("--port", type=int, default=8151)
    args = parser.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    out = os.path.join(ROOT, ".local", "site") if args.preview else os.path.join(ROOT, "docs")
    if args.serve:
        return serve(os.path.join(ROOT, ".local", "site"), args.port)
    guide.LEAVE_OUT = args.without_missing
    whole = build(out, args.preview) or args.without_missing
    if args.preview and not args.build_only:
        print("http://127.0.0.1:%d/ko/index.html" % args.port)
        serve(out, args.port)
    if not whole and not args.preview:
        sys.exit("pictures are missing: docs/ is not ready")


if __name__ == "__main__":
    main()
