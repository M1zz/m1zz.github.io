#!/usr/bin/env python3
"""만드는 사람이 남기는 글 — notes/_content/<slug>.md 로 글 · 글 목록 · 첫 화면 · 사이트맵 · RSS 를 만든다.

    python3 scripts/build_notes.py                         글을 만든다
    python3 scripts/build_notes.py --preview <초안들> <나갈 곳>   초안을 확인용으로 그린다(사이트는 그대로)
    python3 scripts/build_notes.py --publish <초안 폴더>...      확인받은 초안을 사이트로 옮기고(날짜는 오늘) 만든다
    python3 scripts/build_notes.py --queue 2026-12-20 <초안 폴더>...   그날부터 하루 한 편씩 예약한다. 날짜가 오기 전에는 주소로만 열리고
                                                           (블로그 예약 글이 가져간다) 목록 · 사이트맵 · RSS · 검색에는 안 나온다. 날마다 그냥 다시 만들면 공개된다

원글은 늘 여기다. Medium 에는 medium.com/p/import 로 이 주소를 넣어 올린다(원본 주소가 여기로 잡힌다).
새 글은 .md 하나를 더하고 다시 돌린다. 머리말(--- 사이)의 칸:
  title · description(150자 안팎) · date · updated(선택) · app(이름) · page(앱 레포 이름) · store(앱 번호) · tag(꼬리표) · image(공유 그림 주소) · draft(yes 면 목록 · 사이트맵에서 빼고 noindex)
다른 언어판(ko · ja · zh · es)은 notes/_content/<언어>/<같은 slug>.md — 머리말에는 title · description 만 적고 나머지는 영어판을 따른다. 주소는 /notes/<언어>/<slug>/.
그림에 글자가 있으면 같은 이름의 한국어 그림을 img/ko/ 에 둔다. 있으면 그것을, 없으면 img/ 를 쓴다.
초안 폴더는 <slug>/en.md · ko.md · ja.md · zh.md · es.md · img/ · img/ko/ 이고, 이 레포는 공개라 밖에 둔다.
본문에서 쓰는 것: ## 제목 · - 목록 · > 인용 · **굵게** · `코드` · [글](주소) · ![설명](주소 "캡션")
그림은 notes/<slug>/img/ 에 두고 {img}/이름 으로 쓴다(Medium 이 읽게 PNG · GIF). 앱으로 잇는 주소는 {app} 이라고만 쓴다. 캠페인 이름은 글마다가 아니라 블로그(언어)마다 하나다 — 옮겨진 글은 ct=blog-<언어>(en Medium · ko 티스토리 · ja note · es dev.to · zh 知乎), 여기서 읽으면 ct=notes. 글마다 나누면 애플이 적은 숫자를 감춰 늘 0 으로 보여서 묶었다(2026-12-18).
"""
import html, json, re, shutil, sys
from email.utils import format_datetime
from datetime import datetime, timedelta, timezone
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
ymd = lambda y, m, d: lambda s: f"{day(s).year}{y}{day(s).month}{m}{day(s).day}{d}"
MES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
# 언어마다: 이름 · hreflang · 날짜 · 글쓴이 줄 · 고침 · 소개 · 다른 글 · 목록 제목 · 목록 쪽 제목
L = {"en": ("English", "en", human, "By Leeo", "Updated", BIO, "More notes", "Notes from making them", "Leeo, indie iOS developer"),
     "ko": ("한국어", "ko", ymd("년 ", "월 ", "일"), "글 Leeo", "고침", "한국에서 혼자 iOS 앱을 만들고, 개발자 아카데미에서 멘토로 일합니다. 일상에 쓰는 작은 앱을 만들며 그 과정을 적어 둡니다.", "다른 글", "만들며 적은 글", "Leeo, 혼자 앱을 만드는 사람"),
     "ja": ("日本語", "ja", ymd("年", "月", "日"), "文 Leeo", "更新", "韓国でひとりでiOSアプリを作り、デベロッパーアカデミーでメンターをしています。暮らしの中で使う小さなアプリを作りながら、その過程を書き残しています。", "ほかの記事", "作りながら書いたこと", "Leeo、ひとりでアプリを作る人"),
     "zh": ("中文", "zh-Hans", ymd("年", "月", "日"), "作者 Leeo", "更新于", "我在韩国独自开发 iOS 应用，也在开发者学院做导师。我做一些日常用得上的小应用，并把制作过程记下来。", "更多文章", "边做边写", "Leeo，一个人做应用的开发者"),
     "es": ("Español", "es", lambda s: f"{day(s).day} de {MES[day(s).month - 1]} de {day(s).year}", "Por Leeo", "Actualizado el", "Desarrollador independiente de iOS en Corea y mentor en la Developer Academy. Hago apps pequeñas para el día a día y escribo cómo nace cada una.", "Más notas", "Notas de cómo las hice", "Leeo, desarrollador independiente de iOS")}
OTHER = [l for l in L if l != "en"]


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


def head(title, desc, url, ld, image="", kind="website", extra="", lang="en"):
    pic = f'<meta property="og:image" content="{esc(image)}">\n<meta name="twitter:card" content="summary_large_image">' if image else '<meta name="twitter:card" content="summary">'
    data = json.dumps(ld, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="{lang}">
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


def parse(p):
    _, meta, md = p.read_text().split("---\n", 2)
    return dict(l.split(": ", 1) for l in meta.strip().splitlines()), md


def load(p, img=None):
    """영어판 하나와 그 다른 언어판들(d["all"] 에 언어 → 글). 초안 폴더(en.md)를 주면 그림 폴더도 함께 준다."""
    d, md = parse(p)
    slug = d["slug"] = p.stem if p.stem != "en" else p.parent.name
    img = img or OUT / slug / "img"
    if d["date"] > f"{datetime.now():%Y-%m-%d}":  # 예약한 글 — 날짜가 오면 저절로 공개로 만들어진다
        d["draft"] = "yes"

    def finish(d, md, lang):
        d["lang"], d["url"] = lang, f"{SITE}/notes/{'' if lang == 'en' else lang + '/'}{slug}/"
        link = f"{SITE}/{d['page']}/{'ko' if lang == 'ko' else 'en'}/?ct=blog-{lang}"
        where = lambda m: f"{SITE}/notes/{slug}/img/" + ("ko/" if lang == "ko" and (img / "ko" / m[1]).exists() else "") + m[1]
        d["html"] = body(re.sub(r"\{img\}/([^\s)]+)", where, md).replace("{app}", link))
        return d
    base = dict(d)
    d = finish(d, md, "en")
    d["all"] = {"en": d}
    for l in OTHER:
        f = p.parent / f"{l}.md" if p.stem == "en" else p.parent / l / p.name
        if f.exists():
            over, text = parse(f)
            d["all"][l] = finish({**base, **over}, text, l)
            d["all"][l]["all"] = d["all"]
    return d


def article(d):
    name, _, when, by, fixed, bio, more, _, _ = L[d["lang"]]
    home = "/" if d["lang"] == "en" else f"/notes/{d['lang']}/"
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": d["title"], "description": d["description"],
          "datePublished": d["date"], "dateModified": d.get("updated", d["date"]), "inLanguage": L[d["lang"]][1], "mainEntityOfPage": d["url"],
          "author": PERSON, "publisher": PERSON, "image": d["image"],
          "about": {"@type": "SoftwareApplication", "name": d["app"], "operatingSystem": "iOS", "applicationCategory": "Application", "url": f"https://apps.apple.com/app/id{d['store']}"}}
    extra = '<meta name="robots" content="noindex">\n' if d.get("draft") == "yes" else ""
    switch = ""
    if len(d["all"]) > 1:
        extra += "".join(f'<link rel="alternate" hreflang="{L[l][1]}" href="{x["url"]}">\n' for l, x in d["all"].items()) + f'<link rel="alternate" hreflang="x-default" href="{d["all"]["en"]["url"]}">\n'
        switch = "".join(f' · <a href="{x["url"]}" hreflang="{L[l][1]}">{L[l][0]}</a>' for l, x in d["all"].items() if l != d["lang"])
    up = f' · {fixed} {when(d["updated"])}' if d.get("updated") else ""
    return head(d["title"], d["description"], d["url"], ld, d["image"], "article", extra, L[d["lang"]][1]) + f"""<body><main>
<nav><a href="{home}">Leeo</a>{switch}</nav>
<article>
<h1>{esc(d["title"])}</h1>
<p class="meta">{by} · <time datetime="{d['date']}">{when(d['date'])}</time>{up}</p>
{d["html"]}
</article>
<footer><p>{esc(bio)} <a href="{home}">{more}</a></p></footer>
</main>
<script>document.querySelectorAll('a[href*="ct=blog-"]').forEach(a => a.href = a.href.replace(/ct=blog-[a-z]+/, "ct=notes"))</script>
<script defer src="https://m1zz.github.io/visit.js"></script></body></html>
"""


def preview(drafts, out):
    """초안을 그림 주소만 바꿔 그대로 열리게 그린다."""
    done = []
    for p in sorted(Path(drafts).glob("*/en.md")):
        d = load(p, p.parent / "img")
        for x in d["all"].values():
            page = article(x).replace(f"{SITE}/notes/{d['slug']}/img/", f"{(p.parent / 'img').resolve().as_uri()}/").replace('href="/notes/notes.css"', f'href="{(OUT / "notes.css").as_uri()}"')
            f = Path(out) / f"{d['slug']}.{x['lang']}.html"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(page)
        done.append(d["slug"] + f" ({len(d['all'])})")
    print(f"초안 {len(done)}편: " + ", ".join(done))


def publish(folder, when=None):
    src = Path(folder)
    (OUT / "_content" / f"{src.name}.md").write_text(re.sub(r"(?m)^date: .*$", f"date: {when or datetime.now():%Y-%m-%d}", re.sub(r"(?m)^draft: yes\n", "", (src / "en.md").read_text(), count=1), count=1))
    for l in OTHER:
        if (src / f"{l}.md").exists():
            (OUT / "_content" / l).mkdir(exist_ok=True)
            shutil.copy(src / f"{l}.md", OUT / "_content" / l / f"{src.name}.md")
    shutil.copytree(src / "img", OUT / src.name / "img", dirs_exist_ok=True)


def listing(notes):
    return "<ul class=\"list\">" + "".join(
        f'<li><a href="{d["url"][len(SITE):]}"><strong>{esc(d["title"])}</strong></a><p>{esc(d["description"])}</p>'
        f'<small>{esc(d["app"])} · <time datetime="{d["date"]}">{L[d["lang"]][2](d["date"])}</time></small></li>' for d in notes) + "</ul>"


def main():
    every = sorted(map(load, (OUT / "_content").glob("*.md")), key=lambda d: d["date"], reverse=True)
    for d in every:
        for x in d["all"].values():
            f = ROOT / x["url"][len(SITE) + 1:] / "index.html"
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(article(x))
    notes = [d for d in every if d.get("draft") != "yes"]
    by = {l: [d["all"][l] for d in notes if l in d["all"]] for l in OTHER}
    by = {l: x for l, x in by.items() if x}
    for l, x in by.items():
        (OUT / l).mkdir(exist_ok=True)
        (OUT / l / "index.html").write_text(head(L[l][8], L[l][5], f"{SITE}/notes/{l}/", {"@context": "https://schema.org", "@type": "ProfilePage", "inLanguage": L[l][1], "mainEntity": PERSON}, lang=L[l][1]) + f"""<body><main>
<nav><a href="/">English</a></nav>
<h1>Leeo</h1>
<p class="lead">{esc(L[l][5])}</p>
<h2>{L[l][7]}</h2>
{listing(x)}
</main><script defer src="https://m1zz.github.io/visit.js"></script></body></html>
""")
    home = head("Leeo, indie iOS developer", BIO, f"{SITE}/", {"@context": "https://schema.org", "@type": "ProfilePage", "mainEntity": PERSON}, extra=VERIFY)
    block = f"<h2>Notes from making them</h2>\n{listing(notes)}\n" + ("<p>" + " · ".join(f'<a href="/notes/{l}/" hreflang="{L[l][1]}">{L[l][0]}</a>' for l in by) + "</p>\n" if by else "") if notes else ""
    (ROOT / "index.html").write_text(home + f"""<body><main>
<h1>Leeo</h1>
<p class="lead">{esc(BIO)}</p>
<p><a href="/app-portfolio/">See all the apps</a> · <a href="https://x.com/leeoios" rel="me">X</a> · <a href="https://www.threads.com/@lee25_ios" rel="me">Threads</a> · <a href="https://www.instagram.com/lee25_ios/" rel="me">Instagram</a></p>
{block}<h2>iPhone guides</h2>
<p><a href="/howto/en/">English</a> · <a href="/howto/ko/" hreflang="ko">한국어</a> · <a href="/howto/ja/" hreflang="ja">日本語</a></p>
</main><script defer src="https://m1zz.github.io/visit.js"></script></body></html>
""")
    urls = [(f"{SITE}/", notes[0]["date"] if notes else "")] + [(d["url"], d.get("updated", d["date"])) for d in notes + sum(by.values(), [])] + [(f"{SITE}/notes/{l}/", x[0]["date"]) for l, x in by.items()]
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{u}</loc>{f'<lastmod>{m}</lastmod>' if m else ''}</url>\n" for u, m in urls) + "</urlset>\n")
    (ROOT / "feed.rss").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>'
        f"<title>Leeo</title><link>{SITE}/</link><description>{esc(BIO)}</description><language>en</language>\n" + "".join(
        f"<item><title>{esc(d['title'])}</title><link>{d['url']}</link><guid>{d['url']}</guid><pubDate>{format_datetime(day(d['date']))}</pubDate>"
        f"<description>{esc(d['html'])}</description></item>\n" for d in notes) + "</channel></rss>\n")
    print(f"글 {len(notes)}편, 초안 {len(every) - len(notes)}편")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--preview"]:
        preview(*sys.argv[2:4])
    else:
        for folder in sys.argv[2:] if sys.argv[1:2] == ["--publish"] else []:
            publish(folder)
        if sys.argv[1:2] == ["--queue"]:
            for n, folder in enumerate(sys.argv[3:]):
                publish(folder, day(sys.argv[2]) + timedelta(days=n))
        main()
