"""Languages, the strings of the frame, icons and media files."""
import hashlib
import html
import json
import os
import re

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
ASSETS = os.path.join(ROOT, "assets")
SITE = "https://zzubi-works.github.io"
BASE_PATH = "/avatar-live"
BASE = SITE + BASE_PATH
BOOTH = "https://curiousbobby.booth.pm/items/8953441"
X_URL = "https://x.com/hiria_user"
GITHUB = "https://github.com/zzubi-works/avatar-live"
DISCORD_INVITE = "https://discord.com/oauth2/authorize?client_id=1563157504995754014"

CDN = "https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/"
PRETENDARD = CDN + "dist/web/variable/pretendardvariable-dynamic-subset.min.css"
PRETENDARD_JP = CDN + "packages/pretendard-jp/dist/web/variable/pretendardvariable-jp-dynamic-subset.min.css"
NOTO_SC = "https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;600;700&display=swap"

LANGS = {
    "ko": {"name": "한국어", "html": "ko", "locale": "ko_KR", "font": PRETENDARD, "preconnect": ["https://cdn.jsdelivr.net"]},
    "en": {"name": "English", "html": "en", "locale": "en_US", "font": PRETENDARD, "preconnect": ["https://cdn.jsdelivr.net"]},
    "ja": {"name": "日本語", "html": "ja", "locale": "ja_JP", "font": PRETENDARD_JP, "preconnect": ["https://cdn.jsdelivr.net"]},
    "zh": {"name": "简体中文", "html": "zh-Hans", "locale": "zh_CN", "font": NOTO_SC, "preconnect": ["https://fonts.googleapis.com", "https://fonts.gstatic.com"]},
}

LEGAL = ["legal-terms", "legal-privacy", "legal-refund", "legal-seller"]
UPDATES = ["updates"]

# The words of the frame. The homepage's own text is content/<lang>/home.json.
T = {
    "ko": {
        "skip": "본문으로 건너뛰기", "menu": "메뉴", "language": "언어", "theme": "밝게, 어둡게 바꾸기", "buy": "구입하기",
        "nav": [("index.html#features", "기능"), ("index.html#editions", "에디션"), ("01-getting-started.html", "사용 가이드"), ("updates.html", "업데이트")],
        "guide": "Avatar Live 사용 가이드", "contents": "목차", "search": "사용 가이드 검색", "search_none": "찾는 말이 들어 있는 페이지가 없습니다.",
        "search_hint": "하려는 일이나 메뉴 이름을 적어 보세요.", "close": "닫기", "toc": "이 페이지에서", "prev": "이전", "next": "다음", "related": "함께 보기",
        "updated": "최종 업데이트", "copy": "복사", "copied": "복사됨", "zoom": "크게 보기", "back": "이전", "on": "다음", "play": "재생", "pause": "일시 정지", "where": "여는 곳",
        "legal": "약관 및 정책", "updates": "업데이트 내역", "pro": "Pro", "basic": "Basic", "beta": "베타", "addon": "추가 기능", "some_pro": "일부 Pro", "dlc": "DLC", "soon": "곧 나옵니다",
        "tip": "도움말", "note": "참고", "warn": "주의", "privacy": "개인정보",
        "f_product": "Avatar Live", "f_guide": "사용 가이드", "f_legal": "약관 및 정책", "f_links": "소식과 문의",
        "disclaimer": "AVATAR LIVE는 VRChat Inc.의 공식 제품이 아니며, VRChat Inc.와 제휴 관계가 없습니다. VRChat은 VRChat Inc.의 상표입니다.",
        "missing_title": "이 주소에는\n페이지가 없습니다.", "missing_body": "주소가 바뀌었거나 잘못 적혔을 수 있습니다.", "missing_home": "첫 페이지로 가기", "missing_guide": "사용 가이드 열기",
        "moved": "페이지가 옮겨졌습니다.", "version": "버전 %s",
    },
    "en": {
        "skip": "Skip to content", "menu": "Menu", "language": "Language", "theme": "Switch between light and dark", "buy": "Buy",
        "nav": [("index.html#features", "Features"), ("index.html#editions", "Editions"), ("01-getting-started.html", "User Guide"), ("updates.html", "Updates")],
        "guide": "Avatar Live User Guide", "contents": "Table of Contents", "search": "Search this guide", "search_none": "No page has those words.",
        "search_hint": "Type what you want to do, or the name of a menu.", "close": "Close", "toc": "On this page", "prev": "Previous", "next": "Next", "related": "See also",
        "updated": "Last updated", "copy": "Copy", "copied": "Copied", "zoom": "View larger", "back": "Previous", "on": "Next", "play": "Play", "pause": "Pause", "where": "Where to find it",
        "legal": "Terms and Policies", "updates": "Updates", "pro": "Pro", "basic": "Basic", "beta": "Beta", "addon": "Add-on", "some_pro": "Some Pro", "dlc": "DLC", "soon": "Coming soon",
        "tip": "Tip", "note": "Note", "warn": "Important", "privacy": "Privacy",
        "f_product": "Avatar Live", "f_guide": "User Guide", "f_legal": "Terms and Policies", "f_links": "News and Contact",
        "disclaimer": "AVATAR LIVE is not an official product of VRChat Inc. and is not affiliated with VRChat Inc. VRChat is a trademark of VRChat Inc.",
        "missing_title": "There’s no page\nat this address.", "missing_body": "The address may have changed, or it may be mistyped.", "missing_home": "Go to the homepage", "missing_guide": "Open the User Guide",
        "moved": "This page has moved.", "version": "Version %s",
    },
    "ja": {
        "skip": "本文へスキップ", "menu": "メニュー", "language": "言語", "theme": "ライトとダークを切り替える", "buy": "購入する",
        "nav": [("index.html#features", "機能"), ("index.html#editions", "エディション"), ("01-getting-started.html", "ユーザガイド"), ("updates.html", "アップデート")],
        "guide": "Avatar Live ユーザガイド", "contents": "目次", "search": "ガイドを検索", "search_none": "その言葉が入ったページはありません。",
        "search_hint": "やりたいことやメニューの名前を入力してください。", "close": "閉じる", "toc": "このページの内容", "prev": "前へ", "next": "次へ", "related": "関連項目",
        "updated": "最終更新", "copy": "コピー", "copied": "コピーしました", "zoom": "拡大して見る", "back": "前へ", "on": "次へ", "play": "再生", "pause": "一時停止", "where": "開く場所",
        "legal": "規約とポリシー", "updates": "更新履歴", "pro": "Pro", "basic": "Basic", "beta": "ベータ", "addon": "追加機能", "some_pro": "一部 Pro", "dlc": "DLC", "soon": "近日公開",
        "tip": "ヒント", "note": "参考", "warn": "注意", "privacy": "プライバシー",
        "f_product": "Avatar Live", "f_guide": "ユーザガイド", "f_legal": "規約とポリシー", "f_links": "お知らせとお問い合わせ",
        "disclaimer": "AVATAR LIVE は VRChat Inc. の公式製品ではなく、VRChat Inc. とは提携していません。VRChat は VRChat Inc. の商標です。",
        "missing_title": "このアドレスに\nページはありません。", "missing_body": "アドレスが変わったか、入力に間違いがあるかもしれません。", "missing_home": "トップページへ", "missing_guide": "ユーザガイドを開く",
        "moved": "ページは移動しました。", "version": "バージョン %s",
    },
    "zh": {
        "skip": "跳到正文", "menu": "菜单", "language": "语言", "theme": "切换浅色和深色", "buy": "购买",
        "nav": [("index.html#features", "功能"), ("index.html#editions", "版本"), ("01-getting-started.html", "使用指南"), ("updates.html", "更新")],
        "guide": "Avatar Live 使用指南", "contents": "目录", "search": "搜索指南", "search_none": "没有包含这些字词的页面。",
        "search_hint": "输入想做的事，或菜单的名称。", "close": "关闭", "toc": "本页内容", "prev": "上一页", "next": "下一页", "related": "另请参阅",
        "updated": "最后更新", "copy": "复制", "copied": "已复制", "zoom": "查看大图", "back": "上一个", "on": "下一个", "play": "播放", "pause": "暂停", "where": "打开位置",
        "legal": "条款与政策", "updates": "更新记录", "pro": "Pro", "basic": "Basic", "beta": "测试版", "addon": "附加功能", "some_pro": "部分 Pro", "dlc": "DLC", "soon": "即将推出",
        "tip": "提示", "note": "说明", "warn": "注意", "privacy": "隐私",
        "f_product": "Avatar Live", "f_guide": "使用指南", "f_legal": "条款与政策", "f_links": "动态与联系",
        "disclaimer": "AVATAR LIVE 不是 VRChat Inc. 的官方产品，与 VRChat Inc. 无关联。VRChat 是 VRChat Inc. 的商标。",
        "missing_title": "这个地址\n没有页面。", "missing_body": "地址可能已经更改，或者输入有误。", "missing_home": "前往首页", "missing_guide": "打开使用指南",
        "moved": "页面已移动。", "version": "版本 %s",
    },
}
RIGHTS = "© 2026 Curious Bobby Co. All rights reserved."

_S = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true">%s</svg>'
ICON = {k: _S % v for k, v in {
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M2.5 12h2M19.5 12h2M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/>',
    "moon": '<path d="M20 14.2A8.3 8.3 0 0 1 9.8 4a8.3 8.3 0 1 0 10.2 10.2z"/>',
    "globe": '<circle cx="12" cy="12" r="8.8"/><path d="M3.2 12h17.6M12 3.2c2.4 2.5 3.6 5.5 3.6 8.8s-1.2 6.3-3.6 8.8c-2.4-2.5-3.6-5.5-3.6-8.8S9.6 5.7 12 3.2z"/>',
    "menu": '<path d="M4 8.6h16"/><path d="M4 15.4h16"/>',
    "chev": '<path d="M6 9.5l6 6 6-6"/>',
    "right": '<path d="M9.5 6l6 6-6 6"/>',
    "left": '<path d="M14.5 6l-6 6 6 6"/>',
    "search": '<circle cx="10.8" cy="10.8" r="6.3"/><path d="M15.5 15.5L20.5 20.5"/>',
    "close": '<path d="M6 6l12 12M18 6L6 18"/>',
    "check": '<path d="M5 12.6l4.4 4.4L19 7.4"/>',
    "list": '<path d="M8.5 6.5h12M8.5 12h12M8.5 17.5h12M3.8 6.5h.9M3.8 12h.9M3.8 17.5h.9"/>',
    "tip": '<path d="M9.2 17.6h5.6M10 20.6h4M12 3.2a6.2 6.2 0 0 0-3.7 11.2c.6.5.9 1.2.9 2v1.2h5.6v-1.2c0-.8.3-1.5.9-2A6.2 6.2 0 0 0 12 3.2z"/>',
    "note": '<circle cx="12" cy="12" r="8.8"/><path d="M12 11v5.4M12 7.7v.1"/>',
    "warn": '<path d="M12 4.2l8.8 15.3H3.2zM12 10.2v4.3M12 17v.1"/>',
    "privacy": '<rect x="5" y="10.4" width="14" height="10" rx="2.4"/><path d="M8.2 10.4V7.8a3.8 3.8 0 0 1 7.6 0v2.6"/>',
    "out": '<path d="M8 6.5h9.5V16M17.2 6.8L6.5 17.5"/>',
    "copy": '<rect x="8.6" y="8.6" width="11.4" height="11.4" rx="2.6"/><path d="M15.4 8.6V6.4A2.4 2.4 0 0 0 13 4H6.4A2.4 2.4 0 0 0 4 6.4V13a2.4 2.4 0 0 0 2.4 2.4h2.2"/>',
}.items()}


def esc(s):
    return html.escape(str(s), quote=True)


def slug(text):
    text = re.sub(r"<[^>]+>", "", text).strip().lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def phrases(text):
    """A short text that may break only after its commas and full stops: Chinese has no spaces, and a browser cuts its words anywhere."""
    return "".join('<span class="ph">%s</span>' % x for x in re.findall(r".+?(?:[，。；]|$)", text) if x)


def whole_numbers(text):
    """In Chinese a line may break inside any word: a number stays with its unit, and a currency in one piece."""
    return re.sub("([美日])元", "\\1\u2060元", re.sub("(?<=\\d) (?=[\u4e00-\u9fff])", "\u00a0", text))


def rich(text):
    """home.json's text: "**words**" is the part in the text's full colour, a line break a line break."""
    text = whole_numbers(text)
    text = re.sub("(?<=\\))(?=[가-힣])|(?<=[가-힣])(?=·)", "\u2060", text)  # a particle after a bracket, and a middle dot, stay on their word's line
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc(text)).replace("\n", "<br>")


def load(lang, name):
    with open(os.path.join(CONTENT, lang, name), encoding="utf-8") as f:
        return json.load(f)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


_versions = {}


def asset_version(name):
    """A short hash of assets/<name>: pages link it with ?v=<hash>, so a browser that cached the old file takes the new one."""
    if name not in _versions:
        with open(os.path.join(ASSETS, name), "rb") as f:
            _versions[name] = hashlib.sha256(f.read()).hexdigest()[:10]
    return _versions[name]


# ------------------------------------------------------------------ media ----

class Missing(Exception):
    pass


_sizes = {}


def size_of(rel):
    if rel not in _sizes:
        with Image.open(os.path.join(ASSETS, rel)) as im:
            _sizes[rel] = im.size
    return _sizes[rel]


def has(rel):
    return os.path.isfile(os.path.join(ASSETS, rel))


def pick(folder, name, lang, ext):
    """assets/<folder>/<name>-<lang>.<ext>, or the file all languages share; None when neither is there."""
    for rel in ("%s/%s-%s%s" % (folder, name, lang, ext), "%s/%s%s" % (folder, name, ext)):
        if has(rel):
            return rel
    return None


def img(rel, alt="", sizes="100vw", cls="", eager=False, up="../"):
    """An <img> with the widths tools/import_media.py made (name.webp, and name@1600.webp, name@960.webp beside it)."""
    w, h = size_of(rel)
    stem = rel[:-5]
    steps = ["%sassets/%s@%d.webp?v=%s %dw" % (up, stem, s, asset_version("%s@%d.webp" % (stem, s)), s) for s in (640, 960, 1600, 2560) if has("%s@%d.webp" % (stem, s))]
    src = "%sassets/%s?v=%s" % (up, rel, asset_version(rel))
    srcset = ' srcset="%s, %s %dw" sizes="%s"' % (", ".join(steps), src, w, esc(sizes)) if steps else ""
    return '<img%s src="%s"%s width="%d" height="%d" alt="%s" %s decoding="async">' % (
        ' class="%s"' % cls if cls else "", src, srcset, w, h, esc(alt), 'fetchpriority="high"' if eager else 'loading="lazy"')


def video(stem, alt, lang, cls="", eager=False, up="../"):
    """A muted loop. site.js gives it its files when it is near the screen and plays it while it is seen; without the script or with reduced
    motion the still picture stays (and the play button starts it)."""
    poster = stem + ".webp"
    w, h = size_of(poster)
    names = [(stem + ".av1.mp4", 'video/mp4; codecs="av01.0.08M.08"'), (stem + ".mp4", "video/mp4")]
    src = "".join("<source data-src=\"%sassets/%s?v=%s\" type='%s'>" % (up, n, asset_version(n), t) for n, t in names if has(n))
    tall = stem + "-tall"
    if has(tall + ".mp4"):
        src = "".join("<source data-tall data-src=\"%sassets/%s?v=%s\" type='%s'>" % (up, n, asset_version(n), t)
                      for n, t in [(tall + ".av1.mp4", 'video/mp4; codecs="av01.0.08M.08"'), (tall + ".mp4", "video/mp4")] if has(n)) + src
    return '<video class="loop%s" muted loop playsinline preload="none" poster="%sassets/%s?v=%s" width="%d" height="%d" aria-label="%s" data-play="%s" data-pause="%s"%s>%s</video>' % (
        " " + cls if cls else "", up, poster, asset_version(poster), w, h, esc(alt), esc(T[lang]["play"]), esc(T[lang]["pause"]), " data-eager" if eager else "", src)


def app_icon(name, size, cls="appicon", up="../"):
    """The app's own menu icon. "App" is the app's icon, "Help" and "License" are line icons on grey (they are no menus of the app)."""
    rel = "icons/%s.webp" % name
    return '<img class="%s" src="%sassets/%s?v=%s" width="%d" height="%d" alt="" decoding="async">' % (cls, up, rel, asset_version(rel), size, size)
