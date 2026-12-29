"""Opens every page of a served site in a browser, at three widths and in four languages, several at once.

    uv run --no-project --with playwright python tools/verify_site.py http://127.0.0.1:8151 [folder for pictures]

VERIFY_LANGS=ko,en looks at those languages only, so that two halves can run beside each other.

A page fails when it is wider than the screen, when a file or picture does not come, or when its script reports an error. The menu, the languages,
the appearance, the search, the contents and the homepage's sliders are used once each.
"""
import asyncio
import os
import re
import sys
import urllib.request

from playwright.async_api import async_playwright

BASE = sys.argv[1].rstrip("/")
OUT = sys.argv[2] if len(sys.argv) > 2 else None
LANGS = os.environ.get("VERIFY_LANGS", "ko,en,ja,zh").split(",")
WIDTHS = ((1440, 900), (834, 1100), (390, 844))
bad = []


async def look(browser, address, w, h, gate):
    async with gate:
        ctx = await browser.new_context(viewport={"width": w, "height": h}, is_mobile=w < 500, has_touch=w < 500)
        page = await ctx.new_page()
        said = lambda what: bad.append("%s at %d: %s" % (address, w, what))
        page.on("pageerror", lambda e: said("script: " + str(e)[:160]))
        page.on("response", lambda r: said("%d %s" % (r.status, r.url)) if r.status >= 400 else None)
        await page.goto(BASE + "/" + address, wait_until="load")
        await page.evaluate("async()=>{document.documentElement.style.scrollBehavior='auto';for(let y=0;y<Math.min(document.body.scrollHeight,30000);y+=innerHeight*2){scrollTo(0,y);await new Promise(r=>setTimeout(r,40))}scrollTo(0,0)}")
        wide = await page.evaluate("()=>{const W=document.documentElement.clientWidth;return document.documentElement.scrollWidth>W?[...document.querySelectorAll('main *')].filter(e=>e.getBoundingClientRect().right>W+1).slice(0,3).map(e=>e.className||e.tagName).join(', ')||'?':''}")
        if wide:
            said("wider than the screen: " + wide)
        broken = await page.evaluate("()=>[...document.images].filter(i=>i.complete&&!i.naturalWidth).map(i=>i.src).slice(0,3)")
        if broken:
            said("pictures: %s" % broken)
        if OUT:
            await page.screenshot(path=os.path.join(OUT, "%s-%d.png" % (address.replace("/", "-").replace(".html", ""), w)))
        await ctx.close()


async def use(browser, lang):
    ctx = await browser.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True)
    page = await ctx.new_page()
    try:
        await page.goto(BASE + "/%s/index.html" % lang)
        await page.click("[data-nav-toggle]")
        assert await page.locator("#nav-sheet").evaluate("e=>e.classList.contains('open')"), "the menu does not open"
        await page.keyboard.press("Escape")
        await page.click(".nav-lang summary")
        assert await page.locator(".nav-pop a").count() == 4, "languages"
        await page.goto(BASE + "/%s/01-getting-started.html" % lang)
        await page.click("[data-side-toggle]")
        assert await page.locator("#side.open").count() == 1, "the contents do not open"
        await page.keyboard.press("Escape")
        before = await page.evaluate("getComputedStyle(document.body).backgroundColor")
        await page.click("[data-theme-toggle]")
        assert before != await page.evaluate("getComputedStyle(document.body).backgroundColor"), "the appearance does not change"
        await page.click("[data-search]")
        await page.fill(".find input", "OBS")
        await page.wait_for_selector(".find-list a", timeout=5000)
        await page.keyboard.press("Enter")
        await page.wait_for_url(re.compile("#|(?<!started)\\.html"), timeout=5000)
        await page.wait_for_load_state()
        await page.goto(BASE + "/%s/index.html" % lang)
        for box in await page.locator("[data-compare]").all():
            await box.scroll_into_view_if_needed()
            await box.locator("input").focus()
            await page.keyboard.press("End")
            assert "100%" in await box.get_attribute("style"), "the slider does not move"
    except Exception as e:
        bad.append("%s: %s" % (lang, str(e)[:200]))
    await ctx.close()


async def main():
    addresses = re.findall(r"/avatar-live/([^<]+)</loc>", urllib.request.urlopen(BASE + "/sitemap.xml").read().decode())
    addresses = [a for a in addresses if a.split("/")[0] in LANGS or "/" not in a]
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        gate = asyncio.Semaphore(int(os.environ.get("VERIFY_AT_ONCE", "8")))
        await asyncio.gather(*[look(browser, a, w, h, gate) for a in addresses for w, h in WIDTHS], *[use(browser, l) for l in LANGS])
        await browser.close()
    for b in sorted(set(bad))[:60]:
        print(b)
    print("%d pages x %d widths, %d problems" % (len(addresses), len(WIDTHS), len(set(bad))))
    return 1 if bad else 0


sys.stdout.reconfigure(encoding="utf-8")
sys.exit(asyncio.run(main()))
