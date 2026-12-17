#!/usr/bin/env python3
"""m1zz.github.io 전체 sitemap 을 만든다: sitemap.xml(색인) · sitemap-apps.xml · robots.txt.

    python3 scripts/build_sitemaps.py          (gh 로그인 필요)

- 색인(sitemap.xml)에는 howto/sitemap.xml(build_howto.py 가 만든다) · sitemap-apps.xml ·
  자기 sitemap.xml 을 내는 레포의 sitemap 이 걸린다.
- sitemap-apps.xml 은 GitHub Pages 를 켠 M1zz 레포(와 이 레포의 하위 폴더) 중 앱 사이트를 찾아
  소개 · 지원 · 개인정보 · 약관 페이지와 그 언어판을 hreflang 으로 묶어 싣는다.
  앱 사이트 = 개인정보 · 지원 페이지가 있거나 첫 페이지가 App Store 로 이어지는 곳.
- 모든 URL 을 받아 보고 200 이 아닌 것 · noindex · canonical 이 다른 곳인 것은 빼고 알린다.

새 앱 사이트가 생기면 이 스크립트를 다시 돌리고 커밋하면 된다.
"""
import json
import re
import subprocess
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin
from xml.sax.saxutils import escape

SITE = "https://m1zz.github.io"
OWNER = "M1zz"
ROOT = Path(__file__).resolve().parent.parent
OWN_SITEMAPS = ["notes/sitemap.xml", "howto/sitemap.xml", "sitemap-apps.xml"]  # 이 레포가 만드는 것

LANG = r"[a-z]{2}(?:-[A-Za-z]{2,4})?"
LANG_DIR = re.compile(rf"^{LANG}$")
LANG_SUFFIX = re.compile(rf"^(.+)-({LANG})\.html$")  # index-en.html 꼴
PUBLIC = {"index.html", "support.html", "privacy.html", "terms.html",
          "support/index.html", "privacy/index.html", "terms/index.html"}
LOW = ("privacy", "terms")


def gh(path, jq=None):
    """gh api 결과. jq 를 주면 한 줄에 JSON 하나씩 나온 것을 목록으로."""
    cmd = ["gh", "api", path] + (["--paginate", "--jq", jq] if jq else [])
    out = subprocess.run(cmd, capture_output=True, text=True)
    if out.returncode != 0:
        return None
    return [json.loads(l) for l in out.stdout.splitlines()] if jq else json.loads(out.stdout)


def fetch(url, tries=3):
    """(최종 URL, 상태, 본문) — 실패하면 상태 0. 5xx · 끊김은 다시 해 본다."""
    req = urllib.request.Request(url, headers={"User-Agent": "sitemap-builder"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.geturl(), r.status, r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        result = url, e.code, ""
    except Exception:
        result = url, 0, ""
    if tries > 1 and (result[1] == 0 or result[1] >= 500):
        time.sleep(2)
        return fetch(url, tries - 1)
    return result


def pmap(fn, items):
    with ThreadPoolExecutor(8) as ex:
        return list(ex.map(fn, items))


# ── 사이트 모으기: (이름, 기준 URL, Pages 루트 기준 HTML 경로들) ──

def repo_sites():
    sites = []
    for repo in gh(f"users/{OWNER}/repos?per_page=100", ".[] | select(.has_pages and (.archived or .fork | not))"):
        name = repo["name"]
        if name.lower() == f"{OWNER}.github.io".lower():
            continue
        pages = gh(f"repos/{OWNER}/{name}/pages") or {}
        if pages.get("cname"):
            continue
        src = pages.get("source") or {}
        files = []
        if pages.get("build_type") != "workflow":  # 워크플로 빌드는 결과물이 트리에 없다
            prefix = (src.get("path") or "/").strip("/")
            prefix = prefix + "/" if prefix else ""
            tree = gh(f"repos/{OWNER}/{name}/git/trees/{src.get('branch', repo['default_branch'])}?recursive=1") or {}
            files = [t["path"][len(prefix):] for t in tree.get("tree", [])
                     if t["type"] == "blob" and t["path"].startswith(prefix) and t["path"].endswith(".html")]
        sites.append((name, f"{SITE}/{name}/", files))
    return sites


def local_sites():
    """이 레포의 하위 폴더(balancedmenu/ 처럼)도 저마다 한 사이트로 본다. howto 는 따로."""
    by_dir = {}
    for p in ROOT.rglob("*.html"):
        rel = p.relative_to(ROOT).as_posix()
        top, _, rest = rel.partition("/")
        if not rest:
            top, rest = "", rel
        if top.startswith((".", "_")) or top in ("howto", "docs", "scripts"):
            continue
        by_dir.setdefault(top, []).append(rest)
    return [(top or "(root)", f"{SITE}/{top + '/' if top else ''}", files) for top, files in by_dir.items()]


# ── 앱 사이트의 공개 페이지 고르기 ──

def split_lang(path):
    """'en/privacy.html' → ('en', 'privacy.html'), 'index-ja.html' → ('ja', 'index.html')."""
    head, _, rest = path.partition("/")
    if rest and LANG_DIR.match(head):
        return head, rest
    m = LANG_SUFFIX.match(path)
    if m and "/" not in path:
        return m.group(2), m.group(1) + ".html"
    return None, path


def public_pages(files):
    split = [(f, *split_lang(f)) for f in files]
    localized = {n for _, lang, n in split if lang}
    return [(f, n) for f, _, n in split if n in PUBLIC or n in localized]


def url_of(base, path):
    return base + (path[:-len("index.html")] if path.endswith("index.html") else path)


def is_app_site(base, files):
    if any(n.split("/")[0].removesuffix(".html") in ("privacy", "support") for _, n in public_pages(files)):
        return True
    if "index.html" not in files:
        return False
    _, status, body = fetch(base)
    return status == 200 and ("apps.apple.com" in body or "apple-itunes-app" in body)


def own_sitemap(base):
    """레포가 낸 sitemap.xml — 모든 주소가 그 레포 아래일 때만 쓴다."""
    _, status, body = fetch(base + "sitemap.xml")
    locs = re.findall(r"<loc>\s*([^<\s]+)", body)
    return base + "sitemap.xml" if status == 200 and locs and all(l.startswith(base) for l in locs) else None


def check(url):
    final, status, body = fetch(url)
    if status != 200:
        return url, f"HTTP {status}", None
    if final.rstrip("/") != url.rstrip("/"):
        return url, f"다른 곳으로 넘어감 → {final}", None
    head = body[:20000]
    if re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', head, re.I):
        return url, "noindex", None
    m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)', head, re.I)
    if m and urljoin(url, m.group(1)).removesuffix("index.html").rstrip("/") != url.rstrip("/"):
        return url, f"canonical → {m.group(1)}", None
    m = re.search(r'<html[^>]+lang=["\']([^"\']+)', head, re.I)
    return url, None, m.group(1) if m else None


def main():
    repos = repo_sites()
    taken = {base for _, base, _ in repos}  # 같은 주소면 Pages 에서 레포 사이트가 이 레포 폴더를 가린다
    sites = repos + [s for s in local_sites() if s[1] not in taken]
    own = dict(zip(taken, pmap(own_sitemap, taken)))
    sitemaps = [f"{SITE}/{p}" for p in OWN_SITEMAPS] + sorted(v for v in own.values() if v)

    pages, skipped = [], []  # pages: (site, url, key, folder_lang, low)
    apps = dict(zip([s[1] for s in sites], pmap(lambda s: not own.get(s[1]) and is_app_site(s[1], s[2]), sites)))
    for name, base, files in sites:
        if own.get(base):
            continue
        if not apps[base]:
            skipped.append(name)
            continue
        for f, neutral in public_pages(files):
            lang, _ = split_lang(f)
            pages.append((name, url_of(base, f), base + neutral, lang, neutral.startswith(LOW)))

    results = {u: (why, lang) for u, why, lang in pmap(check, [p[1] for p in pages])}
    dropped = [(u, why) for u, (why, _) in results.items() if why]
    kept = [p for p in pages if not results[p[1]][0]]

    groups = {}  # 언어판 묶음: 언어 없는 경로 → {hreflang: url}
    for name, url, key, folder_lang, _ in kept:
        lang = results[url][1] or folder_lang
        alts = groups.setdefault(key, {})
        if lang and lang not in alts:
            alts[lang] = url
        if not folder_lang:
            alts["x-default"] = url

    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for name, url, key, _, low in kept:
        sm.append(f"<url><loc>{escape(url)}</loc><priority>{'0.3' if low else '0.8'}</priority>")
        alts = groups[key]
        if len([l for l in alts if l != "x-default"]) > 1:
            sm += [f'<xhtml:link rel="alternate" hreflang="{l}" href="{escape(u)}"/>' for l, u in alts.items()]
        sm.append("</url>")
    sm.append("</urlset>")
    (ROOT / "sitemap-apps.xml").write_text("\n".join(sm) + "\n")

    idx = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    idx += [f"<sitemap><loc>{escape(u)}</loc></sitemap>" for u in sitemaps]
    idx.append("</sitemapindex>")
    (ROOT / "sitemap.xml").write_text("\n".join(idx) + "\n")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")

    count = {}
    for p in kept:
        count[p[0]] = count.get(p[0], 0) + 1
    print(f"앱 사이트 {len(count)}곳 · URL {len(kept)}개 → sitemap-apps.xml")
    for name, n in sorted(count.items(), key=lambda x: x[0].lower()):
        print(f"  {name}: {n}")
    print(f"색인 sitemap.xml: {len(sitemaps)}개")
    for u in sitemaps:
        print(f"  {u}")
    print(f"뺀 URL {len(dropped)}개")
    for u, why in sorted(dropped):
        print(f"  {u}  ({why})")
    print(f"앱 사이트가 아니어서 건너뜀 {len(skipped)}곳: {', '.join(sorted(skipped, key=str.lower))}")


if __name__ == "__main__":
    main()
