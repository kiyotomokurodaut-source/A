/* s48（2026-12-01）LINE導線モジュール
   * 初期hrefは https://lin.ee/VKV65IQ（JSが動かなくても必ずLINEに飛べる）
   * JSが動くときは、ページ/クラスタ別の文面を入れた oaMessage へ差し替える
   * [data-prefill] に、開く文面をそのまま表示する（プレビュー）
   * a[data-line-cta] のクリックを GA4 の line_click として送る
   * スマホの固定バーは、既存の .r27-sticky / .ks-line-fixed / .line-mobile-sticky を
     そのまま使う（二重に作らない）。無いページだけ .s48-bar を作る。
     閉じたら sessionStorage に記憶し、そのセッションでは再表示しない。 */
(function () {
  'use strict';

  var ADD = 'https://lin.ee/VKV65IQ';
  var OA = 'https://line.me/R/oaMessage/%40670gzfpd/?';
  var BAR_KEY = 's48-line-bar-closed';
  var DEFAULT_ASK = '今の状況で何から手を付けるか相談したいです。';
  var CLUSTER_ASK = {
    nantonaku: '今の塾を続けるか辞めるかを整理したいです。',
    naming: '同名の黒田塾が複数あり、このサイトの塾について確認したいです。'
  };

  function path() { return window.location.pathname || '/'; }

  function cluster() {
    var el = document.querySelector('[data-s48-line]');
    if (el && el.getAttribute('data-cluster')) return el.getAttribute('data-cluster');
    var p = path();
    if (p.indexOf('/nantonaku/') === 0) return 'nantonaku';
    if (p.indexOf('/about/naming') === 0) return 'naming';
    if (p.indexOf('/study-guides/') === 0) return 'study-guides';
    if (p.indexOf('/specialty/') === 0) return 'specialty';
    if (p.indexOf('/about/') === 0) return 'about';
    return 'site';
  }

  function slug() {
    return path().replace(/^\/+|\/+$/g, '').replace(/\//g, '-') || 'home';
  }

  function heading() {
    var h = document.querySelector('h1');
    return h ? h.textContent.replace(/\s+/g, ' ').trim() : '黒田塾';
  }

  function message() {
    var el = document.querySelector('[data-prefill]');
    var raw = el && (el.getAttribute('data-prefill-text') || '');
    if (raw) return raw;
    var c = cluster();
    return '黒田塾の「' + heading() + '」を読みました。' +
      (CLUSTER_ASK[c] || DEFAULT_ASK) +
      '\n#seo:' + c + '\n#page:' + slug();
  }

  function prefillHref() {
    return OA + encodeURIComponent(message());
  }

  // 1) プレビュー（この文面が入力済みで開きます）
  function renderPreview() {
    var els = document.querySelectorAll('[data-prefill]');
    if (!els.length) return;
    var msg = message();
    for (var i = 0; i < els.length; i++) {
      els[i].innerHTML = '';
      var lines = msg.split('\n');
      for (var j = 0; j < lines.length; j++) {
        if (j) els[i].appendChild(document.createElement('br'));
        els[i].appendChild(document.createTextNode(lines[j]));
      }
    }
  }

  // 2) LINEリンクの差し替え（静的ヒント文を持つ既存 oaMessage は尊重する）
  function rewriteLinks() {
    var href = prefillHref();
    var nodes = document.querySelectorAll(
      'a[data-s48-cta], a[data-line-cta], a.r27-sticky, a.ks-line-fixed');
    for (var i = 0; i < nodes.length; i++) {
      var a = nodes[i];
      var cur = a.getAttribute('href') || '';
      if (cur.indexOf('oaMessage') >= 0 && !a.hasAttribute('data-s48-cta')) continue;
      if (cur.indexOf('lin.ee') < 0 && cur.indexOf('oaMessage') < 0) continue;
      a.setAttribute('href', href);
      // どのクラスタ・ページからのクリックかを、後から確認できるように残す
      a.setAttribute('data-cta-cluster', cluster());
      a.setAttribute('data-cta-slug', slug());
    }
  }

  // 3) LINEクリックの計測
  //    analytics-r28.js が同じ line_click を送るページでは、二重計上を避けて
  //    既存の計測に任せ、リンクに cluster / slug を付けるだけにする。
  //    GA4タグだけでanalytics-r28.jsが無いページでは、このフックが送る。
  function hasAnalytics() {
    return !!document.querySelector('script[src*="analytics-r28"]');
  }

  function track() {
    document.addEventListener('click', function (e) {
      var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
      if (!a) return;
      var href = a.getAttribute('href') || '';
      if (href.indexOf('lin.ee') < 0 && href.indexOf('line.me') < 0) return;
      var name = a.getAttribute('data-s48-cta') ? 's48' :
        (a.getAttribute('data-line-cta') || 'line');
      if (hasAnalytics()) return;
      if (typeof window.gtag === 'function') {
        window.gtag('event', 'line_click', {
          event_category: 'line',
          cluster: cluster(),
          slug: slug(),
          position: name,
          link_url: href,
          transport_type: 'beacon'
        });
      }
    }, true);
  }

  // 4) 固定バー（既存があれば統合、無ければ作る）
  function existingBar() {
    return document.querySelector('.r27-sticky') ||
      document.querySelector('.ks-line-fixed') ||
      document.querySelector('.line-mobile-sticky');
  }

  function dismissed() {
    try { return window.sessionStorage.getItem(BAR_KEY) === '1'; } catch (err) { return false; }
  }

  function remember() {
    try { window.sessionStorage.setItem(BAR_KEY, '1'); } catch (err) { /* 無視 */ }
  }

  function closeButton(bar) {
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 's48-bar-close';
    btn.setAttribute('aria-label', 'LINE相談バーを閉じる');
    btn.innerHTML = '&times;';
    btn.addEventListener('click', function () {
      bar.style.display = 'none';
      btn.style.display = 'none';
      document.body.classList.remove('s48-bar-on');
      remember();
    });
    document.body.appendChild(btn);
    return btn;
  }

  function setupBar() {
    // 法務・プライバシーは固定バーを置かない（r27の方針を引き継ぐ）
    if (/^\/(privacy|legal|materials\/terms)\//.test(path())) return;
    var bar = existingBar();
    if (!bar) {
      bar = document.createElement('a');
      bar.className = 's48-bar r27-sticky';
      bar.href = ADD;
      bar.target = '_blank';
      bar.rel = 'noopener';
      bar.setAttribute('data-line-cta', 's48-bar-' + slug());
      bar.innerHTML = '<span class="r27-sticky-main">LINEで無料相談（登録1分）</span>' +
        '<span class="r27-sticky-sub">東大卒が直接返信・勧誘なし</span>';
      document.body.appendChild(bar);
    }
    bar.classList.add('s48-bar');
    bar.setAttribute('href', prefillHref());
    var btn = closeButton(bar);
    if (dismissed()) {
      bar.style.display = 'none';
      btn.style.display = 'none';
      return;
    }
    document.body.classList.add('s48-bar-on');
  }

  // 5) /shindan/ の診断結果を、固定バーの文面へ引き継ぐ（既存ページを壊さない）
  function shindanLink() {
    var result = document.getElementById('sd-result');
    if (!result || !window.MutationObserver) return;
    var apply = function () {
      var a = result.querySelector('a[href*="oaMessage"]');
      if (!a) return;
      var href = a.getAttribute('href');
      var bar = existingBar();
      if (bar) bar.setAttribute('href', href);
      var links = document.querySelectorAll('a[data-s48-cta]');
      for (var i = 0; i < links.length; i++) links[i].setAttribute('href', href);
    };
    new window.MutationObserver(apply).observe(result, { childList: true, subtree: true });
    apply();
  }

  function init() {
    renderPreview();
    rewriteLinks();
    track();
    setupBar();
    shindanLink();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
