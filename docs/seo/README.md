# 검색 답변 페이지 (howto)

사람들이 구글에 치는 질문 하나에 한 페이지로 답하고, 끝에 그 일을 더 빨리 해 주는 내 앱을 소개한다.
주 2~3개씩 늘린다.

- 주소: `https://m1zz.github.io/howto/<언어>/<slug>/` (언어별 목록: `/howto/ko/` · `/howto/en/` · `/howto/ja/` · `/howto/vi/` · `/howto/zh-Hans/` · `/howto/es/`)
- 원본: `howto/_content/<slug>.json` — HTML 은 손으로 고치지 않는다
- 만드는 것: `python3 scripts/build_howto.py` → 페이지 · 언어별 목록 · `howto/sitemap.xml`
- 사이트 전체 sitemap: `python3 scripts/build_sitemaps.py` → 색인 `sitemap.xml`(howto · 앱 소개 페이지 · 레포별 sitemap) · `sitemap-apps.xml` · `robots.txt`. 새 앱 사이트가 생기면 다시 돌린다.

## 새 페이지 하나 더하기

1. **질문 고르기.** 구글 자동완성으로 실제로 치는 말인지 본다.
   `curl -s "https://suggestqueries.google.com/complete/search?client=firefox&hl=ko&q=아이폰+와이파이"`
   앱이 진짜로 푸는 문제이고, 지금 1페이지 답이 부실한(오래됐거나 광고뿐인) 질문이 좋다.
2. **사실 확인.** 앱 기능은 그 앱 레포의 `APPSTORE.md` 와 코드에서 확인한다. 앱에 없는 기능은 쓰지 않는다.
   iOS 메뉴 이름 · 지원 버전은 Apple 지원 문서로 확인한다.
3. **JSON 쓰기.** 비슷한 파일 하나를 복사해 `howto/_content/<slug>.json` 으로 저장한다. slug 는 영어 소문자-하이픈, 언어가 달라도 같다.
   - `app`: `apps.json` 의 키 (새 앱이면 `apps.json` 에 먼저 더한다)
   - `related`: 서로 이어 줄 다른 slug (같은 언어에 있는 것만 링크된다)
   - `langs.<ko|en|ja|vi|zh-Hans|es>`: `title`(검색 결과 제목) · `description`(150자 안팎) · `h1` · `answer`(첫 화면에서 바로 답) ·
     `steps`(앱 없이도 되는 순서) · `sections` · `app`(더 빠른 방법) · `app_note` · `faq`
   - 언어는 그 앱이 지원하는 것만. 기계번역하지 않고 그 나라 메뉴 이름으로 쓴다.
4. **만들고 확인.** `python3 scripts/build_howto.py` → 브라우저로 `howto/ko/<slug>/index.html` 을 열어 본다.
5. **커밋 · 푸시** (`master`). 1~2분 뒤 `curl -s -o /dev/null -w '%{http_code}' https://m1zz.github.io/howto/ko/<slug>/` 가 200 이면 끝.

## 지킬 것

- **앱 없이도 쓸모 있는 글.** 순서만 따라 해도 문제가 풀려야 한다. 앱은 끝의 '더 빠른 방법' 한 칸.
- **정직하게.** 없는 기능 · 가짜 후기 · 별점 · 키워드 반복 금지. 건강 · 의료 글은 출처를 달고 "의료 조언 아님" 을 적는다.
- **스토어 링크**는 스크립트가 `ct=seo-<slug>` 를 붙여 만든다. App Store Connect ▸ 앱 분석에서 캠페인별로 보려면
  `apps.json` 의 `pt` 에 제공자 토큰(App Analytics ▸ 캠페인 링크 만들기에서 보이는 `pt=` 숫자)을 넣고 다시 빌드한다.
- JSON-LD(HowTo · FAQPage · SoftwareApplication) 와 hreflang · canonical · OG 는 스크립트가 넣는다.
  구글은 HowTo · FAQ 리치 결과를 대부분 보여 주지 않지만, 내용 이해에는 쓰인다.

## 처음 한 번 (사람)

Google Search Console 에 `https://m1zz.github.io/` 를 등록하고 `sitemap.xml`(색인) 을 제출한다.
(robots.txt 에도 sitemap 이 적혀 있어 결국 찾아가지만, 제출하면 빠르고 노출 · 클릭을 볼 수 있다.)
