// メガメニュー。PC は横幅いっぱいのパネル、スマホは同じ中身の開閉式。HTML は tools/build-shell.py が入れる
(function () {
  var nav = document.getElementById('nav');
  var menu = document.getElementById('menu');
  var toggle = document.getElementById('nav-toggle');
  if (!nav || !menu || !toggle) return;
  var scrim = document.createElement('div');
  scrim.className = 'nav__scrim';
  nav.after(scrim);

  var tops = Array.from(menu.querySelectorAll('.menu__top'));
  var wide = matchMedia('(min-width: 861px)');
  var timer, openedAt = 0;
  function isOpen(t) { return t.getAttribute('aria-expanded') === 'true'; }

  function open(t) {
    clearTimeout(timer);
    if (t && !isOpen(t)) openedAt = Date.now();
    tops.forEach(function (x) {
      x.setAttribute('aria-expanded', String(x === t));
      x.parentNode.classList.toggle('is-open', x === t);
    });
    scrim.classList.toggle('is-on', !!t && wide.matches);
  }
  function setMenu(on) {
    menu.classList.toggle('is-on', on);
    toggle.setAttribute('aria-expanded', String(on));
    if (!on) open(null);
  }

  toggle.addEventListener('click', function () { setMenu(!menu.classList.contains('is-on')); });
  tops.forEach(function (t) {
    // マウスを重ねて開いた直後のクリックでは閉じない
    t.addEventListener('click', function () { open(isOpen(t) && Date.now() - openedAt > 500 ? null : t); });
    t.addEventListener('pointerenter', function (e) {
      if (e.pointerType !== 'mouse' || !wide.matches) return;
      clearTimeout(timer);
      timer = setTimeout(function () { open(t); }, 120);
    });
  });
  nav.addEventListener('pointerleave', function (e) {
    if (e.pointerType !== 'mouse' || !wide.matches) return;
    clearTimeout(timer);
    timer = setTimeout(function () { open(null); }, 220);
  });
  nav.addEventListener('pointerenter', function () { if (tops.some(isOpen)) clearTimeout(timer); });
  nav.addEventListener('focusout', function (e) {
    if (wide.matches && e.relatedTarget && !nav.contains(e.relatedTarget)) open(null);
  });
  scrim.addEventListener('click', function () { open(null); });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var t = tops.find(isOpen);
    if (t) { open(null); t.focus(); } else if (menu.classList.contains('is-on')) { setMenu(false); toggle.focus(); }
  });
  menu.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
  wide.addEventListener('change', function () { setMenu(false); });
})();
