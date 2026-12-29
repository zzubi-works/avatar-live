"""The homepage: content/<lang>/home.json over the pictures and films of assets/home/ (tools/import_media.py makes them from the filming list)."""
import os
import re

from .common import BOOTH, ICON, T, app_icon, asset_version, esc, has, img, load, phrases, pick, rich, size_of, video, whole_numbers
from .frame import footer, head, header

SHOP = "https://curiousbobby.booth.pm/"
# The chapters in the owner's order: the app's menu icon, and what the edition marks say.
CHAPTERS = [("convert", "App", ()), ("outfit", "Avatar", ("pro", "beta")), ("tracking", "Input", ()), ("output", "Output", ()), ("light", "Lights", ("pro",)),
            ("react", "Broadcast", ("pro", "beta")), ("photo", "PhotoEditor", ("pro", "soon")), ("motion", "Sequencer", ("pro",)), ("video", "VideoEditor", ("pro", "soon")), ("ai", "Settings", ())]
EDITORS = ("photo", "motion", "video")
# "soon" on photo and video: both come with 5.1. When 5.1 is out, both are ("pro",) (footnotes 7 and 9 say the same).
# What runs through a DLC card (assets/home/tiles/, made by tools/make_tiles.py from the products' own pictures): three rows, so that the number in the title can be seen.
# The middle row runs the other way and shows its end first. Only what is sold: 28 of the 32 rooms (19 of the packs, 2 of the Christmas studio, 11 in 2D), all 17 reactions, all 46 frames.
WALLS = {
    "rooms": ("classroom-01 living 2d-gaming night-club 2d-strawberry nature-islands 2d-library japan-alley-night sewers-main 2d-bedroom",
              "attic 2d-party classroom-02-night modern-school-gym 2d-lofi coworking-office 2d-xmas school-pool 2d-sakura",
              "japan-alley 2d-green showroom-gallery 2d-radio classroom-01-evening sewers-corridor 2d-attic japan-apartment classroom-02"),
    "reactions": ("petting hammer breath-heart snow-pile name-gift toss", "bubble name-letters sleepy heart-balloon claw freeze", "name-jar friend heartbeat name-note name-stamp"),
    "frames": ("1-04 3-07 2-03 5-02 6-04 4-08 1-08 2-07 3-06 5-07 6-05 4-02 1-05 2-10 5-04 6-08",
               "3-05 1-09 6-02 2-04 4-06 1-07 5-06 3-03 2-06 6-07 4-05 1-03 2-11 4-04 5-05",
               "2-05 6-09 1-02 4-07 3-02 5-03 6-03 1-06 2-08 4-03 6-06 1-10 2-02 3-04 2-09"),
}
waiting = set()  # scenes of the filming list that are not there yet: their place is left out of the page, not drawn empty
ON_BLACK = {"H-01", "H-05", "H-07", "H-18", "H-30"}  # films of an avatar alone on black: they stand on the page itself. H-01 is the owner's green recording of 2026-12-08 23-40-32 on black (chromakey=0x00FF00:0.09:0.04, despill=type=green:mix=0.6:expand=0.1, colorchannelmixer=rr=1.12:gg=1.03:bb=1.15, lutrgb=b='255*pow(val/255,0.88)': the owner found it too yellow), 0.8 s to 8.57 s where it loops, crop=3840:1600:0:0 (its phone film: --tall ... 900 1.1 0.475). H-30 was cut from a 4K film with crop=1824:1026:1018:90
APP = "(max-width: 833px) 92vw, (max-width: 1219px) 46vw, 594px"  # how wide an editor's window is drawn (.app)
PHOTO = "(max-width: 833px) 92vw, (max-width: 1219px) 46vw, 560px"  # the photo editor's before and after, upright at the photo's own 9:16 (.app.tall), one step sharper than its box
HERO = os.environ.get("SITE_HERO", "H-01")  # another film for the first screen, to put two versions side by side
BLANKS = os.environ.get("SITE_BLANKS") == "1"  # a preview that shows those places with their numbers


def wide(name, lang):
    """A film on black that is wider than 16:9 goes across the whole first screen (.hero.wide)."""
    rel = pick("home", name, lang, ".webp")
    w, h = size_of(rel) if rel else (0, 1)
    return w > 1.8 * h


def upright(name, lang):
    """A film taken upright keeps its angle: a wide card becomes a tall one (.card.tall)."""
    rel = pick("home", name, lang, ".webp")
    w, h = size_of(rel) if rel else (1, 0)
    return h > w


def words(text):
    """rich(), and [^3] as the small number that leads to the footnote."""
    return re.sub(r"\[\^(\d+)\]", r'<sup><a href="#note-\1">\1</a></sup>', rich(text))


def lines(title):
    """A large title: each part is a line of its own, and a line that is too long breaks between its sentences and phrases, never inside one.
    In the texts U+200B lets a long phrase break there too, and U+2060 after a comma keeps the two sides together."""
    return "<br>".join("<span>%s</span>" % "".join("<i>%s</i>" % esc(u) for u in re.findall(r".+?(?:\u200b|[.?!。？！、，*]+[”」’\"]?(?!\u2060)\s*|$)", x) if u) for x in title)


def marks(kinds, lang):
    inside = "".join('<span class="mark mark-%s">%s</span>' % (k, esc(T[lang][k])) for k in kinds)
    return '<span class="marks">%s</span>' % inside if inside else ""  # they go to the next line together


class Page:
    def __init__(self, lang):
        self.lang, self.t = lang, load(lang, "home.json")

    def there(self, *names):
        return all(pick("home", n, self.lang, ".webp") for n in names)

    def prose(self, text):
        """Small print of a card: Chinese breaks between its phrases (Japanese is left to the browser's own phrases, see .prose in home.css)."""
        return phrases(text) if self.lang == "zh" else esc(text)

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

    def compare(self, a, b, c, sizes):
        """Two pictures of the same moment, one over the other; the line between them is a slider."""
        return ('<div class="compare" data-compare style="--at:50%%">%s<div class="compare-top">%s</div><span class="tag tag-a">%s</span><span class="tag tag-b">%s</span>'
                '<input type="range" min="0" max="100" value="50" aria-label="%s"><i class="compare-line" aria-hidden="true"></i></div>') % (
            self.pic(b, c["alt"], sizes), self.pic(a, "", sizes), esc(c["before"]), esc(c["after"]), esc(c["slide"]))

    def box(self, kind, inside):
        return '<div class="%s">%s</div>' % (kind, inside) if inside else ""

    def scene(self, name, alt):
        """A film with a room, a street or a game behind the avatar: in a round frame as wide as the texts, as Apple shows scenes on a black page."""
        return self.box("scene", self.film(name, alt))

    def shelf(self, cards, label):
        """Cards of different widths that are leafed through sideways, [(picture, words, kind)]; the last one runs out of the page."""
        cards = [c for c in cards if c[0]]
        if not cards:
            return ""
        t = T[self.lang]
        return ('<div class="shelf" data-shelf data-one-button><div class="shelf-in" tabindex="0" role="group" aria-label="%s">%s</div><p class="shelf-nav"><button type="button" data-by="-1" aria-label="%s">%s</button>'
                '<button type="button" data-by="1" aria-label="%s">%s</button></p></div>') % (
            esc(label), "".join('<article class="card %s"><div class="card-show">%s</div>%s</article>' % (kind, show, words_) for show, words_, kind in cards), esc(t["back"]), ICON["left"], esc(t["on"]), ICON["right"])

    # ------------------------------------------------------- the scenes ----
    # Each gives the chapter's inside, its head included: no two neighbours have the same shape.

    # A picture always stands above its own words, and nothing of a section comes after them but cards with names of their own:
    # a picture below the words is read as belonging to the next headline.

    def convert(self, c, head):
        film = self.film("H-03", c["alt"], ratio="64/27")  # the three <i> are where a phone stops, one at each avatar
        return self.box("stage row-of", film and '<div class="row-in" data-row><div class="row-track">%s<i></i><i></i><i></i></div></div>' % film) + head

    def outfit(self, c, head):
        if not self.there("H-27-1", "H-27-2"):
            waiting.update(("H-27-1", "H-27-2"))
            return head + self.box("figure", self.film("H-28", c["alt_colour"], ratio="10/9"))
        colours = [n for n in ("H-28-%d" % i for i in range(1, 7)) if self.there(n)]
        looks = "".join('<div class="look-%d"%s>%s</div>' % (i, ' data-on' if i == 0 else "", self.pic(n, c["alt"] if i < 2 else "")) for i, n in enumerate(["H-27-1", "H-27-2"] + colours))
        dots = "".join('<button type="button" data-look="%d" aria-label="%s: %s"%s style="--h:%d"></button>' % (
            i + 1, esc(c["wheel"]), esc(c["colours"][i]), ' class="own" aria-pressed="true"' if i == 0 else ' aria-pressed="false"', (i - 1) * 60) for i in range(len(colours) + 1)) if colours else ""
        return head + ('<div class="figure dress" data-dress>%s<span class="file" aria-hidden="true">%s<b>%s</b></span><div class="dress-tools"><div class="dots">%s</div>'
                       '<button class="pill" type="button" data-again>%s</button></div></div>') % (looks, app_icon("Avatar", 40), esc(c["file"]), dots, esc(c["again"]))

    def tracking(self, c, head):
        cards = [(self.film(n, alt, "black" if n in ON_BLACK else "", r), '<h3>%s</h3>' % esc(name), "tall" if kind == "wide" and upright(n, self.lang) else kind) for (n, kind, r), (name, alt) in zip((("H-07", "wide", "16/9"), ("H-08", "slim", "4/5"), ("H-06", "wide", "16/9")), c["tiles"])]
        pad, small = self.box("stage pad" if "H-05" in ON_BLACK else "scene", self.film("H-05", c["alt"])), self.shelf(cards, c["label"])
        return pad + head + small if pad else small + head

    def output(self, c, head):
        """H-10 is one recording: a game with the avatar over it."""
        return self.scene("H-10", c["alt"]) + head

    def light(self, c, head):
        """H-11 are 36 stills of the avatar on black with the light going round; the light on the map picks one."""
        frames = ["H-11-%02d" % i for i in range(36)]
        srcs = " ".join("../assets/%s?v=%s" % (r, asset_version(r)) for r in (pick("home", f, self.lang, ".webp") for f in frames))
        map_ = ('<div class="map"><p>%s</p><div class="map-in" role="slider" tabindex="0" aria-label="%s" aria-valuemin="0" aria-valuemax="350" aria-valuenow="40">'
                '<i class="map-you"></i><i class="map-cam"></i><i class="map-beam"></i><i class="map-light"></i></div><small>%s</small></div>') % (esc(c["map"]), esc(c["map"]), esc(c["drag"]))
        return '<div class="lamp" data-lamp data-frames="%s"><div class="lamp-words">%s%s</div><div class="lamp-face">%s</div></div>' % (srcs, head, map_, self.pic("H-11-32", c["alt"], "(max-width: 833px) 100vw, 760px"))

    def react(self, c, head):
        """H-18 is one film: a donation comes in and the avatar is hit. The old one stands on black; the new one is in a room, so take H-18 out of ON_BLACK with it."""
        top = self.box("stage floor" if "H-18" in ON_BLACK else "scene", self.film("H-18", c["alt"])) + head
        return top + '<p class="platforms">%s</p>' % " ".join("<span>%s</span>" % esc(x) for x in c["platforms"].replace(" · ", " · \n").split("\n"))

    # Each editor's column begins with one small picture of the app, all of the same size. They come in together: one empty column looks broken.

    def app(self, head, inside, kind="app"):
        shown = ("H-24-a", "H-24-b", "H-21", "H-26")
        missing = [n for n in shown if not self.there(n)]
        waiting.update(missing)
        return head if missing else '<div class="%s">%s</div>%s' % (kind, inside(), head)

    def photo(self, c, head):
        """The owner's own photo before and after editing, whole."""
        return self.app(head, lambda: self.compare("H-24-a", "H-24-b", c, PHOTO), "app tall")

    def motion(self, c, head):
        """H-21 is the sequencer with a dance running along its timeline, one film with the app in Korean for all languages (owner)."""
        return self.app(head, lambda: self.film("H-21", c["alt"]))

    def video(self, c, head):
        return self.app(head, lambda: self.pic("H-26", c["screen"], APP))

    def ai(self, c, head):
        if not self.there("H-32-a", "H-32-b"):
            waiting.update(("H-32-a", "H-32-b", "H-31"))
            return head
        wide = "(max-width: 833px) 205vw, 1260px"  # cut to 4:5 there, so the whole picture is drawn 2.2 times as wide as its box
        return ('<div class="scene ask" data-ask>%s<div class="ask-after">%s</div><p class="ask-words">%s</p>%s'
                       '<button class="pill" type="button" data-apply data-apply-text="%s" data-again-text="%s">%s</button></div>') % (
            self.pic("H-32-a", c["alt"], wide), self.pic("H-32-b", "", wide), esc(c["prompt"]), self.box("ask-sheet", self.pic("H-31", c["screen"], "420px", ratio="4/3")), esc(c["apply"]), esc(c["again"]), esc(c["apply"])) + head

    # ------------------------------------------------------ the sections ----

    def chapter(self, key, icon, kinds):
        c = self.t["chapters"][key]
        head = '<header class="ch-head">%s<p class="label">%s%s</p><h2>%s</h2><p class="body">%s</p></header>' % (
            app_icon(icon, 64) if key in EDITORS else "", esc(c["label"]), marks(kinds, self.lang), lines(c["title"]), words(c["body"]))
        inside = getattr(self, key)(c, head)
        return '<section class="ch ch-%s" id="%s">%s</section>' % (key, key, inside)

    def chapters(self):
        """The photo editor has a row of its own, its upright picture beside its words; motion and video stand beside each other below it."""
        all_ = [(x[0], self.chapter(*x)) for x in CHAPTERS]
        first = next(i for i, (k, _) in enumerate(all_) if k in EDITORS)
        editors = '<div class="editors">%s</div>' % "".join(h for k, h in all_ if k in EDITORS)
        rest = [h for k, h in all_ if k not in EDITORS]
        return "".join(rest[:first] + [editors] + rest[first:])

    def wall(self, name, alt):
        """Three rows of small pictures that run slowly past; a tile with a film moves by itself. site.js starts it, and stands still with reduced motion."""
        def tile(n):
            rel = "home/tiles/%s/%s" % (name, n)
            return video(rel, "", self.lang) if has(rel + ".mp4") else img(rel + ".webp")
        return '<div class="wall wall-%s" role="img" aria-label="%s">%s</div>' % (name, esc(alt), "".join('<div class="row" style="--n:%d">%s</div>' % (len(r.split()), "".join(map(tile, r.split()))) for r in WALLS[name]))

    def dlc(self):
        d = self.t["dlc"]
        cards, empty = [], []  # a card whose picture is still to come stands last
        for c, kind in zip(d["cards"], ("wide",) * 4):
            stem = "dlc-" + c["id"]
            if c["id"] in WALLS:
                show = self.wall(c["id"], c["alt"])
            elif pick("home", stem, self.lang, ".mp4"):
                show = self.film(stem, c["alt"], "black whole")  # the avatar alone on black, down to the sticker on its chest: crop=3400:2000:134:70 of the 4K film
            else:
                names = [n for n in ("%s-%d" % (stem, i) for i in range(1, 9)) if self.there(n)]
                if not names:
                    waiting.add(stem)  # the card keeps its words over an empty box
                show = '<div class="turn" data-turn>%s</div>' % "".join('<div%s>%s</div>' % (" data-on" if i == 0 else "", self.pic(n, c["alt"] if i == 0 else "", "(max-width: 833px) 92vw, 760px")) for i, n in enumerate(names))
            (cards if "<" in show.replace('<div class="turn" data-turn></div>', "") else empty).append((show, '<p class="label">%s%s</p><h3>%s</h3><p>%s</p>' % (esc(c["name"]), marks(("dlc",), self.lang), self.prose(c["title"]), self.prose(c["body"])), kind))
        return '<section class="dlc" id="dlc"><header class="ch-head"><h2>%s</h2><p class="body">%s</p><a class="more" href="%s">%s%s</a></header>%s</section>' % (
            lines([d["title"]]), esc(d["sub"]), SHOP, esc(d["more"]), ICON["right"], self.shelf(cards + empty, d["title"]))

    def value(self):
        """The price list as a strip of paper that comes out of a printer line by line (home.js). It is no receipt of a purchase: no shop, no number, no code."""
        v = self.t["value"]
        rows = "".join('<li><span>%s</span><i></i><span>%s</span></li>' % (esc(a), esc(b)) for a, b in v["tools"])
        big, name, text = v["engines"]
        return ('<section class="value" id="value"><div class="value-in"><div class="value-left"><header class="value-words"><h2>%s</h2><p class="body">%s</p></header>'
                '<p class="value-here"><span>%s</span><b>%s</b></p></div><div class="roll" data-roll><div class="printer"><div class="strip"><div class="paper"><h3>%s</h3><ul>%s</ul>'
                '<p class="paper-sum"><span>%s</span><b>%s</b></p><p class="paper-engines"><span>%s</span><i></i><span>%s</span></p><small>%s</small></div></div><i class="slot" aria-hidden="true"></i></div></div></div>'
                '<p class="fine">%s</p></section>') % (
            lines(v["title"]), words(v["body"]), esc(v["here"]), esc(v["price"]), esc(v["apart"]), rows, esc(v["total"]), esc(v["sum"]), esc(name), esc(big), esc(text), esc(whole_numbers(v["note"])))

    def editions(self):
        e = self.t["editions"]
        plans = "".join('<article class="plan%s"><h3>%s%s</h3><p class="price">%s</p><p class="for">%s</p><a class="button%s" href="%s">%s</a>%s</article>' % (
            " pro" if i else "", esc(p["name"]), '<span class="mark mark-pick">%s</span>' % esc(e["pick"]) if i else "", esc(p["price"]), self.prose(p["for"]), "" if i else " line", BOOTH, esc(p["cta"]),
            "<small>%s</small>" % esc(whole_numbers(p["small"])) if p.get("small") else "") for i, p in enumerate(e["plans"]))

        def cell(x):
            return '<td class="yes">%s<span class="sr">✓</span></td>' % ICON["check"] if x == "✓" else '<td class="no">–</td>' if x == "–" else "<td>%s</td>" % esc(x)
        rows = "".join("<tr><th scope=\"row\">%s</th>%s%s</tr>" % (esc(whole_numbers(a)), cell(b), cell(c)) for a, b, c in e["rows"])
        return ('<section class="editions" id="editions"><header class="ch-head"><h2>%s</h2></header><div class="plans">%s</div><details class="versus"><summary>%s%s</summary>'
                '<table><thead><tr><td></td><th scope="col">Basic</th><th scope="col">Pro</th></tr></thead><tbody>%s</tbody></table></details><p class="fine">%s <a href="legal-refund.html">%s</a></p></section>') % (
            lines([e["title"]]), plans, esc(e["compare"]), ICON["chev"], rows, esc(e["note"]), esc(e["refund"]))

    def html(self, titles, pages_of):
        lang, t, h, c = self.lang, self.t, self.t["hero"], self.t["cta"]
        hero = ('<section class="hero%s" id="top"><div class="hero-show">%s</div><div class="hero-text"><p class="eyebrow">%s</p><h1>%s</h1><p class="sub">%s</p>'
                '<p class="hero-links"><a class="button white" href="%s">%s</a><a class="more" href="#features">%s%s</a></p></div></section>') % (
            (" wide" if wide(HERO, lang) else "") if HERO in ON_BLACK else " full", self.film(HERO, h["alt"], eager=True), esc(h["eyebrow"]), lines(h["title"]), phrases(h["sub"]) if lang == "zh" else esc(h["sub"]), BOOTH, esc(h["primary"]), esc(h["secondary"]), ICON["chev"])
        faq = '<section class="faq" id="faq"><h2>%s</h2>%s</section>' % (esc(t["faq"]["title"]), "".join('<details><summary>%s%s</summary><p>%s</p></details>' % (esc(q), ICON["chev"], esc(a)) for q, a in t["faq"]["items"]))
        end = '<section class="end%s"><div class="hero-show">%s</div><div class="hero-text"><h2>%s</h2><p class="sub">%s</p><p class="hero-links"><a class="button white" href="%s">%s</a></p></div></section>' % (
            "" if "H-30" in ON_BLACK else " full", self.film("H-30", c["alt"]), lines([c["title"]]), esc(c["sub"]), BOOTH, esc(c["primary"]))
        texts = list(t["notes"])
        if self.there("H-27-1", "H-27-2"):  # the film in which clothes are put on leaves out the wait, and says so
            number, more = t["note_wait"]
            texts[number - 1] += more
        notes = '<div class="foot-notes"><ol>%s</ol><p>%s</p></div>' % ("".join('<li id="note-%d">%s</li>' % (i + 1, esc(n)) for i, n in enumerate(texts)), esc(t["trademarks"]))
        body = '<main id="main">%s<div id="features">%s</div>%s%s%s%s%s</main>' % (hero, self.chapters(), self.dlc(), self.value(), self.editions(), faq, end)
        return "%s\n<body class=\"home\">\n%s\n%s\n%s\n</body>\n</html>\n" % (
            head(lang, "index.html", t["meta"]["title"], t["meta"]["description"], ["site.css", "home.css"], ["site.js", "home.js"], list(pages_of), dark=True),
            header(lang, "index.html", pages_of, home=True), body, footer(lang, "index.html", titles, pages_of, (), notes))


def page(lang, titles, pages_of):
    return Page(lang).html(titles, pages_of)
