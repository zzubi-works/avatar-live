"""The homepage: content/<lang>/home.json over the pictures and films of assets/home/ (tools/import_media.py makes them from the filming list)."""
import os
import re

from .common import BOOTH, ICON, T, app_icon, asset_version, esc, has, img, load, phrases, pick, rich, video
from .frame import footer, head, header

SHOP = "https://curiousbobby.booth.pm/"
# The chapters in the owner's order: the app's menu icon, and what the edition marks say.
CHAPTERS = [("convert", "App", ()), ("outfit", "Avatar", ("pro", "beta")), ("tracking", "Input", ()), ("output", "Output", ()), ("light", "Lights", ("some_pro",)),
            ("react", "Broadcast", ("pro",)), ("photo", "PhotoEditor", ("pro", "soon")), ("motion", "Sequencer", ("pro",)), ("video", "VideoEditor", ("pro", "soon")), ("ai", "Settings", ())]
waiting = set()  # scenes of the filming list that are not there yet: their place is left out of the page, not drawn empty
BLANKS = os.environ.get("SITE_BLANKS") == "1"  # a preview that shows those places with their numbers


def words(text):
    """rich(), and [^3] as the small number that leads to the footnote."""
    return re.sub(r"\[\^(\d+)\]", r'<sup><a href="#note-\1">\1</a></sup>', rich(text))


def lines(title):
    """A large title: each part is a line of its own, and a line that is too long breaks between its sentences and phrases, never inside one.
    In the texts U+200B lets a long phrase break there too, and U+2060 after a comma keeps the two sides together."""
    return "<br>".join("<span>%s</span>" % "".join("<i>%s</i>" % esc(u) for u in re.findall(r".+?(?:\u200b|[.?!。？！、，*]+[”」’\"]?(?!\u2060)\s*|$)", x) if u) for x in title)


def marks(kinds, lang):
    return "".join('<span class="mark mark-%s">%s</span>' % (k, esc(T[lang][k])) for k in kinds)


class Page:
    def __init__(self, lang):
        self.lang, self.t = lang, load(lang, "home.json")

    def there(self, *names):
        return all(pick("home", n, self.lang, ".webp") for n in names)

    def blank(self, name, alt, ratio="16/9"):
        waiting.add(name)
        if not BLANKS:
            return ""
        return '<span class="blank" style="aspect-ratio:%s"><b>%s</b><small>%s</small></span>' % (ratio, esc(name), esc(alt))

    def pic(self, name, alt, sizes="(max-width: 1100px) 92vw, 1260px", cls="", ratio="16/9", eager=False):
        rel = pick("home", name, self.lang, ".webp")
        return img(rel, alt, sizes, cls, eager) if rel else self.blank(name, alt, ratio)

    def film(self, name, alt, cls="", ratio="16/9", eager=False):
        rel = pick("home", name, self.lang, ".mp4")
        if rel:
            return video(rel[:-4], alt, self.lang, cls, eager)
        return self.pic(name, alt, cls=cls, ratio=ratio, eager=eager)

    def compare(self, a, b, c):
        """Two pictures of the same moment, one over the other; the line between them is a slider."""
        return ('<div class="compare" data-compare style="--at:50%%">%s<div class="compare-top">%s</div><span class="tag tag-a">%s</span><span class="tag tag-b">%s</span>'
                '<input type="range" min="0" max="100" value="50" aria-label="%s"><i class="compare-line" aria-hidden="true"></i></div>') % (
            self.pic(b, c["alt"]), self.pic(a, ""), esc(c["before"]), esc(c["after"]), esc(c["slide"]))

    def box(self, kind, inside):
        return '<div class="%s">%s</div>' % (kind, inside) if inside else ""

    def tiles(self, items, tall=False):
        """Films beside each other, [(name, alt, words under the picture's corner)]; one button stops them together."""
        shown = [(self.film(n, alt, ratio="4/5" if tall else "16/9"), words_) for n, alt, words_ in items]
        shown = ['<figure class="tile">%s%s</figure>' % (f, "<figcaption>%s</figcaption>" % esc(w) if w else "") for f, w in shown if f]
        return '<div class="tiles %s%s" data-one-button>%s</div>' % (("one", "two", "three")[len(shown) - 1], " tall" if tall else "", "".join(shown)) if shown else ""

    # ------------------------------------------------------- the visuals ----

    def convert(self, c):
        faces = "".join('<div class="face">%s</div>' % self.film("face-%d" % (i + 1), a, ratio="4/5") for i, a in enumerate(c["alts"]))
        both = self.compare("H-02-a", "H-02-b", dict(c, alt=c["alts"][0])) if self.there("H-02-a", "H-02-b") else ""
        return both + '<div class="faces" data-one-button>%s</div>' % faces

    def outfit(self, c):
        if not self.there("H-27-1", "H-27-2"):
            waiting.update(("H-27-1", "H-27-2"))
            return self.tiles([("H-27", c["alt"], ""), ("H-28", c["alt_colour"], "")])
        colours = [n for n in ("H-28-%d" % i for i in range(1, 7)) if self.there(n)]
        looks = "".join('<div class="look-%d"%s>%s</div>' % (i, ' data-on' if i == 0 else "", self.pic(n, c["alt"] if i < 2 else "")) for i, n in enumerate(["H-27-1", "H-27-2"] + colours))
        dots = "".join('<button type="button" data-look="%d" aria-label="%s: %s"%s style="--h:%d"></button>' % (
            i + 1, esc(c["wheel"]), esc(c["colours"][i]), ' class="own" aria-pressed="true"' if i == 0 else ' aria-pressed="false"', (i - 1) * 60) for i in range(len(colours) + 1)) if colours else ""
        return ('<div class="dress" data-dress>%s<span class="file" aria-hidden="true">%s<b>%s</b></span><div class="dress-tools"><div class="dots">%s</div>'
                '<button class="pill" type="button" data-again>%s</button></div></div>') % (looks, app_icon("Avatar", 40), esc(c["file"]), dots, esc(c["again"]))

    def tracking(self, c):
        return self.box("wide", self.film("H-05", c["alt"])) + self.tiles([(n, alt, name) for n, (name, alt) in zip(("H-07", "H-08", "H-06"), c["tiles"])], tall=True)

    def output(self, c):
        over = self.pic("H-10-b", "", "60vw")
        if not self.there("H-10-a"):
            waiting.add("H-10-a")
            return ""
        return '<div class="wide game">%s%s<span class="toast">%s%s</span></div>' % (self.film("H-10-a", c["alt"]), self.box("over", over), ICON["check"], esc(c["saved"]))

    def light(self, c):
        ring, frames = "", ["H-11-%02d" % i for i in range(36)]
        if self.there(*frames):
            srcs = " ".join("../assets/%s?v=%s" % (r, asset_version(r)) for r in (pick("home", f, self.lang, ".webp") for f in frames))
            ring = ('<div class="lamp" data-lamp data-frames="%s">%s<div class="map"><p>%s</p><div class="map-in" role="slider" tabindex="0" aria-label="%s" aria-valuemin="0" aria-valuemax="350" aria-valuenow="40">'
                    '<i class="map-you"></i><i class="map-cam"></i><i class="map-beam"></i><i class="map-light"></i></div><small>%s</small></div></div>') % (
                srcs, self.pic("H-11-04", c["alt"]), esc(c["map"]), esc(c["map"]), esc(c["drag"]))
        else:
            waiting.add("H-11")
        return ring + self.box("wide", self.film("H-12", c["film"]))

    def react(self, c):
        two = [(n, alt, name) for n, (name, alt) in zip(("H-17", "H-18"), c["tiles"])]
        small = self.tiles(two) if self.there("H-17", "H-18") else "".join(self.box("wide", self.film(n, alt)) for n, alt, _ in two)
        return self.box("wide", self.film("H-16", c["alt"])) + small + '<p class="platforms">%s</p>' % " ".join("<span>%s</span>" % esc(x) for x in c["platforms"].replace(" · ", " · \n").split("\n"))

    def photo(self, c):
        both = self.compare("H-24-a", "H-24-b", c) if self.there("H-24-a", "H-24-b") else self.blank("H-24", c["alt"])
        return both + self.box("screen", self.pic("H-23", c["screen"]))

    def motion(self, c):
        return self.box("screen", self.pic("H-20", c["screen"])) + self.tiles([("H-21-a", c["alt"], c["before"]), ("H-21-b", c["alt"], c["after"])])

    def video(self, c):
        return self.box("screen", self.pic("H-26", c["screen"]))

    def ai(self, c):
        return ('<div class="wide ask" data-ask>%s<div class="ask-after">%s</div><p class="ask-words">%s</p>%s'
                '<button class="pill" type="button" data-apply data-apply-text="%s" data-again-text="%s">%s</button></div>') % (
            self.pic("H-32-a", c["alt"]), self.pic("H-32-b", ""), esc(c["prompt"]), self.box("ask-sheet", self.pic("H-31", c["screen"], "420px", ratio="4/3")), esc(c["apply"]), esc(c["again"]), esc(c["apply"]))

    # ------------------------------------------------------ the sections ----

    def chapter(self, key, icon, kinds):
        c = self.t["chapters"][key]
        show = getattr(self, key)(c)
        return ('<section class="ch ch-%s" id="%s"><header class="ch-head">%s<p class="label">%s%s</p><h2>%s</h2><p class="body">%s</p></header>%s</section>') % (
            key, key, app_icon(icon, 64), esc(c["label"]), marks(kinds, self.lang), lines(c["title"]), words(c["body"]), self.box("ch-show", show))

    def dlc(self):
        d = self.t["dlc"]
        cards = []
        for c in d["cards"]:
            if c["id"] == "deco":
                show = self.film("dlc-deco", c["alt"])
            else:
                names = [n for n in ("dlc-%s-%d" % (c["id"], i) for i in range(1, 9)) if self.there(n)]
                show = "".join('<div%s>%s</div>' % (" data-on" if i == 0 else "", self.pic(n, c["alt"] if i == 0 else "", "(max-width: 833px) 92vw, 620px")) for i, n in enumerate(names))
                show = '<div class="turn" data-turn>%s</div>' % show
            cards.append('<article class="dlc-card"><div class="dlc-show">%s</div><div class="dlc-text"><p class="label">%s%s</p><h3>%s</h3><p>%s</p></div></article>' % (
                show, esc(c["name"]), marks(("dlc",), self.lang), esc(c["title"]), esc(c["body"])))
        return '<section class="dlc" id="dlc"><header class="ch-head"><h2>%s</h2><p class="body">%s</p><a class="more" href="%s">%s%s</a></header><div class="dlc-cards">%s</div></section>' % (
            lines([d["title"]]), esc(d["sub"]), SHOP, esc(d["more"]), ICON["right"], "".join(cards))

    def value(self):
        v = self.t["value"]
        rows = "".join("<li><span>%s</span><span>%s</span></li>" % (esc(a), esc(b)) for a, b in v["tools"])
        big, name, text = v["engines"]
        return ('<section class="value" id="value"><header class="ch-head"><h2>%s</h2><p class="body">%s</p></header><div class="value-in"><div class="value-list"><h3>%s</h3><ul>%s</ul>'
                '<p class="value-sum"><span>%s</span><s>%s</s></p></div><div class="value-side"><div class="value-engines"><b>%s</b><h3>%s</h3><p>%s</p></div>'
                '<div class="value-here"><h3>%s</h3><b>%s</b></div></div></div><p class="fine">%s</p></section>') % (
            lines(v["title"]), words(v["body"]), esc(v["apart"]), rows, esc(v["total"]), esc(v["sum"]), esc(big), esc(name), esc(text), esc(v["here"]), esc(v["price"]), esc(v["note"]))

    def editions(self):
        e = self.t["editions"]
        plans = "".join('<article class="plan%s"><h3>%s%s</h3><p class="price">%s</p><p class="for">%s</p><a class="button%s" href="%s">%s</a>%s</article>' % (
            " pro" if i else "", esc(p["name"]), '<span class="mark mark-pick">%s</span>' % esc(e["pick"]) if i else "", esc(p["price"]), esc(p["for"]), "" if i else " line", BOOTH, esc(p["cta"]),
            "<small>%s</small>" % esc(p["small"]) if p.get("small") else "") for i, p in enumerate(e["plans"]))

        def cell(x):
            return '<td class="yes">%s<span class="sr">✓</span></td>' % ICON["check"] if x == "✓" else '<td class="no">–</td>' if x == "–" else "<td>%s</td>" % esc(x)
        rows = "".join("<tr><th scope=\"row\">%s</th>%s%s</tr>" % (esc(a), cell(b), cell(c)) for a, b, c in e["rows"])
        return ('<section class="editions" id="editions"><header class="ch-head"><h2>%s</h2></header><div class="plans">%s</div><details class="versus"><summary>%s%s</summary>'
                '<table><thead><tr><td></td><th scope="col">Basic</th><th scope="col">Pro</th></tr></thead><tbody>%s</tbody></table></details><p class="fine">%s <a href="legal-refund.html">%s</a></p></section>') % (
            lines([e["title"]]), plans, esc(e["compare"]), ICON["chev"], rows, esc(e["note"]), esc(e["refund"]))

    def html(self, titles, pages_of):
        lang, t, h, c = self.lang, self.t, self.t["hero"], self.t["cta"]
        hero = ('<section class="hero" id="top"><div class="hero-show">%s</div><div class="hero-text"><p class="eyebrow">%s</p><h1>%s</h1><p class="sub">%s</p>'
                '<p class="hero-links"><a class="button white" href="%s">%s</a><a class="more" href="#features">%s%s</a></p></div></section>') % (
            self.film("H-01", h["alt"], eager=True), esc(h["eyebrow"]), lines(h["title"]), phrases(h["sub"]) if lang == "zh" else esc(h["sub"]), BOOTH, esc(h["primary"]), esc(h["secondary"]), ICON["chev"])
        faq = '<section class="faq" id="faq"><h2>%s</h2>%s</section>' % (esc(t["faq"]["title"]), "".join('<details><summary>%s%s</summary><p>%s</p></details>' % (esc(q), ICON["chev"], esc(a)) for q, a in t["faq"]["items"]))
        end = '<section class="end"><div class="hero-show">%s</div><div class="hero-text"><h2>%s</h2><p class="sub">%s</p><p class="hero-links"><a class="button white" href="%s">%s</a></p></div></section>' % (
            self.film("H-30", c["alt"]), lines([c["title"]]), esc(c["sub"]), BOOTH, esc(c["primary"]))
        notes = '<div class="foot-notes"><ol>%s</ol><p>%s</p></div>' % ("".join('<li id="note-%d">%s</li>' % (i + 1, esc(n)) for i, n in enumerate(t["notes"])), esc(t["trademarks"]))
        body = '<main id="main">%s<div id="features">%s</div>%s%s%s%s%s</main>' % (hero, "".join(self.chapter(*x) for x in CHAPTERS), self.dlc(), self.value(), self.editions(), faq, end)
        return "%s\n<body class=\"home\">\n%s\n%s\n%s\n</body>\n</html>\n" % (
            head(lang, "index.html", t["meta"]["title"], t["meta"]["description"], ["site.css", "home.css"], ["site.js", "home.js"], list(pages_of), dark=True),
            header(lang, "index.html", pages_of, home=True), body, footer(lang, "index.html", titles, pages_of, (), notes))


def page(lang, titles, pages_of):
    return Page(lang).html(titles, pages_of)
