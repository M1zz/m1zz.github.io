// 소개 페이지 방문 수 — 쿠키도, 바깥 스크립트도 없이 GoatCounter 에 한 번 알린다.
// 모든 앱 페이지가 이 파일 하나를 쓴다. 계정을 바꾸거나 끄려면 SITE 만 고친다(빈 글자면 아무것도 보내지 않는다).
//   방문   /Goldweek/en/            글 꼬리표는 ?ct= 또는 ?utm_campaign=
//   누름   store/Goldweek/en/       App Store 로 가는 단추
//   글     /go/goldweek/threads-0104  (go/ 의 넘김 쪽)
window.leeoVisit = (function () {
  var SITE = 'lee25';
  function send(path, isEvent) {
    if (!SITE || navigator.webdriver || !/github\.io$/.test(location.hostname)) return;
    var campaign = new URLSearchParams(location.search);
    campaign = campaign.get('utm_campaign') || campaign.get('ct') || '';
    var data = { p: path, t: document.title, r: document.referrer, s: [screen.width, screen.height, devicePixelRatio || 1],
                 e: !!isEvent, q: campaign && '?utm_campaign=' + campaign, rnd: Math.random().toString(36).slice(2, 7) };
    var url = 'https://' + SITE + '.goatcounter.com/count?' + Object.keys(data).filter(function (k) { return data[k]; })
      .map(function (k) { return k + '=' + encodeURIComponent(data[k]); }).join('&');
    if (!navigator.sendBeacon || !navigator.sendBeacon(url)) new Image().src = url;
  }
  if (!/^\/go\//.test(location.pathname)) {
    send(location.pathname);
    document.addEventListener('click', function (e) {
      if (e.target.closest && e.target.closest('a[href*="apps.apple.com"]')) send('store' + location.pathname, true);
    }, true);
  }
  return send;
})();
