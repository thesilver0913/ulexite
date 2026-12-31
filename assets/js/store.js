/* アプリストアの一覧（apps/index.html）と個別ページ（apps/<id>/index.html）。
   中身は公開中のカタログ store.json から描く。 */
(function () {
  var STORE_URL = 'https://thesilver0913.github.io/ulexite-store/v1/store.json';
  var CAT = { tools: 'ツール', info: '情報', media: 'メディア', other: 'その他' };
  var QUEST = { yes: '対応', no: '非対応', check: '要確認' };
  var LOADING = { none: 'なし', low: '少なめ', high: '多め' };
  // assets/img/apps/ に画像があるアイコンと画面。ないアプリは、カタログの絵と色を使う
  var ICONS = ['clock', 'weather', 'metar'];
  var SHOTS = {
    clock: [['clock-1', '世界時計'], ['clock-2', 'タイマー'], ['clock-3', 'ストップウォッチ']],
    weather: [['weather-1', '予報'], ['weather-2', '月']],
    metar: [['metar-1', '空港の気象']]
  };

  var S = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">';
  var NEXT = S + '<path d="M9 5l7 7-7 7"/></svg>', BACK = S + '<path d="M15 5l-7 7 7 7"/></svg>', CLOSE = S + '<path d="M6 6l12 12M18 6L6 18"/></svg>';

  var id = document.body.getAttribute('data-app-id');
  var grid = document.getElementById('store-grid'), root = document.getElementById('app-detail');
  var IMG = (id ? '../../' : '../') + 'assets/img/apps/';
  var apps = [], pre = [];

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function ja(o) { return o && (o.ja || o.en) || ''; }
  function link(u) { return /^https:\/\//.test(u || '') ? esc(u) : ''; }
  function rich(s) { return esc(s).replace(/`([^`]+)`/g, '<code>$1</code>'); }
  function own(a) { return pre.indexOf(a.id) >= 0; }
  function tile(a) {
    if (ICONS.indexOf(a.id) >= 0) return '<img class="tile" src="' + IMG + a.id + '.webp" width="256" height="256" alt="">';
    var c = /^#[0-9a-fA-F]{3,8}$/.test(a.color || '') ? a.color : '#16181b', u = link(a.iconUrl);
    return '<span class="tile tile--mark" style="background:' + c + '">' + (u ? '<img src="' + u + '" alt="">' : '') + '</span>';
  }

  /* 一覧 */
  function list() {
    grid.innerHTML = apps.map(function (a) {
      return '<div class="app">' + tile(a) + '<div><b><a href="' + esc(a.id) + '/index.html">' + esc(ja(a.name)) + '</a></b><p>' + esc(ja(a.summary)) + '</p></div>' +
        (own(a) ? '<span class="state">プリインストール</span>' : '<span class="pill" aria-hidden="true">入手</span>') + '</div>';
    }).join('');
    find();
  }
  function find() {
    var box = document.getElementById('find'), none = document.getElementById('find-none'), q = box.value.trim().toLowerCase(), any = false;
    document.querySelectorAll('.groups > section').forEach(function (g) {
      var n = 0;
      g.querySelectorAll('.app').forEach(function (r) {
        [r.querySelector('b a') || r.querySelector('b'), r.querySelector('p')].forEach(function (t) { mark(t, q); });
        r.hidden = !!q && !r.querySelector('mark');
        if (!r.hidden) n++;
      });
      g.hidden = !!q && !n;
      any = any || n > 0;
    });
    none.hidden = !q || any;
    none.textContent = none.hidden ? '' : '「' + box.value.trim() + '」に合うアプリはありません。';
  }
  function mark(el, q) {
    var s = el.textContent, i = q ? s.toLowerCase().indexOf(q) : -1;
    el.innerHTML = i < 0 ? esc(s) : esc(s.slice(0, i)) + '<mark>' + esc(s.slice(i, i + q.length)) + '</mark>' + esc(s.slice(i + q.length));
  }

  /* 個別ページ */
  function row(k, v) { return v ? '<div><dt>' + k + '</dt><dd>' + v + '</dd></div>' : ''; }
  function code(s) { return s ? '<code>' + esc(s) + '</code>' : ''; }
  function detail(a) {
    var name = esc(ja(a.name)), v = esc(a.version), mine = own(a), shots = SHOTS[a.id] || [], zip = link(a.url);
    var notes = ja(a.releaseNotes).split('\n').map(function (l) { return l.replace(/^- /, ''); }).filter(Boolean);
    document.title = ja(a.name) + ' — Ulexite アプリストア';
    root.innerHTML =
      '<a class="back" href="../index.html">' + BACK + 'アプリストア</a>' +
      '<div class="app-head">' + tile(a) + '<div><h1>' + name + '</h1><p>' + esc(a.author) + '</p></div><button type="button" class="btn" id="get">' + (mine ? '更新方法' : '入手') + '</button></div>' +
      (shots.length ? '<div class="shots" tabindex="0" role="group" aria-label="画面">' + shots.map(function (s) {
        return '<button type="button" data-src="' + IMG + s[0] + '.webp" data-alt="' + s[1] + 'の画面" aria-label="' + s[1] + 'の画面を拡大"><img src="' + IMG + s[0] + '.webp" alt="" width="1200" height="675"></button>';
      }).join('') + '</div><p class="small">画面はイメージです。</p>' : '') +
      '<p class="about">' + rich(ja(a.description) || ja(a.summary)) + '</p>' +
      '<div class="app-body">' +
      (notes.length ? '<section><h2>' + v + ' の変更</h2><ul class="panel notes">' + notes.map(function (n) { return '<li>' + rich(n) + '</li>'; }).join('') + '</ul></section>' : '') +
      '<section><h2>情報</h2><dl class="panel info">' + row('バージョン', v) + row('カテゴリ', esc(CAT[a.category] || a.category)) + row('Quest', esc(QUEST[a.quest] || a.quest)) +
      row('画像の読み込み', esc(LOADING[a.imageLoading] || a.imageLoading)) + row('必要な Ulexite TV', a.minUlexite ? esc(a.minUlexite) + ' 以降' : '') +
      row('クレジット', rich(ja(a.credits))) +
      '</dl><a class="panel report" href="../../contact/index.html">問題を報告' + NEXT + '</a>' +
      '<details class="dev"><summary>開発者向けの情報</summary><dl class="panel info">' + row('アプリ ID', code(a.id)) + row('パッケージ', code(a.package)) + row('SHA-256', code(a.sha256)) + '</dl></details></section></div>' +
      '<dialog class="sheet" aria-labelledby="sheet-title"><div class="sheet__in"><div class="sheet__app">' + tile(a) + '<h2 id="sheet-title">' + name + (mine ? 'を更新' : 'を入手') + '</h2></div>' +
      '<ol>' + (mine
        // VCC から入れたアプリは、Unity のアプリストアでは更新できない（本体だけを入れて、あとからアプリストアで足した場合はできる）
        ? '<li>VCC で「Ulexite ' + name + '」を更新</li><li>Unity で「Tools → Ulexite → テレビを作り直す」を選ぶ</li>'
        : '<li>Unity で「Tools → Ulexite → 設定」を開く</li><li>「アプリストア」で「' + name + '」をインストール</li>') +
      '<li>ワールドをもう一度アップロード</li></ol>' +
      (mine ? '<p class="small">Unity の「アプリストア」でインストールした場合は、「Tools → Ulexite → 設定」の「アプリストア」で「更新」を押します。</p>' : '') +
      '<button type="button" class="btn" data-close>閉じる</button>' + (zip ? '<a class="more" href="' + zip + '">zip をダウンロード</a>' : '') + '</div></dialog>' +
      '<dialog class="view" aria-label="画面"><button type="button" data-close aria-label="閉じる">' + CLOSE + '</button><img alt=""></dialog>';
    var sheet = root.querySelector('.sheet'), view = root.querySelector('.view'), big = view.querySelector('img');
    document.getElementById('get').addEventListener('click', function () { sheet.showModal(); });
    root.querySelectorAll('.shots button').forEach(function (b) {
      b.addEventListener('click', function () { big.src = b.dataset.src; big.alt = b.dataset.alt; view.showModal(); });
    });
    sheet.addEventListener('click', function (e) { if (e.target === sheet || e.target.closest('[data-close]')) sheet.close(); });
    view.addEventListener('click', function () { view.close(); });
  }

  if (grid) document.getElementById('find').addEventListener('input', find);

  fetch(STORE_URL, { cache: 'no-store' })
    .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
    .then(function (d) {
      var all = d.apps || [], core = all.filter(function (a) { return a.kind === 'core'; })[0] || {};
      pre = core.defaultApps || [];
      apps = all.filter(function (a) { return a.kind !== 'core'; });
      if (!apps.length) throw new Error('no apps');
      // 入手できるアプリを先に、その中は公式を先に、名前の順
      apps.sort(function (a, b) { return own(a) - own(b) || !!b.official - !!a.official || ja(a.name).localeCompare(ja(b.name), 'ja'); });
      if (grid) return list();
      var app = apps.filter(function (a) { return a.id === id; })[0];
      if (!app) throw new Error('not found');
      detail(app);
    })
    .catch(function () {
      var m = '<p class="store-error">アプリの情報を読み込めませんでした。時間をおいて、もう一度お試しください。</p>';
      if (grid) grid.innerHTML = m; else if (root) root.insertAdjacentHTML('beforeend', m);
    });
})();
