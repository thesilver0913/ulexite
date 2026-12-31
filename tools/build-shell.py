"""全ページの共通部分（メニューとフッター）と、アプリのアイコンの並びを入れ直す。

    python tools/build-shell.py

メニューやフッターの項目を変えるときは、このファイルを直して実行する。
各ページの <header class="nav">…</header>、<footer class="footer">…</footer>、
<ul class="icons …">…</ul> の中身を書き換える。何回実行しても結果は同じ。
CSS・JS の ?v= も VERSION にそろえる（CSS や JS を変えたら VERSION も変える）。
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://thesilver0913.github.io/ulexite/"
VERSION = "20270101a"

WORLD = "https://vrchat.com/home/world/wrld_aeeca037-b839-4343-af76-f7ad958c8e34/info"
X = "https://x.com/UlexiteOfficial"

# 製品：名前、ひとこと、リンク、画像、幅、高さ、写真として敷くか
PRODUCTS = [
    ("Ulexite TV", "VRChat に、テレビを。", "tv/index.html", "assets/img/tv/box.webp", 1400, 944, False),
    ("Ulexite Store", "デモワールドで、さわってみる。", WORLD, "assets/img/store/store.webp", 1280, 720, True),
]

# プリインストールのアプリ：名前、色、線の絵
APPS = [
    ("動画", "#d33a2c", '<path d="M8 5.5v13l11-6.5z" fill="currentColor"/>'),
    ("URLプレイヤー", "#3a4a63", '<path d="M10 14a4.5 4.5 0 0 0 6.4 0l3-3a4.5 4.5 0 0 0-6.4-6.4l-1 1"/><path d="M14 10a4.5 4.5 0 0 0-6.4 0l-3 3a4.5 4.5 0 0 0 6.4 6.4l1-1"/>'),
    ("VRC放送局", "#2f6d8f", '<rect x="3" y="7" width="18" height="12" rx="2"/><path d="M8 3l4 4 4-4"/>'),
    ("ライブラリ", "#6b5a3e", '<path d="M5 4v16M10 4v16M15 5l4 14.5"/>'),
    ("時計", "#16181b", '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>'),
    ("天気", "#22344d", '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M5.3 18.7l1.8-1.8M16.9 7.1l1.8-1.8"/>'),
]

CHEVRON = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
BARS = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 8h16M4 16h16"/></svg>'


def a(p, href, body, cls=""):
    out = href.startswith(("http", "vcc:"))
    return '<a%s href="%s"%s>%s</a>' % (
        ' class="%s"' % cls if cls else "", href if out else p + href,
        ' target="_blank" rel="noopener"' if href.startswith("http") else "", body)


def icons(p, cls="icons", link=None):
    items = []
    for name, color, path in APPS:
        x = ('<i style="background:%s"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
             'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg></i><b>%s</b>' % (color, path, name))
        items.append("<li>%s</li>" % (a(p, link, x) if link else x))
    return '<ul class="%s">\n          %s\n        </ul>' % (cls, "\n          ".join(items))


def links(p, title, rows):
    return ('<div class="menu__links"><h3>%s</h3><ul>\n          %s\n        </ul></div>'
            % (title, "\n          ".join("<li>%s</li>" % a(p, h, t) for t, h in rows)))


def big(p, title, note, href):
    return a(p, href, "<b>%s</b><span>%s</span>" % (title, note), "menu__big")


def header(p, current):
    cards = "\n          ".join(
        a(p, href, '<img src="%s%s" width="%d" height="%d" alt=""><b>%s</b><span>%s</span>' % (p, img, w, h, name, note),
          "menu__card" + (" menu__card--photo" if photo else ""))
        for name, note, href, img, w, h, photo in PRODUCTS)
    panels = [
        ("product", "製品", ['<div class="menu__cards">\n          %s\n        </div>' % cards,
                           links(p, "Ulexite TV", [("できること", "tv/index.html#features"), ("入手", "tv/index.html#get"), ("必要環境", "tv/index.html#needs")])]),
        ("apps", "アプリ", [icons(p, link="tv/index.html#apps"),
                          links(p, "アプリストア", [("アプリの一覧", "apps/index.html"), ("アプリの掲載を申請", "apps/submit/index.html")])]),
        ("support", "サポート", [big(p, "導入ガイド", "VCC への追加から、ワールドでの確認まで", "guide/index.html"),
                             links(p, "困ったとき", [("トラブルシューティング", "guide/index.html#trouble"), ("不具合の報告", "contact/index.html"), ("サポートのトップ", "support/index.html")]),
                             links(p, "最新情報", [("リリースノート", "releases/index.html"), ("X @UlexiteOfficial", X)])]),
        ("dev", "開発者", [big(p, "最初のアプリを作る", "ひな形の作成から、エミュレーターでの確認まで", "developers/first-app.html"),
                        links(p, "開発者ガイド", [("はじめに", "developers/index.html"), ("デザイン言語", "developers/design.html"), ("リファレンス", "developers/reference.html")]),
                        links(p, "公開", [("遵守事項", "developers/rules.html"), ("ストアへの公開", "developers/publish.html"), ("アプリの掲載を申請", "apps/submit/index.html")])]),
    ]
    items = "\n".join(
        '      <li><button type="button" class="menu__top" aria-expanded="false" aria-controls="menu-%s"%s>%s%s</button>\n'
        '        <div class="menu__panel" id="menu-%s"><div class="wrap menu__in">\n        %s\n        </div></div></li>'
        % (key, " data-current" if key == current else "", name, CHEVRON, key, "\n        ".join(body))
        for key, name, body in panels)
    return ('<header class="nav" id="nav">\n  <div class="wrap nav__in">\n'
            '    <a class="nav__brand" href="%sindex.html" aria-label="Ulexite ホーム"><img src="%sassets/img/logo/ulexite-icon-light.svg" alt="">Ulexite</a>\n'
            '    <ul class="menu" id="menu">\n%s\n    </ul>\n'
            '    <button type="button" class="nav__toggle" id="nav-toggle" aria-label="メニュー" aria-expanded="false" aria-controls="menu">%s</button>\n'
            '  </div>\n</header>' % (p, p, items, BARS))


def footer(p):
    cols = [
        ("製品", [(n, h) for n, _, h, _, _, _, _ in PRODUCTS] + [("アプリストア", "apps/index.html"), ("ロードマップ", "index.html#roadmap")]),
        ("サポート", [("サポート", "support/index.html"), ("導入ガイド", "guide/index.html"), ("開発者ガイド", "developers/index.html"), ("リリースノート", "releases/index.html"), ("不具合の報告", "contact/index.html")]),
        ("Ulexite について", [("X @UlexiteOfficial", X), ("プライバシーポリシー", "https://thesilver0913.github.io/ulexite-catalog/privacy.html"), ("利用規約（VN3 ライセンス）", "https://thesilver0913.github.io/ulexite-catalog/license.html")]),
    ]
    body = "\n".join("      <div><h3>%s</h3><ul>\n        %s\n      </ul></div>"
                     % (t, "\n        ".join("<li>%s</li>" % a(p, h, n) for n, h in rows)) for t, rows in cols)
    return ('<footer class="footer"><div class="wrap">\n    <div class="footer__cols">\n'
            '      <img src="%sassets/img/logo/ulexite-os-lockup-light.svg" alt="Ulexite OS">\n%s\n    </div>\n'
            '    <p>Ulexite・Ulexite Technologies は架空のブランドです。実在の企業とは関係ありません。</p>\n'
            '    <p>VRChat は VRChat Inc. の商標です。YouTube は Google LLC の商標です。Ulexite TV はこれらの企業とは関係がなく、承認も受けていません。</p>\n'
            '    <p>制作：葛城ひなた（<a href="https://x.com/k_hinata_vrc" target="_blank" rel="noopener">@k_hinata_vrc</a>）　© 2027 葛城ひなた</p>\n'
            '</div></footer>' % (p, body))


SECTION = {"tv": "product", "apps": "apps", "guide": "support", "support": "support",
           "contact": "support", "releases": "support", "developers": "dev"}


def build(path):
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    p = SITE if rel == "404.html" else "../" * rel.count("/")
    with open(path, encoding="utf-8") as f:
        old = s = f.read()
    s = re.sub(r'<header class="nav".*?</header>', lambda m: header(p, SECTION.get(rel.split("/")[0])), s, count=1, flags=re.S)
    s = re.sub(r'<footer class="footer">.*?</footer>', lambda m: footer(p), s, count=1, flags=re.S)
    # 以前のスマホ用メニューのスクリプトは nav.js にまとめた
    s = re.sub(r"[ \t]*(?://[^\n]*\n[ \t]*)?\(function \(\) \{\s*var nav = document\.getElementById\('nav'\);.*?\n[ \t]*\}\)\(\);\n", "", s, flags=re.S)
    s = re.sub(r"[ \t]*(?://[^\n]*\n[ \t]*)?\$\('nav-menu'\)\.addEventListener\(.*?\n[ \t]*\}\);\n", "", s, flags=re.S)
    s = re.sub(r"<script>\s*</script>\n?", "", s)
    head, sep, body = s.partition("<main")
    body = re.sub(r'<ul class="(icons[^"]*)">.*?</ul>', lambda m: icons(p, m.group(1)), body, flags=re.S)
    s = head + sep + body
    if "assets/js/nav.js" not in s:
        s = s.replace("</body>", '<script src="%sassets/js/nav.js" defer></script>\n</body>' % p)
    s = re.sub(r'(assets/(?:css|js)/[a-z-]+\.(?:css|js))(?:\?v=\w+)?"', r'\1?v=%s"' % VERSION, s)
    if s != old:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(s)
    print("%s  %s" % (rel, "更新" if s != old else "変更なし"))


for base, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in (".git", "assets", "tools")]
    for name in files:
        if name.endswith(".html"):
            build(os.path.join(base, name))
