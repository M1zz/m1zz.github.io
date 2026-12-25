#!/usr/bin/env python3
"""홍보 글에 거는 주소 go/<앱>/ 을 만든다. 열면 어느 글에서 왔는지 한 번 세고 바로 App Store 로 넘긴다.

    https://m1zz.github.io/go/goldweek/?threads-0104   →  App Store (ct=threads-0104)

글 미리보기에 앱 이름과 그림이 뜨도록 앱마다 쪽을 하나씩 둔다. 앱을 더하려면 APPS 에 한 줄.
"""
import html, json, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APPS = {"catchslide": "6790835318", "goldweek": "6755983135", "sekki": "6755164924"}
PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{name}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:title" content="{name}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{icon}">
<meta property="og:url" content="https://m1zz.github.io/go/{slug}/">
<meta name="twitter:card" content="summary">
<style>body{{font:18px/1.6 -apple-system,system-ui,sans-serif;text-align:center;padding:20vh 24px}}</style>
</head>
<body>
<p><a id="store" href="https://apps.apple.com/app/id{id}?pt=121139664&amp;ct=go&amp;mt=8">Open {name} on the App Store</a></p>
<script src="/visit.js"></script>
<script>
var post = (location.search.slice(1).split('&')[0].match(/^[\\w-]{{1,30}}$/) || ['go'])[0];
var store = document.getElementById('store');
store.href = 'https://apps.apple.com/app/id{id}?pt=121139664&ct=' + post + '&mt=8';
if (window.leeoVisit) leeoVisit('/go/{slug}/' + post);
location.replace(store.href);
</script>
</body>
</html>
"""
for slug, i in APPS.items():
    app = json.load(urllib.request.urlopen(f"https://itunes.apple.com/lookup?id={i}&country=us", timeout=30))["results"][0]
    e = lambda s: html.escape(" ".join(s.split()), quote=True)
    out = ROOT / "go" / slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PAGE.format(slug=slug, id=i, name=e(app["trackName"]), desc=e(app["description"].split("\n")[0].split(". ")[0].rstrip(".") + "."), icon=e(app["artworkUrl512"])))
    print(slug, app["trackName"], "|", app["description"].split("\n")[0][:150])
