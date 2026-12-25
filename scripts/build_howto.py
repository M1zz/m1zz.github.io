#!/usr/bin/env python3
"""howto/_content/*.json 으로 답변 페이지 · 언어별 목록 · howto/sitemap.xml 을 만든다.
(사이트 전체 색인 sitemap.xml · robots.txt 는 scripts/build_sitemaps.py 가 만든다.)

    python3 scripts/build_howto.py

새 페이지는 howto/_content/<slug>.json 하나를 더하고 이 스크립트를 다시 돌리면 된다.
자세한 건 docs/seo/README.md.
"""
import html
import json
import sys
from datetime import date
from pathlib import Path

SITE = "https://m1zz.github.io"
ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "howto" / "_content"
OUT = ROOT / "howto"
LANG_ORDER = ["ko", "en", "ja", "vi", "zh-Hans", "es"]

UI = {
    "ko": {"steps": "따라 하기", "faster": "더 빠른 방법", "faq": "자주 묻는 질문", "related": "함께 보면 좋은 글",
           "get": "App Store 에서 받기", "more": "앱 소개 보기", "hub": "아이폰 사용법 모음", "hub_desc": "아이폰 · 맥에서 자주 찾는 질문에 한 페이지로 답합니다.",
           "updated": "업데이트", "by": "만든 사람", "free": "무료로 받을 수 있습니다", "paid": "App Store 유료 앱입니다", "home": "사용법 모음"},
    "en": {"steps": "Step by step", "faster": "A faster way", "faq": "FAQ", "related": "Related guides",
           "get": "Get it on the App Store", "more": "About the app", "hub": "iPhone how-to guides", "hub_desc": "One-page answers to the iPhone and Mac questions people ask most.",
           "updated": "Updated", "by": "By", "free": "Free to download", "paid": "Paid app on the App Store", "home": "All guides"},
    "ja": {"steps": "手順", "faster": "もっと速い方法", "faq": "よくある質問", "related": "関連ガイド",
           "get": "App Store で入手", "more": "アプリの紹介", "hub": "iPhone の使い方ガイド", "hub_desc": "iPhone と Mac でよく検索される質問に 1 ページで答えます。",
           "updated": "更新", "by": "作成", "free": "無料でダウンロードできます", "paid": "App Store の有料アプリです", "home": "ガイド一覧"},
    "vi": {"steps": "Các bước", "faster": "Cách nhanh hơn", "faq": "Câu hỏi thường gặp", "related": "Bài liên quan",
           "get": "Tải trên App Store", "more": "Giới thiệu ứng dụng", "hub": "Hướng dẫn dùng iPhone", "hub_desc": "Mỗi trang trả lời một câu hỏi hay gặp khi dùng iPhone và Mac.",
           "updated": "Cập nhật", "by": "Tác giả", "free": "Tải miễn phí", "paid": "Ứng dụng trả phí trên App Store", "home": "Tất cả hướng dẫn"},
    "zh-Hans": {"steps": "操作步骤", "faster": "更快的方法", "faq": "常见问题", "related": "相关指南",
           "get": "在 App Store 下载", "more": "了解这款 App", "hub": "iPhone 使用指南", "hub_desc": "用一页说清 iPhone 和 Mac 上常被问到的问题。",
           "updated": "更新于", "by": "作者", "free": "可免费下载", "paid": "App Store 付费 App", "home": "全部指南"},
    "es": {"steps": "Paso a paso", "faster": "Una forma más rápida", "faq": "Preguntas frecuentes", "related": "Guías relacionadas",
           "get": "Descargar en el App Store", "more": "Sobre la app", "hub": "Guías para iPhone", "hub_desc": "Respuestas en una página a las dudas más buscadas sobre iPhone y Mac.",
           "updated": "Actualizado", "by": "Autor", "free": "Descarga gratuita", "paid": "App de pago en el App Store", "home": "Todas las guías"},
}
AUTHOR = "Leeo"


def esc(s):
    return html.escape(s, quote=True)


def url_of(lang, slug=None):
    return f"{SITE}/howto/{lang}/" + (f"{slug}/" if slug else "")


def store_link(cfg, app_key, slug):
    app = cfg["apps"][app_key]
    q = f"ct=seo-{slug}&mt=8"
    if cfg.get("pt"):
        q = f"pt={cfg['pt']}&" + q
    return f"https://apps.apple.com/app/id{app['id']}?{q}"


def strip_tags(s):
    import re
    return re.sub(r"<[^>]+>", "", s)


def head(lang, title, desc, canonical, alternates, og_image, ld):
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{u}">' for l, u in alternates.items())
    if alternates:
        xd = alternates.get("en") or alternates.get("ko") or next(iter(alternates.values()))
        alt += f'<link rel="alternate" hreflang="x-default" href="{xd}">'
    og_locale = {"ko": "ko_KR", "en": "en_US", "ja": "ja_JP", "vi": "vi_VN", "zh-Hans": "zh_CN", "es": "es_ES"}[lang]
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
{alt}
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{og_image}">
<meta property="og:locale" content="{og_locale}">
<meta property="og:site_name" content="Leeo">
<meta name="twitter:card" content="summary">
<link rel="stylesheet" href="/howto/howto.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
"""


def page(cfg, doc, lang, all_docs):
    c = doc["langs"][lang]
    slug = doc["slug"]
    app_key = doc["app"]
    app = cfg["apps"][app_key]
    ui = UI[lang]
    canonical = url_of(lang, slug)
    alternates = {l: url_of(l, slug) for l in LANG_ORDER if l in doc["langs"]}
    store = store_link(cfg, app_key, slug)
    app_name = app["name"].get(lang) or app["name"]["ko"]
    updated = doc.get("updated", date.today().isoformat())

    graph = [
        {
            "@type": "HowTo",
            "name": c["h1"],
            "description": c["description"],
            "inLanguage": lang,
            "step": [{"@type": "HowToStep", "position": i + 1, "name": s["name"], "text": strip_tags(s["text"])}
                     for i, s in enumerate(c["steps"])],
        },
        {
            "@type": "SoftwareApplication",
            "name": app_name,
            "operatingSystem": doc.get("os", "iOS"),
            "applicationCategory": app["category"],
            "url": f"https://apps.apple.com/app/id{app['id']}",
        },
    ]
    if not app.get("paid"):  # 유료 앱은 값이 나라마다 달라 적지 않는다
        graph[1]["offers"] = {"@type": "Offer", "price": "0", "priceCurrency": "USD"}
    if c.get("faq"):
        graph.append({
            "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": f["q"],
                            "acceptedAnswer": {"@type": "Answer", "text": strip_tags(f["a"])}} for f in c["faq"]],
        })
    ld = {"@context": "https://schema.org", "@graph": graph}

    out = [head(lang, c["title"], c["description"], canonical, alternates, app["icon"], ld)]
    out.append("<body><main>")
    out.append(f'<nav class="crumb"><a href="{url_of(lang)}">{ui["home"]}</a></nav>')
    langs_nav = " · ".join(
        (f"<b>{l.upper()}</b>" if l == lang else f'<a href="{u}" hreflang="{l}">{l.upper()}</a>') for l, u in alternates.items())
    if len(alternates) > 1:
        out.append(f'<p class="langs">{langs_nav}</p>')
    out.append(f'<h1>{esc(c["h1"])}</h1>')
    out.append(f'<p class="meta">{ui["updated"]} {updated} · {ui["by"]} {AUTHOR}</p>')
    out.append(f'<div class="answer">{c["answer"]}</div>')

    out.append(f'<h2>{ui["steps"]}</h2><ol class="steps">')
    for s in c["steps"]:
        out.append(f'<li><b>{esc(s["name"])}</b><br>{s["text"]}</li>')
    out.append("</ol>")

    for sec in c.get("sections", []):
        out.append(f'<h2>{esc(sec["h2"])}</h2>{sec["html"]}')

    out.append(f'<section class="app"><img src="{app["icon"]}" alt="" width="64" height="64" loading="lazy">'
               f'<div><h2>{ui["faster"]}: {esc(app_name)}</h2>{c["app"]}'
               f'<p><a class="btn" href="{esc(store)}">{ui["get"]}</a> '
               f'<a href="{app["intro"].get(lang) or app["intro"]["ko"]}">{ui["more"]}</a></p>'
               f'<p class="small">{ui["paid" if app.get("paid") else "free"]}{c.get("app_note", "")}</p></div></section>')

    if c.get("faq"):
        out.append(f'<h2>{ui["faq"]}</h2>')
        for f in c["faq"]:
            out.append(f'<details><summary>{esc(f["q"])}</summary><p>{f["a"]}</p></details>')

    related = [d for d in all_docs if d["slug"] in doc.get("related", []) and lang in d["langs"]]
    if related:
        out.append(f'<h2>{ui["related"]}</h2><ul class="related">')
        for d in related:
            out.append(f'<li><a href="{url_of(lang, d["slug"])}">{esc(d["langs"][lang]["h1"])}</a></li>')
        out.append("</ul>")

    out.append(f'<footer><a href="{url_of(lang)}">{ui["hub"]}</a></footer></main><script defer src="https://m1zz.github.io/visit.js"></script></body></html>\n')
    return "\n".join(out)


def hub(cfg, lang, docs):
    ui = UI[lang]
    mine = [d for d in docs if lang in d["langs"]]
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": ui["hub"], "inLanguage": lang,
          "hasPart": [{"@type": "WebPage", "name": d["langs"][lang]["h1"], "url": url_of(lang, d["slug"])} for d in mine]}
    alternates = {l: url_of(l) for l in LANG_ORDER if any(l in d["langs"] for d in docs)}
    out = [head(lang, ui["hub"], ui["hub_desc"], url_of(lang), alternates, cfg["apps"]["myfi"]["icon"], ld)]
    out.append(f'<body><main><h1>{ui["hub"]}</h1><p>{ui["hub_desc"]}</p>')
    groups = {}
    for d in mine:
        groups.setdefault(d["app"], []).append(d)
    for app_key, ds in groups.items():
        app = cfg["apps"][app_key]
        out.append(f'<h2>{esc(app["name"].get(lang) or app["name"]["ko"])}</h2><ul class="related">')
        for d in ds:
            out.append(f'<li><a href="{url_of(lang, d["slug"])}">{esc(d["langs"][lang]["h1"])}</a></li>')
        out.append("</ul>")
    out.append('</main><script defer src="https://m1zz.github.io/visit.js"></script></body></html>\n')
    return "\n".join(out)


def main():
    cfg = json.loads((CONTENT / "apps.json").read_text())
    docs = []
    for p in sorted(CONTENT.glob("*.json")):
        if p.name == "apps.json":
            continue
        d = json.loads(p.read_text())
        d["slug"] = p.stem
        if d["app"] not in cfg["apps"]:
            sys.exit(f"{p.name}: apps.json 에 없는 앱 '{d['app']}'")
        docs.append(d)

    urls = []  # (url, lastmod, alternates)
    for d in docs:
        alts = {l: url_of(l, d["slug"]) for l in LANG_ORDER if l in d["langs"]}
        for lang in d["langs"]:
            dest = OUT / lang / d["slug"] / "index.html"
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(page(cfg, d, lang, docs))
            urls.append((url_of(lang, d["slug"]), d.get("updated", date.today().isoformat()), alts))
    hub_alts = {l: url_of(l) for l in LANG_ORDER if any(l in d["langs"] for d in docs)}
    for lang in hub_alts:
        (OUT / lang).mkdir(parents=True, exist_ok=True)
        (OUT / lang / "index.html").write_text(hub(cfg, lang, docs))
        urls.append((url_of(lang), date.today().isoformat(), hub_alts))

    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for u, lastmod, alts in urls:
        sm.append(f"<url><loc>{u}</loc><lastmod>{lastmod}</lastmod>")
        if len(alts) > 1:
            for l, au in alts.items():
                sm.append(f'<xhtml:link rel="alternate" hreflang="{l}" href="{au}"/>')
        sm.append("</url>")
    sm.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(sm) + "\n")
    print(f"{len(docs)}개 주제 · {len(urls)}개 URL 생성")


if __name__ == "__main__":
    main()
