import html
import json
import os
import re
import sys
import urllib.request

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

source = sys.argv[1] if len(sys.argv) > 1 else "../ulexite-store/v1/store.json"
if source.startswith("http://") or source.startswith("https://"):
    with urllib.request.urlopen(source) as r:
        data = json.loads(r.read().decode("utf-8"))
else:
    with open(source, encoding="utf-8") as f:
        data = json.load(f)

TEMPLATE = """<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{{NAME}} — Ulexite アプリストア</title>
  <meta name="description" content="{{SUMMARY}}">
  <meta name="theme-color" content="#f5f3ef">
  <link rel="icon" href="../../assets/img/logo/ulexite-icon-light.svg" type="image/svg+xml">
  <meta property="og:title" content="{{NAME}} — Ulexite アプリストア">
  <meta property="og:description" content="{{SUMMARY}}">
  <meta property="og:type" content="website">
  <link rel="preload" href="../../assets/fonts/noto-sans-jp-400-base.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="../../assets/css/fonts.css">
  <link rel="stylesheet" href="../../assets/css/site.css">
  <link rel="stylesheet" href="../../assets/css/pages.css">
  <link rel="stylesheet" href="../../assets/css/apps.css">
  <link rel="canonical" href="https://thesilver0913.github.io/ulexite/apps/{{ID}}/">
  <meta property="og:site_name" content="Ulexite">
  <meta property="og:url" content="https://thesilver0913.github.io/ulexite/apps/{{ID}}/">
  <meta property="og:image" content="https://thesilver0913.github.io/ulexite/assets/img/og.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
</head>
<body data-app-id="{{ID}}">

<header class="nav"></header>

<main class="wide apps"><div class="wrap page" id="app-detail">
  <a class="back" href="../index.html"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>アプリストア</a>
  <div class="app-head">{{ICON}}<div><h1>{{NAME}}</h1><p>{{AUTHOR}}</p></div></div>
  <p class="about">{{DESCRIPTION}}</p>
  <noscript><p>入手方法と詳しい情報の表示には JavaScript が必要です。</p></noscript>
</div></main>

<footer class="footer"></footer>

<script src="../../assets/js/store.js" defer></script>
<script src="../../assets/js/nav.js" defer></script>
</body>
</html>
"""


def e(value):
    return html.escape(str(value or ""), quote=True)


def ja(obj):
    if isinstance(obj, dict):
        return obj.get("ja") or obj.get("en") or ""
    return obj or ""


apps = [a for a in data.get("apps", []) if a.get("kind") != "core"]
for app in apps:
    app_id = app.get("id", "")
    if not re.fullmatch(r"[a-z0-9-]+", app_id):
        print("skip invalid id", app_id)
        continue
    name = ja(app.get("name"))
    summary = ja(app.get("summary"))
    color = app.get("color", "#16181b")
    if not re.fullmatch(r"#[0-9a-fA-F]{3,8}", color):
        color = "#16181b"
    # assets/img/apps/<id>.webp があれば、それをアイコンにする。なければカタログの絵と色を使う
    if os.path.exists(os.path.join(SITE, "assets", "img", "apps", app_id + ".webp")):
        icon = '<img class="tile" src="../../assets/img/apps/%s.webp" width="256" height="256" alt="">' % app_id
    else:
        icon = '<span class="tile tile--mark" style="background:%s"><img src="%s" alt=""></span>' % (color, e(app.get("iconUrl", "")))
    out = (TEMPLATE
           .replace("{{ID}}", e(app_id))
           .replace("{{NAME}}", e(name))
           .replace("{{SUMMARY}}", e(summary))
           .replace("{{ICON}}", icon)
           .replace("{{DESCRIPTION}}", e(ja(app.get("description")) or summary))
           .replace("{{AUTHOR}}", e(app.get("author", ""))))
    dest = os.path.join(SITE, "apps", app_id)
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(out)
    print("app", app_id, "->", dest)

print("メニューとフッターを入れるため、続けて python tools/build-shell.py を実行してください")
