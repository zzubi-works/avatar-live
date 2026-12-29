"""The user guide and the text pages (updates, terms): Markdown with the few additions of README.md, "Writing the guide"."""
import html
import json
import os
import re

import markdown

from .common import CONTENT, ICON, LANGS, LEGAL, T, app_icon, asset_version, esc, has, img, phrases, pick, size_of, slug, video

LINE_ICONS = {"Help": '<circle cx="12" cy="12" r="8.8"/><path d="M9.4 9.5a2.7 2.7 0 1 1 3.8 2.5c-.8.4-1.2.9-1.2 1.8v.4M12 16.9v.1"/>',
              "License": '<path d="M7 3.5h7l4 4v13H7zM14 3.5v4h4M10 12h5M10 15.5h5"/>'}
BADGES = {"pro": "pro", "basic": "basic", "beta": "beta", "addon": "addon", "dlc": "dlc"}
CALLOUTS = {"💡": "tip", "🔒": "privacy", "⚠️": "warn", "⚠": "warn", "ℹ️": "note", "ℹ": "note"}
SEARCH_VERSION = "1"  # build.py sets it: a hash of the texts, so that a changed guide is searched and not the one a browser kept
missing = set()  # pictures the text asks for that are not there yet
LEAVE_OUT = False  # build.py --without-missing: their place is left out, not drawn


def icon(name, size, cls="appicon"):
    if name in LINE_ICONS:
        return '<span class="%s lineicon" style="width:%dpx;height:%dpx"><svg class="i" viewBox="0 0 24 24" aria-hidden="true">%s</svg></span>' % (cls, size, size, LINE_ICONS[name])
    return app_icon(name, size, cls)


def badge(kind, lang):
    return '<span class="badge badge-%s">%s</span>' % (kind, esc(T[lang][kind]))


# ------------------------------------------------------------------ files ----

def contents():
    with open(os.path.join(CONTENT, "guide.json"), encoding="utf-8") as f:
        return json.load(f)["groups"]


class Page:
    def __init__(self, lang, name):
        self.lang, self.name = lang, name
        with open(os.path.join(CONTENT, lang, name + ".md"), encoding="utf-8") as f:
            text = f.read().replace("\r\n", "\n").lstrip("\ufeff")
        self.meta = {}
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if m:
            self.meta = dict((k.strip(), v.strip()) for k, v in (line.split(":", 1) for line in m.group(1).split("\n") if ":" in line))
            text = text[m.end():]
        m = re.search(r"^# (.+)$", text, re.M)
        self.title = re.sub(r"^\d+\.\s*", "", m.group(1).strip()) if m else name
        self.text = text[m.end():].strip() if m else text
        self.related = [x.strip() for x in self.meta.get("related", "").split(",") if x.strip()]


def pages(lang):
    """Every text page of a language, by name."""
    return {f[:-3]: Page(lang, f[:-3]) for f in sorted(os.listdir(os.path.join(CONTENT, lang))) if f.endswith(".md")}


# --------------------------------------------------------------- Markdown ----

def outside_code(text, change):
    """change() on the parts that are not code (fences and `spans`)."""
    out = []
    for i, part in enumerate(re.split(r"(^```.*?^```[^\n]*$|^    ```.*?^    ```[^\n]*$|`[^`\n]+`)", text, flags=re.M | re.S)):
        out.append(part if i % 2 else change(part))
    return "".join(out)


def inline(text, lang):
    text = re.sub(r"\[\[([^\]\n]+)\]\]", lambda m: "".join(('<span class="plus">+</span>' if i else "") + "<kbd>%s</kbd>" % esc(k) for i, k in enumerate(re.split(r"(?<=.)\+", m.group(1)))), text)
    text = re.sub(r"\{icon:(\w+)\}", lambda m: icon(m.group(1), 20, "appicon in-text"), text)
    text = re.sub(r"\{(pro|basic|beta|addon|dlc)\}", lambda m: badge(m.group(1), lang), text)
    text = re.sub(r"\]\(([\w\-]+)\.md(#[^)]*)?\)", lambda m: "](" + m.group(1) + ".html" + (m.group(2) or "") + ")", text)
    return re.sub(r"\[([^\]\n]+)\]\(([^)\n]+)\)\{button\}", r'<a class="button" href="\2">\1</a>', text)


def parts_block(m, lang):
    """::: parts img/name.png "alt" — a picture whose places are pointed at by numbers, and the list of them."""
    src, alt = m.group(1), m.group(2) or ""
    dots, rows = [], []
    for i, line in enumerate(x for x in m.group(3).strip().split("\n") if x.strip()):
        at, name, what = [c.strip() for c in line.split("|", 2)]
        x, y = at.split(",")
        dots.append('<span class="dot" style="left:%s%%;top:%s%%">%d</span>' % (x.strip(), y.strip(), i + 1))
        rows.append("<li><b>%s</b><span>%s</span></li>" % (inline(esc(name), lang), inline(esc(what), lang)))
    pic = picture(src, alt, lang)
    if not pic:
        return '\n\n<div class="parts"><ol class="parts-list">%s</ol></div>\n\n' % "".join(rows)
    return '\n\n<div class="parts"><div class="parts-pic">%s%s</div><ol class="parts-list">%s</ol></div>\n\n' % (pic, "".join(dots), "".join(rows))


def find(src, lang, page):
    """A picture of the text: assets/guide/ (a name of the filming list), or assets/shots/ (the pictures from before)."""
    m = re.match(r"(img|video)/(common/)?([\w\-]+)\.(png|mp4)$", src)
    if not m:
        raise SystemExit("%s/%s: bad picture address %s" % (lang, page, src))
    if m.group(1) == "video":
        return "video", pick("guide", m.group(3), lang, ".mp4")
    old = "shots/%s/%s.webp" % ("common" if m.group(2) else lang, m.group(3))
    return "img", pick("guide", m.group(3), lang, ".webp") or (old if has(old) else None)


def picture(src, alt, lang, page=""):
    src, _, hint = src.partition("#")
    kind, rel = find(src, lang, page)
    if not rel:
        missing.add((lang, page, src))
        if LEAVE_OUT:
            return ""
        w, h = (hint.split("x") + ["9"])[:2] if re.match(r"\d+x\d+$", hint) else ("16", "9")
        return '<span class="blank" style="aspect-ratio:%s/%s"><b>%s</b><small>%s</small></span>' % (w, h, esc(os.path.basename(src).split(".")[0].upper()), esc(alt))
    if kind == "video":
        return video(rel[:-4], alt, lang)
    w, _ = size_of(rel)
    full = "../assets/%s?v=%s" % (rel, asset_version(rel))
    return '<a class="zoom" href="%s" aria-label="%s: %s">%s</a>' % (full, esc(T[lang]["zoom"]), esc(alt), img(rel, alt, "(max-width: 780px) 92vw, 740px"))


def shape(src, lang, page):
    src, _, hint = src.partition("#")
    _, rel = find(src, lang, page)
    if rel:
        w, h = size_of(rel if rel.endswith(".webp") else rel[:-4] + ".webp")
    else:
        w, h = [int(x) for x in hint.split("x")] if re.match(r"\d+x\d+$", hint) else (16, 9)
    return ("tall" if h > w * 1.15 else "square" if h > w * 0.82 else "wide") + (" small" if hint == "small" else "")


def figures(body, lang, page):
    def one(tag):
        get = lambda k: html.unescape((re.search(r'%s="([^"]*)"' % k, tag) or [None, ""])[1])
        return get("src"), get("alt"), get("title")

    def block(m):
        tags = [one(t) for t in re.findall(r"<img [^>]*?/?>", m.group(1))]
        if LEAVE_OUT:
            for x in tags:
                picture(x[0], x[1], lang, page)  # counts it
            tags = [x for x in tags if find(x[0].partition("#")[0], lang, page)[1]]
            if not tags:
                return ""
        if len(tags) == 1:
            src, alt, title = tags[0]
            # The guide of before wrote every picture's words under it; a new one says so with a title.
            words = title or (alt if re.match(r"img/(common/)?guide-", src) else "")
            return '<figure class="fig %s">%s%s</figure>' % (shape(src, lang, page), picture(src, alt, lang, page), "<figcaption>%s</figcaption>" % esc(words) if words else "")
        return '<div class="pair">%s</div>' % "".join('<figure class="fig">%s<figcaption>%s</figcaption></figure>' % (picture(s, a, lang, page), esc(t or a)) for s, a, t in tags)
    return re.sub(r"<p>((?:\s*<img [^>]*?/?>\s*)+)</p>", block, body)


def table(m):
    t = m.group(0)
    heads = [re.sub(r"<[^>]+>", "", x) for x in re.findall(r"<th[^>]*>(.*?)</th>", t, re.S)]
    kind = "two" if len(heads) == 2 else "many"
    t = re.sub(r"<td([^>]*)>\s*✓\s*</td>", r'<td\1 class="yes">%s</td>' % ICON["check"], t)
    t = re.sub(r"<td([^>]*)>\s*[–—-]\s*</td>", r'<td\1 class="no">–</td>', t)
    if kind == "two" and not any(heads):
        t = re.sub(r"<thead>.*?</thead>", "", t, flags=re.S)
    if kind == "many":
        # On a phone a row stands as a card: its first cell on top, every other one behind the name of its column.
        def row(r):
            cells = iter(heads)
            return re.sub(r"<td", lambda _: '<td data-name="%s"' % esc(html.unescape(next(cells, ""))), r.group(0))
        t = re.sub(r"<tr>.*?</tr>", row, t, flags=re.S)
    return '<div class="table %s"%s>%s</div>' % (kind, ' tabindex="0"' if kind == "many" else "", t)


def render(page, kind, names, extra=None):
    """The page's HTML, its headings [(level, id, words)] and its plain sections for the search [(id, heading, words)]."""
    lang, name = page.lang, page.name
    text = page.text
    text = re.sub(r"^::: parts (\S+)(?: \"([^\"]*)\")?\n(.*?)^:::\s*$", lambda m: parts_block(m, lang), text, flags=re.M | re.S)
    text = outside_code(text, lambda t: inline(t, lang))
    text = re.sub(r"^(#{2,4}) (.+?)\s*\{#([\w\-]+)\}\s*$", r"\1 \2 @@\3@@", text, flags=re.M)
    if kind == "updates":
        text = re.sub(r"^(\s*- )\*\*(.+?)\*\*", r"\1<b>\2</b>", text, flags=re.M)
    text = text.replace("**", "")
    text = re.sub(r"^\{topics(?::(\w+))?\}\s*$", lambda m: "\n\n<div>@@topics:%s@@</div>\n\n" % (m.group(1) or ""), text, flags=re.M)
    body = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "md_in_html"]).convert(text)
    heads, seen = [], {}

    def heading(m):
        level, words = int(m.group(1)), m.group(2)
        own = re.search(r"\s*@@([\w\-]+)@@\s*$", words)
        words = words[:own.start()] if own else words
        s = own.group(1) if own else slug(html.unescape(words))
        if s in seen:
            seen[s] += 1
            s = "%s-%d" % (s, seen[s])
        else:
            seen[s] = 0
        plain = html.unescape(re.sub(r"<[^>]+>", "", words)).strip()
        heads.append((level, s, plain))
        return '<h%d id="%s">%s</h%d>' % (level, esc(s), words, level)
    body = re.sub(r"<h([2-5])>(.*?)</h\1>", heading, body)
    body = figures(body, lang, name)
    body = re.sub(r"<table>.*?</table>", table, body, flags=re.S)
    body = re.sub(r"<blockquote>\s*<p>(💡|🔒|⚠️|⚠|ℹ️|ℹ)\s*(.*?)</blockquote>", lambda m: '<div class="callout %s" role="note"><span class="callout-i" aria-label="%s">%s</span><div><p>%s</div></div>' % (
        CALLOUTS[m.group(1)], esc(T[lang][CALLOUTS[m.group(1)]]), ICON[CALLOUTS[m.group(1)]], m.group(2)), body, flags=re.S)
    if kind == "guide":
        body = re.sub(r"<ol>", '<ol class="steps">', body)
    body = re.sub(r"<pre>(.*?)</pre>", lambda m: '<div class="code"><pre>%s</pre><button class="copy" type="button" data-copy data-done="%s">%s</button></div>' % (
        m.group(1), esc(T[lang]["copied"]), esc(T[lang]["copy"])), body, flags=re.S)
    body = re.sub(r"<div>@@topics:(\w*)@@</div>", lambda m: topics(lang, names, m.group(1)), body)
    body = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" rel="noopener"', body)
    return body, heads, sections(body)


def sections(body):
    """What the search looks through: the words under every heading."""
    body = re.sub(r'<figcaption>.*?</figcaption>|<button.*?</button>|<span class="dot".*?</span>|<svg.*?</svg>', "", body, flags=re.S)
    out, at, title = [], "", ""
    for part in re.split(r'(<h[2-5] id="[^"]*">.*?</h[2-5]>)', body, flags=re.S):
        m = re.match(r'<h[2-5] id="([^"]*)">(.*?)</h[2-5]>', part, re.S)
        if m:
            at, title = html.unescape(m.group(1)), html.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip()
            out.append([at, title, ""])
            continue
        words = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", part))).strip()
        if not out:
            out.append(["", "", ""])
        out[-1][2] = words
    return [s for s in out if s[1] or s[2]]


def topics(lang, names, only=""):
    cards = []
    for g in contents():
        listed = [p for p in g["pages"] if p in names and not (not only and p == "01-getting-started")]
        if (only and g["id"] != only) or not listed:
            continue
        links = "".join('<li><a href="%s.html">%s</a></li>' % (p, esc(names[p].title)) for p in listed)
        cards.append('<section class="topic">%s<h2>%s</h2><ul>%s</ul></section>' % (icon(g["icon"], 48), esc(g["title"][lang]), links) if not only else '<ul class="topic-list">%s</ul>' % links)
    return "".join(cards) if only else '<div class="topics">%s</div>' % "".join(cards)


# ------------------------------------------------------------------ pages ----

def order(names):
    return [p for g in contents() for p in g["pages"] if p in names]


def toc(heads, lang, cls=""):
    items = [(lv, s, w) for lv, s, w in heads if lv in (2, 3)]
    if len(items) < 2:
        return ""
    return '<ul>%s</ul>' % "".join('<li%s><a href="#%s">%s</a></li>' % (' class="sub"' if lv == 3 else "", esc(s), esc(w)) for lv, s, w in items)


def side(lang, current, names):
    out = []
    for g in contents():
        listed = [p for p in g["pages"] if p in names]
        if not listed:
            continue
        here = current in listed
        out.append('<details class="side-group"%s><summary>%s<span>%s</span>%s</summary><ul>%s</ul></details>' % (
            " open" if here or len(names) < 24 else "", icon(g["icon"], 26), esc(g["title"][lang]), ICON["chev"],
            "".join('<li><a href="%s.html"%s>%s</a></li>' % (p, ' aria-current="page"' if p == current else "", esc(names[p].title)) for p in listed)))
    return "".join(out)


def guide_page(page, body, heads, names, updated):
    lang, t = page.lang, T[page.lang]
    group = next((g for g in contents() if page.name in g["pages"]), None)
    where = page.meta.get("where")
    seq = order(names)
    i = seq.index(page.name) if page.name in seq else -1
    before, after = (seq[i - 1] if i > 0 else None), (seq[i + 1] if 0 <= i < len(seq) - 1 else None)
    pager = '<nav class="pager" aria-label="%s">%s%s</nav>' % (
        esc(t["contents"]),
        '<a class="prev" href="%s.html"><small>%s</small><span>%s%s</span></a>' % (before, esc(t["prev"]), ICON["left"], esc(names[before].title)) if before else "<i></i>",
        '<a class="next" href="%s.html"><small>%s</small><span>%s%s</span></a>' % (after, esc(t["next"]), esc(names[after].title), ICON["right"]) if after else "<i></i>")
    related = "".join('<li><a href="%s.html">%s</a></li>' % (r, esc(names[r].title)) for r in page.related if r in names)
    tags = "".join(badge(k, lang) for k in ("pro", "beta", "addon") if (page.meta.get("edition") == k) or (k in ("beta", "addon") and page.meta.get(k) == "yes"))
    marks = icon(page.meta.get("icon") or (group["icon"] if group else "App"), 24)
    list_ = toc(heads, lang)
    return """<div class="guidebar"><div class="guidebar-in">
  <button class="guidebar-toc" type="button" aria-expanded="false" aria-controls="side" data-side-toggle>{list}<span>{contents}</span></button>
  <a class="guidebar-name" href="01-getting-started.html">{guide}</a>
  <button class="guidebar-search" type="button" data-search>{search}<span>{search_t}</span><kbd>Ctrl K</kbd></button>
</div></div>
<div class="guide">
  <aside class="side" id="side"><nav aria-label="{contents}">{side}</nav></aside>
  <div class="side-shade" data-side-close></div>
  <main id="main" class="page">
    <article class="text">
      <header class="page-head">{where}<h1 id="{top}">{title}{tags}</h1></header>
      {small_toc}{body}
    </article>
    {related}
    {pager}
    <p class="updated">{updated_t}: {updated}</p>
  </main>
  {toc}
</div>
<script type="application/json" id="find-words">{words}</script>""".format(words=json.dumps({"search": t["search"], "hint": t["search_hint"], "none": t["search_none"], "close": t["close"], "v": SEARCH_VERSION}, ensure_ascii=False).replace("</", "<\\/"), list=ICON["list"], contents=esc(t["contents"]), guide=esc(t["guide"]), search=ICON["search"], search_t=esc(t["search"]), side=side(lang, page.name, names),
                 where='<p class="where" title="%s">%s<span>%s</span></p>' % (esc(t["where"]), marks, esc(where).replace(" › ", '<i>›</i>')) if where else "",
                 title=esc(page.title), top=esc(slug(page.title)), tags='<span class="tags">%s</span>' % tags if tags else "",
                 small_toc='<details class="toc-small"><summary>%s%s</summary>%s</details>' % (esc(t["toc"]), ICON["chev"], list_) if list_ else "",
                 body=body, related='<nav class="related" aria-label="%s"><h2>%s</h2><ul>%s</ul></nav>' % (esc(t["related"]), esc(t["related"]), related) if related else "",
                 pager=pager, updated_t=esc(t["updated"]), updated=updated,
                 toc='<nav class="toc" aria-label="%s"><p>%s</p>%s</nav>' % (esc(t["toc"]), esc(t["toc"]), list_) if list_ else "")


def legal_page(page, body, names):
    """Terms, privacy, refunds, the seller: the four side by side in the bar under the site's, the text in one quiet column."""
    lang = page.lang
    tabs = "".join('<a href="%s.html"%s>%s</a>' % (p, ' aria-current="page"' if p == page.name else "", esc(names[p].title)) for p in LEGAL if p in names)
    # The date a text begins with stands under its title.
    date = ""
    m = re.match(r"\s*<p>([^<]{4,40}\d{4}[^<]{0,60})</p>", body)
    if m:
        date, body = '<p class="legal-date">%s</p>' % re.sub(r"\s*([(（].*[)）])$", r' <span class="ph">\1</span>', m.group(1)), body[m.end():]
    return """<div class="guidebar legalbar"><div class="guidebar-in"><span class="guidebar-name">{name}</span><nav class="tabs" aria-label="{name}">{tabs}</nav>
<details class="tabs-small"><summary>{name}{chev}</summary><nav aria-label="{name}">{tabs}</nav></details></div></div>
<main id="main" class="legal"><header class="legal-head"><h1 id="{top}">{title}</h1>{date}</header><article class="text">{body}</article></main>""".format(
        name=esc(T[lang]["legal"]), chev=ICON["chev"], tabs=tabs, title=esc(page.title), top=esc(slug(page.title)), date=date, body=body)


def updates_page(page, body, heads):
    lang, t = page.lang, T[page.lang]
    m = re.match(r"\s*<p>(.*?)</p>", body, re.S)
    lead, body = (m.group(1), body[m.end():]) if m else ("", body)

    def version(m):
        # "2026/12/26 — v5.0.2": the version is the heading, the date stands under it. The id stays, old links name it.
        date, _, number = m.group(2).partition(" — ")
        return '<h2 id="%s">%s</h2><p class="version-date">%s</p>' % (m.group(1), number, date) if number else m.group(0)
    body = re.sub(r'<h2 id="([^"]*)">(.*?)</h2>', version, body)
    # The newest great version is open; each one before it is folded, with its own versions named at its top. docs.js opens the fold an address leads into.
    parts = re.split(r'(?=<h2 id="[^"]*">)', body)
    groups, items = [], []
    for part in parts[1:]:
        s, words = re.match(r'<h2 id="([^"]*)">(.*?)</h2>', part).groups()
        date = re.search(r'<p class="version-date">(.*?)</p>', part)
        great = re.match(r"v?(\d+)", words)
        great = great.group(1) if great else groups[-1][0]
        if not groups or groups[-1][0] != great:
            groups.append((great, []))
        groups[-1][1].append((s, words, date.group(1) if date else "", part))
    out = [parts[0]] + [p for *_, p in groups[0][1]]
    items = ['<li><a href="#%s">%s</a></li>' % (s, w) for s, w, *_ in groups[0][1]]
    for great, versions in groups[1:]:
        name, dates = t["version"] % great, [d for _, _, d, _ in versions if d]
        out.append('<details class="old" id="version-%s"><summary><span class="old-name">%s</span><small>%s – %s</small></summary><p class="old-list">%s</p>%s</details>' % (
            great, esc(name), dates[-1], dates[0], "".join('<a href="#%s">%s</a>' % (s, w) for s, w, *_ in versions), "".join(p for *_, p in versions)))
        items.append('<li><a href="#version-%s">%s</a></li>' % (great, esc(name)))
    body, items = "".join(out), "".join(items)
    if lang == "zh":
        lead = phrases(lead)
    return """<main id="main" class="updates"><header class="updates-head"><h1 id="{top}">{title}</h1><p class="lead">{lead}</p></header>
<div class="updates-in"><article class="text"><details class="toc-small"><summary>{toc}</summary><ul>{items}</ul></details>{body}</article><nav class="toc" aria-label="{toc}"><p>{toc}</p><ul>{items}</ul></nav></div></main>""".format(
        title=esc(page.title), top=esc(slug(page.title)), lead=lead, body=body, toc=esc(t["toc"]), items=items)


def search_index(lang, names, found):
    """One file a language, fetched when the search is first opened: [[page, title, icon, where, keywords, [[id, heading, words], ...]], ...]"""
    icons = {p: g["icon"] for g in contents() for p in g["pages"]}
    rows = [[p, names[p].title, names[p].meta.get("icon") or icons[p], names[p].meta.get("where", ""), names[p].meta.get("keywords", ""), found[p]] for p in order(names)]
    return json.dumps(rows, ensure_ascii=False, separators=(",", ":"))


def moved_anchors(target):
    """{old anchor: address} of redirects.json's entry."""
    def address(spec):
        name, _, anchor = spec.partition("#")
        return name + ".html" + ("#" + anchor if anchor else "")
    return (address(target["to"]) if target.get("to") else None), {old: address(new) for old, new in target.get("anchors", {}).items()}
