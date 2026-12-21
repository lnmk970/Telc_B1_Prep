/* Left-hand page index for every page. Built from the headings that are really on the page, using the same names.
   Added by scripts/toc/add.py (one <script src="…toc.js" defer> per page). No data of its own. */
(function () {
  'use strict';
  if (window.self !== window.top) return;           // inside an iframe: the outer page has its own navigation
  var doc = document, path = decodeURIComponent(location.pathname);
  var WIDE = 1180;                                    // px: fixed sidebar from this width, drawer below
  var uid = 0, sig = '', timer = null, items = [], active = -1, railMode = false;

  function el(tag, cls, txt) { var e = doc.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  function isHidden(n) {
    for (var p = n; p && p !== doc.body; p = p.parentElement) {
      if (p.hasAttribute('hidden')) return true;
      var d = p.nodeType === 1 && getComputedStyle(p).display;
      if (d === 'none') return true;
    }
    return false;
  }
  function label(h) {
    var c = h.cloneNode(true);
    [].forEach.call(c.querySelectorAll('small,.en,[lang=en],.pill,.sc,button,.badge,.wc,svg,input,select,label,.chk'), function (x) { x.remove(); });
    [].forEach.call(c.querySelectorAll('*'), function (x) { x.insertAdjacentText('beforebegin', ' '); x.insertAdjacentText('afterend', ' '); });
    var t = c.textContent.replace(/\s+/g, ' ').trim();
    return t.length > 80 ? t.slice(0, 77) + '…' : t;
  }
  function slug(t) { return t.toLowerCase().replace(/[^a-z0-9äöüß]+/g, '-').replace(/^-|-$/g, '').slice(0, 40) || 'abschnitt'; }
  function ensureId(h, t) {
    if (h.id) return h.id;
    var base = 'ix-' + slug(t), id = base, n = 1;
    while (doc.getElementById(id)) id = base + '-' + (++n);
    h.id = id; return id;
  }
  function inSkipped(h) {
    return !!h.closest('.toc, .rail, #homebtn, #backbtn, dialog, [aria-hidden=true], template, .lang-hidden');
  }

  /* ---------- pages whose sections are not headings ---------- */
  var RULES = [
    { re: /\/Geschichten(\/index\.html)?$/, l1: '.lv', l2: 'a.card',
      t2: function (n) { var b = n.querySelector('.n'), t = n.querySelector('.t'); return (b ? b.textContent.trim() + ' · ' : '') + (t ? t.textContent.trim() : ''); } },
    { re: /\/Plan\d+(\/index\.html)?$/, l1: 'h2.ph', l2: 'article.day',
      t2: function (n) { var b = n.querySelector('header b'), d = n.querySelector('.dt'); return (b ? b.textContent.trim() : '') + (d ? ' · ' + d.textContent.trim() : ''); } }
  ];
  function custom() {
    for (var r = 0; r < RULES.length; r++) {
      var R = RULES[r]; if (!R.re.test(path)) continue;
      var ns = [].slice.call(doc.querySelectorAll(R.l1 + ',' + R.l2)).filter(function (n) { return !isHidden(n); }), out = [];
      ns.forEach(function (n) {
        var is1 = n.matches(R.l1), t = is1 ? label(n) : R.t2(n);
        if (t) out.push({ h: n, t: t, l: is1 || !out.length ? 1 : 2 });
      });
      if (out.length >= 2) return out;
    }
    return null;
  }

  /* ---------- collect headings ---------- */
  function collect(root) {
    root = root || doc;
    var cu = custom(); if (cu) return cu;
    var all = [].slice.call(root.querySelectorAll('h2, h3')).filter(function (h) { return !inSkipped(h) && !isHidden(h) && label(h); });
    var h2 = all.filter(function (h) { return h.tagName === 'H2'; });
    var h3 = all.filter(function (h) { return h.tagName === 'H3'; });
    var sh = h3.filter(function (h) { return h.classList.contains('sh'); });
    var subs = sh.length ? sh : h3;
    var top = h2.length ? h2 : subs, out = [];
    if (!h2.length) subs = [];
    var all2 = top.concat(subs).sort(function (a, b) { return (a.compareDocumentPosition(b) & 4) ? -1 : 1; });
    var cur = null;
    all2.forEach(function (h) {
      var t = label(h), lvl = top.indexOf(h) > -1 ? 1 : 2;
      if (lvl === 2 && !cur) lvl = 1;
      var it = { h: h, t: t, l: lvl };
      out.push(it); if (lvl === 1) cur = it;
    });
    /* collapsible cards (e.g. the 20 grammar topics, the Teil 1 topics): list the card titles under the nearest heading */
    var sums = [].slice.call(root.querySelectorAll('details > summary')).filter(function (m) { return !inSkipped(m) && !isHidden(m.parentElement) && label(m); });
    if (sums.length) {
      var res = [], lastTop = -1;
      var tops = out.map(function (o, i) { return o.l === 1 ? i : -1; }).filter(function (i) { return i > -1; });
      var take = {};                                    // heading index -> card summaries that belong to it
      tops.forEach(function (ti, k) {
        var it = out[ti], nx = tops[k + 1] != null ? out[tops[k + 1]] : null;
        var inside = sums.filter(function (m) { return (it.h.compareDocumentPosition(m) & 4) && (!nx || (nx.h.compareDocumentPosition(m) & 2)); });
        if (inside.length < 3 || inside.length > 40) return;
        // attach each card to the last heading before it (a level-2 heading if there is one, else the level-1 heading)
        var range = out.slice(ti, nx ? tops[k + 1] : out.length);
        inside.forEach(function (m) {
          var owner = ti;
          range.forEach(function (r, ri) { if ((r.h.compareDocumentPosition(m) & 4)) owner = ti + ri; });
          (take[owner] = take[owner] || []).push(m);
        });
      });
      out.forEach(function (it, i) {
        res.push(it);
        (take[i] || []).forEach(function (m) {
          var b = m.querySelector('b'), t = b ? label(b) : label(m);
          if (t) res.push({ h: m, t: t, l: it.l === 1 ? 2 : 3 });
        });
      });
      out = res;
    }
    return out;
  }

  /* ---------- UI ---------- */
  var nav, btn, list;
  function css() {
    if (doc.getElementById('toc-css')) return;
    var s = el('style'); s.id = 'toc-css';
    s.textContent =
      'h2,h3,.lv,article.day,a.card,details.tp{scroll-margin-top:68px}' +
      '.toc{position:fixed;z-index:2147482000;top:0;left:0;bottom:0;width:250px;background:#fff;color:#14262b;border-right:1px solid #d5dcda;box-shadow:2px 0 10px rgba(0,0,0,.06);display:flex;flex-direction:column;font:14px/1.35 "Segoe UI",system-ui,sans-serif;transform:translateX(-102%);transition:transform .2s}' +
      '.toc.open{transform:none}' +
      '.toc-h{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:12px 14px 8px;border-bottom:3px solid #ffd400;font-weight:800;font-size:15px}' +
      '.toc-h button{border:0;background:#f0ece0;border-radius:6px;width:28px;height:28px;font-size:16px;cursor:pointer;color:#14262b}' +
      '.toc ol,.toc ul{list-style:none;margin:0;padding:0}.toc-b{overflow:auto;padding:6px 0 140px;flex:1}' +
      '.toc a{display:block;color:inherit;text-decoration:none;padding:6px 14px 6px 16px;border-left:4px solid transparent;overflow-wrap:anywhere}' +
      '.toc a:hover{background:#f5f2e4}' +
      '.toc .l1>a{font-weight:700}.toc .l2>a{padding-left:30px;font-size:13px;color:#33474c}.toc .l3>a{padding-left:44px;font-size:12.5px;color:#4a5d62}' +
      '.toc li.on>a{border-left-color:#ffd400;background:#fff8cc}.toc li.sel>a{border-left-color:#ffd400}' +
      '.toc .sub{display:none}.toc li.open>.sub,.toc.all .sub{display:block}' +
      '.toc-btn{position:fixed;z-index:2147481900;right:12px;bottom:70px;height:42px;padding:0 15px;border:0;border-radius:21px;background:#14262b;color:#fff;font:700 14px "Segoe UI",system-ui,sans-serif;box-shadow:0 2px 10px rgba(0,0,0,.35);cursor:pointer}' +
      '.toc-btn:hover{background:#0e5a5a}' +
      '@media (min-width:' + WIDE + 'px){body.has-toc{padding-left:250px!important;box-sizing:border-box}body.has-toc #homebtn,body.has-toc #backbtn{left:258px!important}.toc{transform:none}.toc-btn,.toc-h button{display:none}}' +
      '@media print{.toc,.toc-btn{display:none!important}body.has-toc{padding-left:0!important}}' +
      /* day pages: sub-links inside the existing rail */
      '.rail .rsub{margin:0 0 6px;padding:0;list-style:none}.rail .rsub li{margin:0}.rail .rsub a{display:block;padding:3px 0 3px 32px;font-size:.82rem;line-height:1.3;color:inherit;text-decoration:none;opacity:.85}.rail .rsub a:before{display:none}.rail .rsub a:hover{text-decoration:underline;opacity:1}';
    doc.head.appendChild(s);
  }
  function build() {
    nav = el('nav', 'toc'); nav.setAttribute('aria-label', 'Inhalt dieser Seite');
    var h = el('div', 'toc-h'); h.appendChild(el('span', '', 'Inhalt'));
    var x = el('button', '', '✕'); x.type = 'button'; x.setAttribute('aria-label', 'Inhalt schließen');
    x.onclick = function () { nav.classList.remove('open'); };
    h.appendChild(x);
    var b = el('div', 'toc-b'); list = el('ol'); b.appendChild(list);
    nav.appendChild(h); nav.appendChild(b); doc.body.appendChild(nav);
    btn = el('button', 'toc-btn', '☰ Inhalt'); btn.type = 'button'; btn.setAttribute('aria-label', 'Inhalt dieser Seite');
    btn.onclick = function () { nav.classList.toggle('open'); };
    doc.body.appendChild(btn);
    doc.addEventListener('click', function (e) {
      if (!nav.classList.contains('open') || innerWidth >= WIDE) return;
      if (!e.target.closest('.toc') && !e.target.closest('.toc-btn')) nav.classList.remove('open');
    });
  }
  function go(it) {
    var h = it.h;
    for (var p = h.parentElement; p; p = p.parentElement) if (p.tagName === 'DETAILS' && !p.open) p.open = true;
    h.scrollIntoView({ behavior: 'smooth', block: 'start' });
    if (innerWidth < WIDE) nav.classList.remove('open');
    setActive(items.indexOf(it));
  }
  function render() {
    list.textContent = '';
    var total = items.length, groups = items.filter(function (i) { return i.l === 1; }).length, many = total > 45 && groups > 2;
    var l1 = null, l2 = null;
    function sub(li) { var ul = li.querySelector(':scope > .sub'); if (!ul) { ul = el('ul', 'sub'); li.appendChild(ul); } return ul; }
    items.forEach(function (it, idx) {
      var li = el('li', 'l' + it.l), a = el('a', '', it.t);
      a.href = '#' + it.h.id;
      a.onclick = function (e) { e.preventDefault(); go(it); };
      li.appendChild(a); it.li = li;
      if (it.l === 1) { list.appendChild(li); l1 = li; l2 = null; it.parent = null; }
      else if (it.l === 2) { if (l1) { sub(l1).appendChild(li); it.parent = l1; } else { list.appendChild(li); } l2 = li; }
      else { var host = l2 || l1; if (host) { sub(host).appendChild(li); it.parent = host; } else list.appendChild(li); }
    });
    if (!many) nav.classList.add('all'); else nav.classList.remove('all');
  }
  function setActive(i) {
    if (i === active) return; active = i;
    [].forEach.call(nav.querySelectorAll('li.on,li.open'), function (n) { n.classList.remove('on', 'open'); });
    if (i < 0 || !items[i]) return;
    var it = items[i]; it.li.classList.add('on'); it.li.classList.add('open');
    for (var p = it.li.parentElement; p && p !== nav; p = p.parentElement) if (p.tagName === 'LI') p.classList.add('open');
    var b = nav.querySelector('.toc-b'), r = it.li.getBoundingClientRect(), br = b.getBoundingClientRect();
    if (r.top < br.top + 30 || r.bottom > br.bottom - 30) b.scrollTop += r.top - br.top - br.height / 3;
  }
  var tick = false;
  function spy() {
    if (tick) return; tick = true;
    requestAnimationFrame(function () {
      tick = false;
      var y = 110, k = -1;
      for (var i = 0; i < items.length; i++) { var r = items[i].h.getBoundingClientRect(); if (r.top <= y) k = i; else break; }
      setActive(k);
    });
  }

  /* ---------- day pages: add sub-links to the existing rail ---------- */
  function enrichRail(rail) {
    if (rail.dataset.tocDone === '1') return;
    var n = 0;
    [].forEach.call(rail.querySelectorAll('li > a[href^="#"]'), function (a) {
      var sec = doc.getElementById(a.getAttribute('href').slice(1));
      if (!sec) return;
      var hs = [].filter.call(sec.querySelectorAll('h3'), function (h) { return !h.closest('[lang=en], .len, .en') && !isHidden(h) && label(h); });
      if (!hs.length) return;
      var ul = el('ul', 'rsub');
      hs.forEach(function (h) {
        var t = label(h), li = el('li'), l = el('a', '', t); l.href = '#' + ensureId(h, t);
        l.onclick = function (e) { e.preventDefault(); h.scrollIntoView({ behavior: 'smooth', block: 'start' }); };
        li.appendChild(l); ul.appendChild(li); n++;
      });
      a.parentElement.appendChild(ul);
    });
    rail.dataset.tocDone = '1';
  }

  /* ---------- main ---------- */
  function refresh() {
    var rail = doc.querySelector('nav.rail');
    if (rail && /\/D\d+_/.test(path)) { enrichRail(rail); return; }
    var list0 = collect();
    var s = list0.map(function (i) { return i.l + i.t + (i.h.id || ''); }).join('|');
    if (s === sig) return;
    sig = s;
    if (list0.length < 2) { items = []; if (nav) { nav.style.display = 'none'; btn.style.display = 'none'; doc.body.classList.remove('has-toc'); } return; }
    css(); if (!nav) build();
    nav.style.display = ''; btn.style.display = '';
    items = list0; items.forEach(function (it) { ensureId(it.h, it.t); });
    doc.body.classList.add('has-toc');
    active = -2; render(); spy();
  }
  function later() { clearTimeout(timer); timer = setTimeout(refresh, 250); }
  function start() {
    css(); refresh();
    new MutationObserver(function (ms) {
      for (var i = 0; i < ms.length; i++) { var t = ms[i].target; if (t.nodeType === 1 && t.closest && t.closest('.toc, .toc-btn')) continue; later(); return; }
    }).observe(doc.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden', 'open', 'style'] });
    addEventListener('hashchange', later); addEventListener('resize', spy);
    addEventListener('scroll', spy, { passive: true });
    setTimeout(refresh, 700); setTimeout(refresh, 2000);
  }
  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', start); else start();
})();
