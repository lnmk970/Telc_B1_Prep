/* Tick-boxes in front of every example e-mail (Schreiben) and every Teil-2 reading topic (Sprechen).
   Your ticks are stored in this browser (localStorage "telcB1Done"). Added by scripts/done/add.py. */
(function () {
  'use strict';
  var doc = document, KEY = 'telcB1Done';
  var page = decodeURIComponent(location.pathname).replace(/index\.html$/, '').replace(/^.*\/([^\/]+\/)$/, '$1');
  var SEL = /Schreiben/i.test(page) ? 'details.lt[id^="f-"],details.lt[id^="i-"]' : /Sprechen/i.test(page) ? 'details.lt[id^="n"],details.tc' : '';
  if (!SEL) return;
  var done = {};
  try { done = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) {}
  function save() { try { localStorage.setItem(KEY, JSON.stringify(done)); } catch (e) {} }
  function init() {
    var pairs = [].slice.call(doc.querySelectorAll('details.sbm[data-f]'));
    var items = [].slice.call(doc.querySelectorAll(SEL)).filter(function (d) { return d.querySelector(':scope > summary') && /^[a-z0-9_-]+$/i.test(d.id); });
    if (!items.length && !pairs.length) return;
    var st = doc.createElement('style');
    st.textContent = '.dn{display:inline-flex;align-items:center;margin:0 10px 0 0;cursor:pointer;vertical-align:middle}.dn input{width:20px;height:20px;accent-color:#1fa971;cursor:pointer;margin:0}' +
      'details.done>summary{background:#e6f4ea;border-radius:12px}details.done>summary b{color:#0b6b4a}' +
      '.dnn{display:inline-block;min-width:26px;margin:0 6px 0 0;padding:1px 6px;border-radius:7px;background:#14262b;color:#fff;font:800 .78rem "Segoe UI",system-ui,sans-serif;text-align:center}details.done .dnn{background:#0b6b4a}' +
      '.dnbar{background:#fff;border:1px solid #d5dcda;border-radius:12px;padding:12px 14px;margin:14px 0;font-family:"Segoe UI",system-ui,sans-serif}.dnh{display:block;font-size:1rem;margin-bottom:8px;color:#14262b}.dnh small{font-weight:400;color:#5b6b70;margin-left:6px;font-size:.8rem}' +
      '.dnr{display:grid;grid-template-columns:190px minmax(0,1fr) 120px;gap:10px;align-items:center;margin:6px 0;font-size:.85rem}.dnl{font-weight:600;color:#14262b}.dnt{display:block;height:14px;background:#e9edeb;border-radius:7px;overflow:hidden}.dnf{display:block;height:100%;width:0;border-radius:7px;transition:width .3s}.dnf.f{background:#1d4f7a}.dnf.i{background:#e07b00}.dnf.t{background:#1fa971}.dnf.a{background:#5b6b70}.dnv{font-weight:700;color:#14262b;text-align:right;white-space:nowrap}.dnx{margin:8px 0 0;font-size:.78rem;color:#5b6b70}' +
      '@media (max-width:640px){.dnr{grid-template-columns:1fr 100px;grid-template-areas:"l v" "t t"}.dnl{grid-area:l}.dnv{grid-area:v}.dnt{grid-area:t}}' +
      '.dnp{margin-left:auto;font:700 .72rem system-ui,sans-serif;color:#5b6b70;white-space:nowrap}' +
      '.dnc{margin:8px 2px;font:700 .85rem "Segoe UI",system-ui,sans-serif;color:#0b6b4a}.dnc button{margin-left:10px;border:1px solid #b9c5c2;background:#fff;border-radius:8px;padding:3px 9px;font:600 .8rem system-ui,sans-serif;cursor:pointer;color:#14262b}';
    doc.head.appendChild(st);
    var groups = [];
    items.forEach(function (d) {
      var k = page + d.id, sm = d.querySelector(':scope > summary'), own = sm.querySelector('.chk input');
      var gk = d.dataset.part || '';
      var g = groups.filter(function (x) { return x.parent === d.parentElement && x.gk === gk; })[0];
      if (!g) { g = { parent: d.parentElement, gk: gk, items: [], el: doc.createElement('p') }; g.el.className = 'dnc'; d.parentElement.insertBefore(g.el, d); groups.push(g); }
      g.items.push(d);
      var nn = doc.createElement('span'); nn.className = 'dnn'; nn.textContent = g.items.length; nn.title = 'Topic number';
      if (own) { sm.insertBefore(nn, own.parentNode); return; }          /* Sprechen topics already have their own tick-box */
      var lb = doc.createElement('label'); lb.className = 'dn'; lb.title = 'Mark as done';
      var cb = doc.createElement('input'); cb.type = 'checkbox'; cb.setAttribute('aria-label', 'done'); lb.appendChild(cb);
      lb.addEventListener('click', function (e) { e.stopPropagation(); });
      cb.addEventListener('change', function () {
        if (cb.checked) done[k] = 1; else delete done[k];
        d.classList.toggle('done', cb.checked); save(); count();
      });
      sm.insertBefore(lb, sm.firstChild); sm.insertBefore(nn, sm.firstChild);
      if (done[k]) { cb.checked = true; d.classList.add('done'); }
    });
    doc.addEventListener('change', function (e) { if (e.target && e.target.matches && e.target.matches('.chk input')) setTimeout(count, 0); });
    var byId = {}; items.forEach(function (d) { byId[d.id] = d; });
    function ticked(id) { return !!(byId[id] && byId[id].classList.contains('done')); }
    function setItem(id, v) {      /* tick / untick one separate example exactly as if you had clicked its box */
      var d = byId[id]; if (!d) return; var cb = d.querySelector(':scope > summary .dn input'); if (!cb || cb.checked === v) return;
      cb.checked = v; cb.dispatchEvent(new Event('change'));
    }
    var pg = { parent: pairs.length ? pairs[0].parentElement : null, items: pairs, el: doc.createElement('p') };
    if (pairs.length) { pg.el.className = 'dnc'; pg.parent.insertBefore(pg.el, pairs[0]); }
    pairs.forEach(function (d, n) {
      var sm = d.querySelector(':scope > summary');
      var nn = doc.createElement('span'); nn.className = 'dnn'; nn.textContent = n + 1; nn.title = 'Topic number';
      var lb = doc.createElement('label'); lb.className = 'dn'; lb.title = 'Ticked automatically when both the Sie and the du example are ticked';
      var cb = doc.createElement('input'); cb.type = 'checkbox'; cb.setAttribute('aria-label', 'done'); lb.appendChild(cb);
      lb.addEventListener('click', function (e) { e.stopPropagation(); });
      cb.addEventListener('change', function () { var v = cb.checked; setItem(d.dataset.f, v); setItem(d.dataset.i, v); });
      sm.insertBefore(lb, sm.firstChild); sm.insertBefore(nn, sm.firstChild);
      var tg = doc.createElement('span'); tg.className = 'dnp'; d._tg = tg; d._cb = cb; sm.appendChild(tg);
    });
    var syncPairs = function () {
      pairs.forEach(function (d) {
        var f = ticked(d.dataset.f), i = ticked(d.dataset.i), both = f && i;
        d._cb.checked = both; d.classList.toggle('done', both);
        var fn = byId[d.dataset.f] && byId[d.dataset.f].querySelector('.dnn'), inn = byId[d.dataset.i] && byId[d.dataset.i].querySelector('.dnn');
        d._tg.textContent = 'Sie ' + (fn ? fn.textContent : '?') + (f ? ' ✓' : '') + ' · du ' + (inn ? inn.textContent : '?') + (i ? ' ✓' : '');
      });
      if (pairs.length) { var n = pairs.filter(function (d) { return d.classList.contains('done'); }).length; pg.el.textContent = '✓ Done: ' + n + ' / ' + pairs.length + '   ·   Still to do: ' + (pairs.length - n) + '   (a topic is done when both the Sie and the du example are ticked)'; }
    };
    /* ---- overall progress card at the top of the Schreiben page ---- */
    var card = null, bars = {};
    var fIds = items.filter(function (d) { return /^f-/.test(d.id); }), iIds = items.filter(function (d) { return /^i-/.test(d.id); });
    if (fIds.length && iIds.length) {
      var topics = [], paired = {};
      pairs.forEach(function (d) { topics.push([d.dataset.f, d.dataset.i]); paired[d.dataset.f] = paired[d.dataset.i] = 1; });
      items.forEach(function (d) { if (!paired[d.id]) topics.push([d.id]); });
      var sec = doc.getElementById('telc');
      if (sec) {
        card = doc.createElement('div'); card.className = 'dnbar'; card.id = 'progress';
        var rows = [['f', 'Sie (formal) examples', fIds.length], ['i', 'du (informal) examples', iIds.length], ['t', 'Different topics covered', topics.length], ['a', 'All examples together', items.length]];
        card.innerHTML = '<b class="dnh">Your progress <small>tick the box in front of each example when you have read and practised it</small></b>' + rows.map(function (r) {
          return '<div class="dnr"><span class="dnl">' + r[1] + '</span><span class="dnt"><i class="dnf ' + r[0] + '"></i></span><span class="dnv" data-b="' + r[0] + '"></span></div>';
        }).join('') + '<p class="dnx">A topic counts as covered when all of its examples are ticked: topics with a Sie and a du e-mail need both, the others need one.</p>';
        sec.parentNode.insertBefore(card, sec);
        [].forEach.call(card.querySelectorAll('.dnr'), function (r) { bars[r.querySelector('.dnv').dataset.b] = { f: r.querySelector('.dnf'), v: r.querySelector('.dnv') }; });
      }
      var upd = function () {
        if (!card) return;
        var nf = fIds.filter(function (d) { return d.classList.contains('done'); }).length, ni = iIds.filter(function (d) { return d.classList.contains('done'); }).length;
        var nt = topics.filter(function (t) { return t.every(ticked); }).length, all = nf + ni;
        [['f', nf, fIds.length], ['i', ni, iIds.length], ['t', nt, topics.length], ['a', all, items.length]].forEach(function (x) {
          var pc = Math.round(100 * x[1] / x[2]); bars[x[0]].f.style.width = pc + '%'; bars[x[0]].v.textContent = x[1] + ' / ' + x[2] + '  (' + pc + '%)';
        });
      };
      var oldSync = syncPairs; syncPairs = function () { oldSync(); upd(); };
    }
    function count() {
      syncPairs();
      groups.forEach(function (g) {
        var n = g.items.filter(function (d) { return d.classList.contains('done'); }).length;
        g.el.textContent = '✓ Done: ' + n + ' / ' + g.items.length + '   ·   Still to do: ' + (g.items.length - n);
      });
    }
    count();
  }
  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', init); else init();
})();
