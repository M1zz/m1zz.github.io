#!/usr/bin/env python3
"""만드는 사람이 남기는 글 — notes/_content/<slug>.md 로 글 · 글 목록 · 첫 화면 · 사이트맵 · RSS 를 만든다.

    python3 scripts/build_notes.py

원글은 늘 여기다. Medium 에는 medium.com/p/import 로 이 주소를 넣어 올린다(원본 주소가 여기로 잡힌다).
새 글은 .md 하나를 더하고 다시 돌린다. 머리말(--- 사이)의 칸:
  title · description(150자 안팎) · date · updated(선택) · app(이름) · page(앱 레포 이름) · store(앱 번호) · tag(꼬리표) · image(공유 그림 주소) · draft(yes 면 목록 · 사이트맵에서 빼고 noindex)
본문에서 쓰는 것: ## 제목 · - 목록 · > 인용 · **굵게** · `코드` · [글](주소) · ![설명](주소 "캡션")
그림은 notes/<slug>/img/ 에 두고 {img}/이름 으로 쓴다(Medium 이 읽게 PNG · GIF). 앱으로 잇는 주소는 {app} 이라고만 쓴다. 여기서 읽으면 ct=notes-<tag>, 다른 곳에 옮겨진 글에서는 ct=medium-<tag> 로 세어진다.
"""
import html, json, re
from email.utils import format_datetime
from datetime import datetime, timezone
from pathlib import Path

SITE = "https://m1zz.github.io"
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "notes"
BIO = "Indie iOS developer from Korea and Developer Academy mentor. I build small apps for everyday life and write down how each one gets made."
PERSON = {"@type": "Person", "name": "Leeo", "url": f"{SITE}/", "jobTitle": "Indie iOS developer", "description": BIO,
          "sameAs": ["https://x.com/leeoios", "https://www.threads.com/@lee25_ios", "https://www.instagram.com/lee25_ios/", "https://github.com/M1zz"]}
# 검색 도구 소유 확인 — 지우면 서치 콘솔 · 네이버 확인이 풀린다
VERIFY = ('<meta name="google-site-verification" content="C2oSLNVOqo3-Xn-U4alWJxKpj3PVAYKhq5i0rqsPuik">\n'
          '<meta name="naver-site-verification" content="69761f635bdcd01f0803df6fa1bd7f3c9cedb7c1">\n')
esc = lambda s: html.escape(s, quote=True)
day = lambda s: datetime.strptime(s, "%Y-%m-%d").replace(tzinfo=timezone.utc)
human = lambda s: f"{day(s):%B} {day(s).day}, {day(s).year}"


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)


def body(md):
    out = []
    for b in re.split(r"\n\s*\n", md.strip()):
        img = re.fullmatch(r'!\[([^\]]*)\]\((\S+)(?: "([^"]*)")?\)', b)
        if img:
            cap = f"<figcaption>{inline(img[3])}</figcaption>" if img[3] else ""
            out.append(f'<figure><img src="{esc(img[2])}" alt="{esc(img[1])}" loading="lazy">{cap}</figure>')
        elif b.startswith("## "):
            out.append(f"<h2>{inline(b[3:])}</h2>")
        elif b.startswith("- "):
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in re.split(r"\n- ", b[2:])) + "</ul>")
        elif b.startswith("> "):
            out.append(f"<blockquote><p>{inline(re.sub(r'(?m)^> ?', '', b))}</p></blockquote>")
        else:
            out.append(f"<p>{inline(b)}</p>")
    return "\n".join(out)


def head(title, desc, url, ld, image="", kind="website", extra=""):
    pic = f'<meta property="og:image" content="{esc(image)}">\n<meta name="twitter:card" content="summary_large_image">' if image else '<meta name="twitter:card" content="summary">'
    data = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{extra}<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<link rel="alternate" type="application/rss+xml" title="Leeo" href="/feed.rss">
<meta property="og:type" content="{kind}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Leeo">
{pic}
<link rel="stylesheet" href="/notes/notes.css">
<script type="application/ld+json">{data}</script>
</head>
"""


def load(p):
    _, meta, md = p.read_text().split("---\n", 2)
    d = dict(l.split(": ", 1) for l in meta.strip().splitlines())
    d["slug"], d["url"] = p.stem, f"{SITE}/notes/{p.stem}/"
    d["link"] = f"{SITE}/{d['page']}/en/?ct=medium-{d['tag']}"
    d["html"] = body(md.replace("{app}", d["link"]).replace("{img}", d["url"] + "img"))
    return d


def article(d):
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": d["title"], "description": d["description"],
          "datePublished": d["date"], "dateModified": d.get("updated", d["date"]), "inLanguage": "en", "mainEntityOfPage": d["url"],
          "author": PERSON, "publisher": PERSON, "image": d["image"],
          "about": {"@type": "SoftwareApplication", "name": d["app"], "operatingSystem": "iOS", "applicationCategory": "Application", "url": f"https://apps.apple.com/app/id{d['store']}"}}
    draft = '<meta name="robots" content="noindex">\n' if d.get("draft") == "yes" else ""
    up = f' · Updated {human(d["updated"])}' if d.get("updated") else ""
    return head(d["title"], d["description"], d["url"], ld, d["image"], "article", draft) + f"""<body><main>
<nav><a href="/">Leeo</a></nav>
<article>
<h1>{esc(d["title"])}</h1>
<p class="meta">By Leeo · <time datetime="{d['date']}">{human(d['date'])}</time>{up}</p>
{d["html"]}
</article>
<footer><p>{esc(BIO)} <a href="/">More notes</a></p></footer>
</main>
<script>document.querySelectorAll('a[href*="ct=medium-"]').forEach(a => a.href = a.href.replace("ct=medium-", "ct=notes-"))</script>
</body></html>
"""


def listing(notes):
    return "<ul class=\"list\">" + "".join(
        f'<li><a href="/notes/{d["slug"]}/"><strong>{esc(d["title"])}</strong></a><p>{esc(d["description"])}</p>'
        f'<small>{esc(d["app"])} · <time datetime="{d["date"]}">{human(d["date"])}</time></small></li>' for d in notes) + "</ul>"


def main():
    every = sorted(map(load, (OUT / "_content").glob("*.md")), key=lambda d: d["date"], reverse=True)
    for d in every:
        (OUT / d["slug"]).mkdir(exist_ok=True)
        (OUT / d["slug"] / "index.html").write_text(article(d))
    notes = [d for d in every if d.get("draft") != "yes"]
    home = head("Leeo, indie iOS developer", BIO, f"{SITE}/", {"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": PERSON}, extra=VERIFY)
    block = f"<h2>Notes from making them</h2>\n{listing(notes)}\n" if notes else ""
    (ROOT / "index.html").write_text(home + f"""<body><main>
<h1>Leeo</h1>
<p class="lead">{esc(BIO)}</p>
<p><a href="/app-portfolio/">See all the apps</a> · <a href="https://x.com/leeoios" rel="me">X</a> · <a href="https://www.threads.com/@lee25_ios" rel="me">Threads</a> · <a href="https://www.instagram.com/lee25_ios/" rel="me">Instagram</a></p>
{block}<h2>iPhone guides</h2>
<p><a href="/howto/en/">English</a> · <a href="/howto/ko/" hreflang="ko">한국어</a> · <a href="/howto/ja/" hreflang="ja">日本語</a></p>
</main></body></html>
""")
    urls = [(f"{SITE}/", notes[0]["date"] if notes else "")] + [(d["url"], d.get("updated", d["date"])) for d in notes]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{u}</loc>{f'<lastmod>{m}</lastmod>' if m else ''}</url>\n" for u, m in urls) + "</urlset>\n")
    (ROOT / "feed.rss").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>'
        f"<title>Leeo</title><link>{SITE}/</link><description>{esc(BIO)}</description><language>en</language>\n" + "".join(
        f"<item><title>{esc(d['title'])}</title><link>{d['url']}</link><guid>{d['url']}</guid><pubDate>{format_datetime(day(d['date']))}</pubDate>"
        f"<description>{esc(d['html'])}</description></item>\n" for d in notes) + "</channel></rss>\n")
    print(f"글 {len(notes)}편, 초안 {len(every) - len(notes)}편")


if __name__ == "__main__":
    main()
