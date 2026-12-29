"""What every page shares: the head, the bar at the top, the footer, and the small pages (languages, 404, moved pages)."""
import json

from .common import (BASE, BASE_PATH, BOOTH, GITHUB, ICON, LANGS, LEGAL, RIGHTS, T, X_URL, app_icon, asset_version, esc, phrases)

THEME_SCRIPT = "<script>try{var t=localStorage.getItem('al-theme');if(t)document.documentElement.dataset.theme=t}catch(e){}</script>"


def head(lang, page, title, desc, sheets, scripts, langs, dark=False, extra=""):
    """langs: the languages that have this page. dark: the page is a dark stage whatever the system's appearance is (the homepage)."""
    L = LANGS[lang]
    url = "%s/%s/%s" % (BASE, lang, page)
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s/%s/%s">' % (LANGS[k]["html"], BASE, k, page) for k in langs)
    alts += '<link rel="alternate" hreflang="x-default" href="%s/">' % BASE
    colours = ('<meta name="color-scheme" content="dark"><meta name="theme-color" content="#000000">' if dark else
               '<meta name="color-scheme" content="light dark"><meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">'
               '<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">')
    css = "".join('<link rel="stylesheet" href="../assets/%s?v=%s">' % (s, asset_version(s)) for s in sheets)
    js = "".join('<script src="../assets/%s?v=%s" defer></script>' % (s, asset_version(s)) for s in scripts)
    return """<!doctype html>
<html lang="{html}"{theme}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="Avatar Live">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{base}/assets/brand/og-{lang}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{locale}">
<meta name="twitter:card" content="summary_large_image">
{colours}
<link rel="icon" href="../assets/brand/favicon.png">
{pre}
<link rel="stylesheet" href="{font}">
{css}
{js}{extra}
</head>""".format(html=L["html"], theme=' data-theme="dark"' if dark else "", title=esc(title), desc=esc(desc), url=url, alts=alts, base=BASE, lang=lang,
                  locale=L["locale"], colours=colours, font=L["font"], css=css, js=js, extra=extra + ("" if dark else "\n" + THEME_SCRIPT),
                  pre="".join('<link rel="preconnect" href="%s" crossorigin>' % u for u in L["preconnect"]))


def language_menu(lang, page, pages_of):
    """pages_of: {language: its pages}. A language without this page opens its guide instead."""
    items = "".join('<a href="../%s/%s" lang="%s" hreflang="%s"%s>%s</a>' % (
        k, page if page in pages_of[k] else "01-getting-started.html", v["html"], v["html"], ' aria-current="true"' if k == lang else "", v["name"]) for k, v in LANGS.items())
    return '<details class="nav-lang"><summary aria-label="%s">%s</summary><div class="nav-pop">%s</div></details>' % (esc(T[lang]["language"]), ICON["globe"], items)


def header(lang, page, pages_of, home=False):
    t = T[lang]
    group = page if page == "updates.html" else "01-getting-started.html" if page[:2].isdigit() else ""

    def link(href, name):
        here = href == group
        return '<a href="%s"%s>%s</a>' % (href.replace("index.html#", "#") if home else href, ' aria-current="page"' if here else "", esc(name))
    links = "".join(link(h, n) for h, n in t["nav"])
    theme = "" if home else '<button class="nav-btn nav-theme" type="button" aria-label="%s" data-theme-toggle>%s%s</button>' % (esc(t["theme"]), ICON["sun"], ICON["moon"])
    return """<a class="skip" href="#main">{skip}</a>
<header class="nav" data-nav>
  <div class="nav-in">
    <a class="nav-name" href="{top}">{icon}<span>Avatar Live</span></a>
    <nav class="nav-links" aria-label="Avatar Live">{links}</nav>
    <div class="nav-tools">
      {langs}{theme}
      <button class="nav-btn nav-more" type="button" aria-label="{menu}" aria-expanded="false" aria-controls="nav-sheet" data-nav-toggle>{burger}</button>
      <a class="nav-buy" href="{booth}">{buy}</a>
    </div>
  </div>
  <div class="nav-sheet" id="nav-sheet"><div class="nav-sheet-in">{links}</div></div>
</header>""".format(skip=esc(t["skip"]), top="#top" if home else "index.html", icon=app_icon("App", 28), links=links, langs=language_menu(lang, page, pages_of), theme=theme,
                    menu=esc(t["menu"]), burger=ICON["menu"], booth=BOOTH, buy=esc(t["buy"]))


def footer(lang, page, titles, pages_of, crumbs=(), notes=""):
    """crumbs: where the page stands, [(address or None, name)]. notes: the homepage's small print, above everything."""
    t = T[lang]

    def column(title, items):
        return '<details class="foot-col" open><summary>%s%s</summary><ul>%s</ul></details>' % (
            esc(title), ICON["chev"], "".join('<li><a href="%s">%s</a></li>' % (h, esc(n)) for h, n in items))
    product = [(h, n) for h, n in t["nav"][:2]] + [(BOOTH, "BOOTH"), t["nav"][3]]
    guide = [(p + ".html", titles[p]) for p in ("01-getting-started", "12-troubleshooting", "13-license") if p in titles]
    legal = [(p + ".html", titles[p]) for p in LEGAL if p in titles]
    links = [(X_URL, "X"), (GITHUB, "GitHub"), (BOOTH, "BOOTH")]
    trail = "".join('<span class="crumb-sep">%s</span>%s' % (ICON["right"], '<a href="%s">%s</a>' % (h, esc(n)) if h else "<span>%s</span>" % esc(n)) for h, n in crumbs)
    langs = "".join('<a href="../%s/%s" lang="%s"%s>%s</a>' % (k, page if page in pages_of[k] else "01-getting-started.html", v["html"], ' aria-current="true"' if k == lang else "", v["name"])
                    for k, v in LANGS.items())
    return """<footer class="foot">
  <div class="foot-in">
    {notes}
    <nav class="crumbs" aria-label="Avatar Live"><a href="index.html" aria-label="Avatar Live">{icon}</a>{trail}</nav>
    <div class="foot-cols">{cols}</div>
    <div class="foot-fine"><p>{disclaimer}</p><p class="foot-last"><span>{rights}</span><span class="foot-langs">{langs}</span></p></div>
  </div>
</footer>""".format(notes=notes, icon=app_icon("App", 20), trail=trail, disclaimer=esc(t["disclaimer"]), rights=esc(RIGHTS), langs=langs,
                    cols=column(t["f_product"], product) + column(t["f_guide"], guide) + column(t["f_legal"], legal) + column(t["f_links"], links))


# ------------------------------------------------------- the small pages ----

SMALL = """<!doctype html><html lang="{html}"><head><meta charset="utf-8"><title>{title}</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark">{more}
<link rel="icon" href="{assets}brand/favicon.png">
<link rel="stylesheet" href="{font}"><link rel="stylesheet" href="{assets}site.css?v={css}">
{script}</head><body class="small">{body}</body></html>
"""


def small(title, body, assets, lang="en", more="", script=""):
    return SMALL.format(html=LANGS[lang]["html"], title=esc(title), more=more, assets=assets, font=LANGS["ja"]["font"] if lang == "ja" else LANGS["ko"]["font"], css=asset_version("site.css"),
                        script=script, body=body)


PICK = "var l=((navigator.languages&&navigator.languages[0])||navigator.language||'en').toLowerCase(),t=l.indexOf('ko')==0?'ko':l.indexOf('ja')==0?'ja':l.indexOf('zh')==0?'zh':'en';"


def root_page():
    """The site's address without a language: opens the visitor's own, and is the list of languages without a script."""
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s/%s/index.html">' % (v["html"], BASE, k) for k, v in LANGS.items())
    rows = "".join('<li><a href="%s/index.html" lang="%s">%s</a></li>' % (k, v["html"], v["name"]) for k, v in LANGS.items())
    body = '<main class="pick">%s<h1>Avatar Live</h1><ul class="pick-list">%s</ul></main>' % (app_icon("App", 72, up=""), rows)
    return small("Avatar Live", body, "assets/", more='<link rel="canonical" href="%s/">%s' % (BASE, alts), script="<script>%slocation.replace(t+'/index.html')</script>" % PICK)


def missing_page(prefix, titles, pages_of, search_version):
    """404.html stands for any address under the site, so a <base> says where its links start. It is written in four languages, each with the site's
    own bar, search and footer; the script puts the visitor's in place, and English is there without it."""
    def one(k):
        t = T[k]
        words = {"search": t["search"], "hint": t["search_hint"], "none": t["search_none"], "close": t["close"], "v": search_version}
        text = phrases(t["missing_body"]) if k == "zh" else esc(t["missing_body"])
        main = ('<main class="missing" id="main"><h1>%s</h1><p>%s</p><button class="missing-search" type="button" data-search>%s<span>%s</span></button>'
                '<p class="missing-links"><a class="more" href="index.html">%s</a><a class="more" href="01-getting-started.html">%s</a></p></main>') % (
            esc(t["missing_title"]).replace("\n", "<br>"), text, ICON["search"], esc(t["search"]), esc(t["missing_home"]), esc(t["missing_guide"]))
        bar = header(k, "index.html", pages_of)
        return bar[bar.index("<header"):] + main + footer(k, "index.html", titles[k], pages_of) + '<script type="application/json" id="find-words">%s</script>' % json.dumps(words, ensure_ascii=False).replace("</", "<\\/")
    css = "".join('<link rel="stylesheet" href="../assets/%s?v=%s">' % (c, asset_version(c)) for c in ("site.css", "docs.css"))
    js = "".join('<script src="../assets/%s?v=%s" defer></script>' % (c, asset_version(c)) for c in ("site.js", "docs.js"))
    fonts = {v["html"]: v["font"] for v in LANGS.values()}
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<base href="%s/en/">
<title>404 — Avatar Live</title>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex"><meta name="color-scheme" content="light dark">
<script>%svar m=location.pathname.match(/\\/(ko|en|ja|zh)(\\/|$)/);if(m)t=m[1];document.querySelector("base").href="%s/"+t+"/";document.documentElement.lang=t==="zh"?"zh-Hans":t;var lost="lost-"+t;
document.write('<link rel="stylesheet" href="'+%s[document.documentElement.lang]+'">')</script>
<link rel="icon" href="../assets/brand/favicon.png">
%s
%s
%s
</head>
<body class="small">
<div class="lost">%s</div>
%s
<script>if(document.getElementById(lost))document.querySelector(".lost").innerHTML=document.getElementById(lost).innerHTML</script>
</body>
</html>
""" % (prefix, PICK, prefix, json.dumps(fonts), css, js, THEME_SCRIPT, one("en"), "".join('<template id="lost-%s">%s</template>' % (k, one(k)) for k in LANGS if k != "en"))


def moved_page(lang, to, anchors, title):
    """An old address: opens the page that has its content now, and an old anchor its new place."""
    name = to.partition("#")[0]
    more = '<meta name="robots" content="noindex"><link rel="canonical" href="%s/%s/%s"><meta http-equiv="refresh" content="0; url=%s">' % (BASE, lang, name, esc(to))
    script = '<script>var m=%s,h="";try{h=decodeURIComponent(location.hash.slice(1))}catch(e){}location.replace(m[h]||%s)</script>' % (
        json.dumps(anchors, ensure_ascii=False).replace("</", "<\\/"), json.dumps(to, ensure_ascii=False))
    body = '<main class="missing moved"><span class="missing-icon">%s</span><h1>%s</h1><p class="missing-links"><a class="more" href="%s">%s</a></p></main>' % (
        app_icon("App", 64), esc(T[lang]["moved"]), esc(to), esc(title))
    return small("%s — Avatar Live" % title, body, "../assets/", lang=lang, more=more, script=script)
