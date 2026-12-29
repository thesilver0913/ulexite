(function () {
  var STORE_URL = 'https://thesilver0913.github.io/ulexite-store/v1/store.json';
  var CAT = { tools: 'ツール', info: '情報', media: 'メディア', other: 'その他' };

  var grid = document.getElementById('store-grid');

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function color(c) { return /^#[0-9a-fA-F]{3,8}$/.test(c || '') ? c : '#16181b'; }
  function ja(obj) { return obj && (obj.ja || obj.en) || ''; }
  function catName(c) { return CAT[c] || c || 'アプリ'; }
  function icon(a) {
    return a.iconUrl
      ? '<img src="' + esc(a.iconUrl) + '" alt="" loading="lazy">'
      : '';
  }

  function appCard(a) {
    return '<a class="store-card" href="' + esc(a.id) + '/">' +
      '<span class="store-card__icon" style="background:' + color(a.color) + '">' + icon(a) + '</span>' +
      '<h3>' + esc(ja(a.name)) + '</h3>' +
      '<p>' + esc(ja(a.summary)) + '</p>' +
      '<span class="store-card__meta"><span class="store-card__cat">' + esc(catName(a.category)) + '</span>' +
      '<span class="store-pill">v' + esc(a.version) + '</span></span>' +
    '</a>';
  }

  function render(data) {
    var apps = (data.apps || []).filter(function (a) { return a.kind !== 'core'; });
    if (!apps.length) throw new Error('no apps');
    // 棚は 1 つ（2026-12-21）。公式のアプリを先に、その中は名前の順
    apps.sort(function (a, b) {
      if (!!a.official !== !!b.official) return a.official ? -1 : 1;
      return ja(a.name).localeCompare(ja(b.name), 'ja');
    });
    if (grid) grid.innerHTML = apps.map(appCard).join('');
  }

  fetch(STORE_URL, { cache: 'no-store' })
    .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
    .then(render)
    .catch(function () {
      if (grid) grid.innerHTML = '<p class="store-error">アプリの一覧を読み込めませんでした。時間をおいて、もう一度お試しください。</p>';
    });
})();
