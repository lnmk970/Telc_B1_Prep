/* B1 dictionary: select any text on any page -> "Add to B1 dictionary" -> German + English meaning.
   Meanings are hidden as **** until you reveal them. Book button at the bottom right opens a small window; maximise for the full list.
   Words are stored in this browser (localStorage key "telcB1Dict"), shared by all pages of the site.
   Meaning suggestions: 1) the site's own Wortschatz list, 2) the English line under a selected example sentence,
   3) an online translation (MyMemory, only when you press Add / Translate; check it), 4) you type it.
   Added by scripts/dict/add.py (one <script src="…dict.js" defer> per page). */
(function () {
  'use strict';
  if (window.__b1dict) return; window.__b1dict = true;
  var doc = document, KEY = 'telcB1Dict', MAXSEL = 300;
  var base = (function () { var s = doc.currentScript; if (s && s.src) return s.src.replace(/dict\.js(\?.*)?$/, ''); return ''; })();
  var mem = null;

  /* ---------- storage ---------- */
  function load() {
    try { var r = JSON.parse(localStorage.getItem(KEY) || '[]'); return Array.isArray(r) ? r : []; } catch (e) { return mem || []; }
  }
  function save(a) { mem = a; try { localStorage.setItem(KEY, JSON.stringify(a)); } catch (e) {} }
  function norm(t) { return t.toLowerCase().replace(/\s+/g, ' ').trim(); }
  function uid() { return Date.now().toString(36) + Math.random().toString(36).slice(2, 6); }

  /* ---------- helpers ---------- */
  function el(tag, cls, txt) { var e = doc.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }
  var BOOK = '<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="currentColor" d="M5 3h12a2 2 0 0 1 2 2v13.5a.5.5 0 0 1-.5.5H7a1 1 0 0 0 0 2h11.5a.5.5 0 0 1 0 1H7a3 3 0 0 1-3-3V4a1 1 0 0 1 1-1zm1 2v11.2A3 3 0 0 1 7 16h10V5H6zm2 2h6v1.6H8V7zm0 3h6v1.6H8V10z"/></svg>';

  /* ---------- Wortschatz lookup (the site's own word list, loaded only when needed) ---------- */
  var vocab = null, vocabP = null;
  function loadVocab() {
    if (vocab) return Promise.resolve(vocab);
    if (vocabP) return vocabP;
    vocabP = fetch(base + 'Wortschatz/data.js').then(function (r) { if (!r.ok) throw 0; return r.text(); }).then(function (t) {
      var V = (new Function(t + ';return V;'))(), m = {};
      V.forEach(function (r) {
        var lem = r[1].split(' – ')[0].split(',')[0].trim();
        [lem, r[2]].forEach(function (k) { if (k) { k = norm(k); if (!m[k]) m[k] = r; } });
      });
      vocab = m; return m;
    }).catch(function () { vocab = {}; return vocab; });
    return vocabP;
  }
  function lookupVocab(text) {
    return loadVocab().then(function (m) {
      var k = norm(text).replace(/^(der|die|das|ein|eine|einen|einem|einer|den|dem|des)\s+/, '').replace(/[.,;:!?„“"()]+$/g, '').replace(/^[„“"(]+/, '');
      var r = m[k] || m[k.replace(/^sich\s+/, '')];
      if (!r) return null;
      var note = (r[0] ? r[0] + ' ' : '') + r[1].split(' – ')[0] + (r[2] ? ' · Pl. ' + r[2] : '') + (r[4] === 'v' ? ' (verb)' : r[4] === 'adj' ? ' (adj.)' : r[4] === 'adv' ? ' (adv.)' : '');
      return { en: r[3], note: note, src: 'From the Wortschatz list' };
    });
  }

  /* ---------- online translation (fallback) ---------- */
  function translateOnline(text) {
    var ctl = ('AbortController' in window) ? new AbortController() : null, to = setTimeout(function () { if (ctl) ctl.abort(); }, 6000);
    return fetch('https://api.mymemory.translated.net/get?langpair=de|en&q=' + encodeURIComponent(text), ctl ? { signal: ctl.signal } : {})
      .then(function (r) { return r.json(); }).then(function (j) {
        clearTimeout(to);
        var t = j && j.responseData && j.responseData.translatedText;
        if (!t || /MYMEMORY WARNING|INVALID/i.test(t)) return null;
        return { en: t, src: 'Online translation (please check it)' };
      }).catch(function () { clearTimeout(to); return null; });
  }

  /* ---------- the English line printed under a selected sentence on the page ---------- */
  function pairedEnglish(range, text) {
    try {
      var n = range.commonAncestorContainer; n = n.nodeType === 1 ? n : n.parentElement;
      var de = n && n.closest && n.closest('p.de,li.de,.de,.ex');
      if (!de) return null;
      var full = de.textContent.replace(/\s+/g, ' ').trim(), sel = text.replace(/\s+/g, ' ').trim();
      if (sel.length < full.length * 0.8) return null;
      var nx = de.nextElementSibling;
      if (nx && (nx.classList.contains('en') || nx.getAttribute('lang') === 'en')) return { en: nx.textContent.replace(/\s+/g, ' ').trim(), src: 'English line from this page' };
      var en = de.querySelector(':scope > .en,:scope > [lang=en]');
      if (en) return { en: en.textContent.replace(/\s+/g, ' ').trim(), src: 'English line from this page' };
    } catch (e) {}
    return null;
  }

  /* ---------- UI ---------- */
  var root, fab, badge, mini, big, pop, dlg, toast, revealAll = false, shown = {}, selText = '', selRange = null, tmr = null;
  function css() {
    if (doc.getElementById('b1d-css')) return;
    var s = el('style'); s.id = 'b1d-css';
    s.textContent =
      '#b1d-root,#b1d-root *{box-sizing:border-box;font-family:"Segoe UI",system-ui,sans-serif}' +
      '#b1d-root{position:fixed;z-index:2147483000;left:0;top:0;width:0;height:0}' +
      '.b1d-fab{position:fixed;right:12px;bottom:14px;width:48px;height:48px;border-radius:50%;border:0;background:#14262b;color:#ffd400;box-shadow:0 2px 10px rgba(0,0,0,.4);cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0}' +
      '.b1d-fab:hover{background:#0e5a5a}.b1d-badge{position:absolute;top:-4px;right:-4px;min-width:20px;height:20px;border-radius:10px;background:#ffd400;color:#14262b;font:800 11px/20px system-ui,sans-serif;text-align:center;padding:0 5px}' +
      '.b1d-pop{position:fixed;display:none;background:#14262b;color:#fff;border:0;border-radius:18px;padding:8px 14px;font:700 13px system-ui,sans-serif;box-shadow:0 3px 12px rgba(0,0,0,.4);cursor:pointer;white-space:nowrap}' +
      '.b1d-pop b{color:#ffd400}.b1d-pop:hover{background:#0e5a5a}' +
      '.b1d-win{position:fixed;display:none;background:#fff;color:#14262b;border:1px solid #cfd8d6;border-radius:14px;box-shadow:0 8px 28px rgba(0,0,0,.35);flex-direction:column;overflow:hidden}' +
      '.b1d-mini{right:12px;bottom:72px;width:min(350px,calc(100vw - 24px));height:min(420px,calc(100vh - 100px))}' +
      '.b1d-big{left:3vw;right:3vw;top:3vh;bottom:3vh}' +
      '.b1d-win.on{display:flex}' +
      '.b1d-h{display:flex;align-items:center;gap:6px;padding:10px 12px;background:#14262b;color:#fff;font-weight:800;font-size:15px}.b1d-h span{flex:1}.b1d-h small{font-weight:600;color:#ffd400;margin-left:6px}' +
      '.b1d-h button{border:0;background:rgba(255,255,255,.14);color:#fff;border-radius:8px;min-width:32px;height:32px;font-size:16px;cursor:pointer;padding:0 8px}.b1d-h button:hover{background:rgba(255,255,255,.3)}' +
      '.b1d-tools{display:flex;flex-wrap:wrap;gap:6px;padding:8px 10px;border-bottom:1px solid #e3e8e6;background:#f6f4ec}' +
      '.b1d-tools input{flex:1;min-width:120px;border:1px solid #cfd8d6;border-radius:8px;padding:7px 10px;font-size:14px;background:#fff;color:#14262b}' +
      '.b1d-btn{border:1px solid #cfd8d6;background:#fff;color:#14262b;border-radius:8px;padding:6px 10px;font:700 13px system-ui,sans-serif;cursor:pointer}.b1d-btn:hover{background:#ffd400}' +
      '.b1d-btn.pri{background:#14262b;color:#fff;border-color:#14262b}.b1d-btn.pri:hover{background:#0e5a5a}' +
      '.b1d-list{flex:1;overflow:auto;padding:4px 10px 12px}.b1d-empty{padding:26px 14px;color:#5b6b70;text-align:center;font-size:14px;line-height:1.5}' +
      '.b1d-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr) auto;gap:8px;align-items:start;padding:9px 2px;border-bottom:1px solid #eceeea;font-size:14.5px}' +
      '.b1d-mini .b1d-row{grid-template-columns:minmax(0,1fr) auto}.b1d-mini .b1d-row .b1d-en{grid-column:1;grid-row:2}' +
      '.b1d-de{font-weight:700;overflow-wrap:anywhere}.b1d-de small{display:block;font-weight:400;color:#5b6b70;font-size:12px}.b1d-de a{display:block;color:#1d4f7a;font-weight:400;font-size:12px}' +
      '.b1d-en{overflow-wrap:anywhere}.b1d-m{border:0;background:#eef2f0;border-radius:6px;padding:3px 10px;font:700 14px monospace;letter-spacing:2px;color:#14262b;cursor:pointer}.b1d-m:hover{background:#ffe780}' +
      '.b1d-m.show{font:400 14.5px "Segoe UI",system-ui,sans-serif;letter-spacing:0;background:none;padding:0;text-align:left;cursor:pointer;color:#0b6b4a}' +
      '.b1d-act{display:flex;gap:4px}.b1d-act button{border:0;background:#f0ece0;border-radius:6px;width:28px;height:28px;cursor:pointer;font-size:14px;color:#14262b}.b1d-act button:hover{background:#ffd400}' +
      '.b1d-hd{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr) 64px;gap:8px;padding:8px 12px 6px;font:800 12px system-ui,sans-serif;color:#5b6b70;border-bottom:2px solid #ffd400;text-transform:none}' +
      '.b1d-mini .b1d-hd{display:none}' +
      '.b1d-ov{position:fixed;left:0;top:0;right:0;bottom:0;background:rgba(10,20,25,.55);display:none;align-items:center;justify-content:center;padding:12px}.b1d-ov.on{display:flex}' +
      '.b1d-dlg{background:#fff;color:#14262b;border-radius:14px;width:min(460px,100%);padding:16px;box-shadow:0 10px 36px rgba(0,0,0,.45)}' +
      '.b1d-dlg h3{margin:0 0 10px;font-size:17px}.b1d-dlg label{display:block;font:700 12px system-ui,sans-serif;color:#5b6b70;margin:10px 0 3px}' +
      '.b1d-dlg textarea,.b1d-dlg input{width:100%;border:1px solid #b9c5c2;border-radius:8px;padding:8px 10px;font-size:15px;background:#fff;color:#14262b}.b1d-dlg textarea{min-height:56px;resize:vertical}' +
      '.b1d-st{font-size:12.5px;color:#0b6b4a;margin-top:4px;min-height:16px}.b1d-st.w{color:#a05a00}' +
      '.b1d-bt{display:flex;gap:8px;justify-content:flex-end;margin-top:14px;flex-wrap:wrap}' +
      '.b1d-toast{position:fixed;left:50%;bottom:78px;transform:translateX(-50%);background:#14262b;color:#fff;padding:9px 16px;border-radius:18px;font:700 13px system-ui,sans-serif;display:none;box-shadow:0 3px 12px rgba(0,0,0,.4);max-width:90vw}' +
      '@media print{#b1d-root{display:none!important}}';
    doc.head.appendChild(s);
  }

  function build() {
    root = el('div'); root.id = 'b1d-root';
    fab = el('button', 'b1d-fab'); fab.type = 'button'; fab.title = 'B1 dictionary'; fab.setAttribute('aria-label', 'B1 dictionary'); fab.innerHTML = BOOK;
    badge = el('span', 'b1d-badge'); fab.appendChild(badge);
    pop = el('button', 'b1d-pop'); pop.type = 'button'; pop.innerHTML = '📖 <b>Add to B1 dictionary</b>';
    mini = el('div', 'b1d-win b1d-mini'); big = el('div', 'b1d-win b1d-big');
    var ov = el('div', 'b1d-ov'); dlg = ov; toast = el('div', 'b1d-toast');
    root.appendChild(fab); root.appendChild(mini); root.appendChild(big); root.appendChild(pop); root.appendChild(ov); root.appendChild(toast);
    doc.body.appendChild(root);

    fab.addEventListener('click', function () {
      if (big.classList.contains('on')) { big.classList.remove('on'); return; }
      mini.classList.toggle('on'); render();
    });
    pop.addEventListener('mousedown', function (e) { e.preventDefault(); });
    pop.addEventListener('click', function (e) { e.preventDefault(); pop.style.display = 'none'; openDialog(selText, selRange); });
    doc.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { if (ov.classList.contains('on')) ov.classList.remove('on'); else if (big.classList.contains('on')) big.classList.remove('on'); else mini.classList.remove('on'); }
    });
    ov.addEventListener('mousedown', function (e) { if (e.target === ov) ov.classList.remove('on'); });
    window.addEventListener('storage', function (e) { if (e.key === KEY) render(); });
    render();
  }

  function say(t) { toast.textContent = t; toast.style.display = 'block'; clearTimeout(toast._t); toast._t = setTimeout(function () { toast.style.display = 'none'; }, 2200); }

  /* ---------- window rendering ---------- */
  var query = '';
  function matches(w) { var q = norm(query); return !q || norm(w.de).indexOf(q) > -1 || norm(w.en || '').indexOf(q) > -1; }
  function meaningBtn(w) {
    var b = el('button', 'b1d-m'); b.type = 'button';
    var on = revealAll || shown[w.id];
    if (!w.en) { b.className = 'b1d-m show'; b.textContent = '(no meaning yet)'; b.style.color = '#a05a00'; return b; }
    if (on) { b.className = 'b1d-m show'; b.textContent = w.en; b.title = 'Click to hide'; }
    else { b.textContent = '****'; b.title = 'Click to show the meaning'; }
    b.addEventListener('click', function () { shown[w.id] = !shown[w.id]; if (revealAll) { revealAll = false; list().forEach(function (x) { if (x.id !== w.id) shown[x.id] = true; }); shown[w.id] = false; } render(); });
    return b;
  }
  function list() { return load(); }
  function rowFor(w, compact) {
    var r = el('div', 'b1d-row');
    var d = el('div', 'b1d-de'); d.appendChild(doc.createTextNode(w.de));
    if (w.note) d.appendChild(el('small', '', w.note));
    if (!compact && w.url) { var a = el('a', '', 'from ' + (w.page || 'page')); a.href = w.url; d.appendChild(a); }
    var m = el('div', 'b1d-en'); m.appendChild(meaningBtn(w));
    var act = el('div', 'b1d-act');
    var ed = el('button', '', '✎'); ed.type = 'button'; ed.title = 'Edit';
    ed.addEventListener('click', function () { openDialog(w.de, null, w); });
    var del = el('button', '', '🗑'); del.type = 'button'; del.title = 'Delete';
    del.addEventListener('click', function () { if (confirm('Delete "' + w.de + '" from the dictionary?')) { save(load().filter(function (x) { return x.id !== w.id; })); render(); } });
    act.appendChild(ed); act.appendChild(del);
    r.appendChild(d); r.appendChild(m); r.appendChild(act);
    return r;
  }
  function header(title, big_) {
    var h = el('div', 'b1d-h'); var t = el('span', '', title); var n = el('small', '', String(load().length)); t.appendChild(n); h.appendChild(t);
    var mx = el('button', '', big_ ? '🗗' : '⤢'); mx.type = 'button'; mx.title = big_ ? 'Back to small window' : 'Maximise';
    mx.addEventListener('click', function () { if (big_) { big.classList.remove('on'); mini.classList.add('on'); } else { mini.classList.remove('on'); big.classList.add('on'); } render(); });
    var cl = el('button', '', big_ ? '✕' : '–'); cl.type = 'button'; cl.title = big_ ? 'Close' : 'Minimise';
    cl.addEventListener('click', function () { (big_ ? big : mini).classList.remove('on'); });
    h.appendChild(mx); h.appendChild(cl); return h;
  }
  function render() {
    var all = load();
    badge.textContent = all.length; badge.style.display = all.length ? 'block' : 'none';
    if (mini.classList.contains('on')) {
      mini.textContent = ''; mini.appendChild(header('B1 dictionary', false));
      var tools = el('div', 'b1d-tools');
      var sb = el('button', 'b1d-btn', revealAll ? 'Hide all' : 'Show all'); sb.type = 'button'; sb.addEventListener('click', function () { revealAll = !revealAll; shown = {}; render(); });
      var more = el('button', 'b1d-btn', 'Full list ⤢'); more.type = 'button'; more.addEventListener('click', function () { mini.classList.remove('on'); big.classList.add('on'); render(); });
      tools.appendChild(sb); tools.appendChild(more); mini.appendChild(tools);
      var l = el('div', 'b1d-list');
      if (!all.length) l.appendChild(el('div', 'b1d-empty', 'Your dictionary is empty. Select any German word or sentence on a page and tap “Add to B1 dictionary”.'));
      all.slice().reverse().slice(0, 8).forEach(function (w) { l.appendChild(rowFor(w, true)); });
      if (all.length > 8) l.appendChild(el('div', 'b1d-empty', 'Showing the latest 8 of ' + all.length + '. Open the full list to see all.'));
      mini.appendChild(l);
    }
    if (big.classList.contains('on')) {
      var keep = big.querySelector('input'), hadFocus = keep && doc.activeElement === keep;
      big.textContent = ''; big.appendChild(header('B1 dictionary – full list', true));
      var tb = el('div', 'b1d-tools');
      var q = el('input'); q.type = 'search'; q.placeholder = 'Search German or English…'; q.value = query;
      q.addEventListener('input', function () { query = q.value; render(); });
      var sa = el('button', 'b1d-btn', revealAll ? 'Hide all meanings' : 'Show all meanings'); sa.type = 'button'; sa.addEventListener('click', function () { revealAll = !revealAll; shown = {}; render(); });
      var ex = el('button', 'b1d-btn', 'Export CSV'); ex.type = 'button'; ex.addEventListener('click', exportCsv);
      var ad = el('button', 'b1d-btn pri', '+ Add word'); ad.type = 'button'; ad.addEventListener('click', function () { openDialog('', null); });
      tb.appendChild(q); tb.appendChild(sa); tb.appendChild(ex); tb.appendChild(ad); big.appendChild(tb);
      var hd = el('div', 'b1d-hd'); hd.appendChild(el('span', '', 'German')); hd.appendChild(el('span', '', 'English meaning')); hd.appendChild(el('span', '', '')); big.appendChild(hd);
      var bl = el('div', 'b1d-list'), shownRows = all.filter(matches).slice().reverse();
      if (!shownRows.length) bl.appendChild(el('div', 'b1d-empty', all.length ? 'No match.' : 'Your dictionary is empty. Select any German word or sentence on a page and tap “Add to B1 dictionary”.'));
      shownRows.forEach(function (w) { bl.appendChild(rowFor(w, false)); });
      big.appendChild(bl);
      if (hadFocus) { var ni = big.querySelector('input'); ni.focus(); ni.setSelectionRange(ni.value.length, ni.value.length); }
    }
  }
  function exportCsv() {
    var rows = [['German', 'English', 'Note', 'Page']].concat(load().map(function (w) { return [w.de, w.en || '', w.note || '', w.url || '']; }));
    var csv = rows.map(function (r) { return r.map(function (c) { return '"' + String(c).replace(/"/g, '""') + '"'; }).join(','); }).join('\r\n');
    var a = el('a'); a.href = URL.createObjectURL(new Blob(['\ufeff' + csv], { type: 'text/csv;charset=utf-8' })); a.download = 'B1-dictionary.csv';
    doc.body.appendChild(a); a.click(); setTimeout(function () { a.remove(); URL.revokeObjectURL(a.href); }, 500);
  }

  /* ---------- add / edit dialog ---------- */
  function openDialog(text, range, editing) {
    var ov = dlg; ov.textContent = '';
    var box = el('div', 'b1d-dlg'); box.appendChild(el('h3', '', editing ? 'Edit entry' : 'Add to B1 dictionary'));
    var l1 = el('label', '', 'German'); var de = el('textarea'); de.value = text || '';
    var l2 = el('label', '', 'English meaning'); var en = el('input'); en.type = 'text'; en.placeholder = 'Type the English meaning, or press Translate'; en.value = editing ? (editing.en || '') : '';
    var st = el('div', 'b1d-st'); var note = editing ? (editing.note || '') : '';
    var src = '';
    box.appendChild(l1); box.appendChild(de); box.appendChild(l2); box.appendChild(en); box.appendChild(st);
    var bt = el('div', 'b1d-bt');
    var tr = el('button', 'b1d-btn', 'Translate'); tr.type = 'button';
    var ca = el('button', 'b1d-btn', 'Cancel'); ca.type = 'button';
    var ok = el('button', 'b1d-btn pri', 'Save'); ok.type = 'button';
    bt.appendChild(tr); bt.appendChild(ca); bt.appendChild(ok); box.appendChild(bt); ov.appendChild(box); ov.classList.add('on');

    var token = 0;
    function suggest(useOnline) {
      var t = de.value.trim(); if (!t) return; var my = ++token; st.className = 'b1d-st'; st.textContent = 'Looking up…';
      lookupVocab(t).then(function (hit) {
        if (my !== token) return;
        if (!hit && range && t === (text || '').trim()) hit = pairedEnglish(range, t);
        if (hit) { done(hit); return; }
        if (!useOnline) { st.className = 'b1d-st w'; st.textContent = 'Not in the Wortschatz list. Press Translate for an online suggestion, or type the meaning.'; return; }
        st.textContent = 'Translating online…';
        translateOnline(t).then(function (r) {
          if (my !== token) return;
          if (r) done(r); else { st.className = 'b1d-st w'; st.textContent = 'No translation found (offline?). Please type the meaning.'; }
        });
      });
    }
    function done(hit) { en.value = hit.en; note = hit.note || note; src = hit.src; st.className = 'b1d-st' + (/online/i.test(hit.src) ? ' w' : ''); st.textContent = hit.src; }
    tr.addEventListener('click', function () { suggest(true); });
    ca.addEventListener('click', function () { ov.classList.remove('on'); });
    function commit() {
      var d = de.value.trim().replace(/\s+/g, ' '); if (!d) { de.focus(); return; }
      var a = load(), k = norm(d), ex = editing ? a.filter(function (x) { return x.id === editing.id; })[0] : a.filter(function (x) { return norm(x.de) === k; })[0];
      if (ex) { ex.de = d; ex.en = en.value.trim(); if (note) ex.note = note; if (src) ex.src = src; }
      else a.push({ id: uid(), de: d, en: en.value.trim(), note: note || '', src: src, url: location.href.split('#')[0], page: (doc.title || '').split('·')[0].trim().slice(0, 40), t: Date.now() });
      save(a); ov.classList.remove('on'); say(ex ? 'Updated ✓' : 'Added to B1 dictionary ✓'); render();
    }
    ok.addEventListener('click', commit);
    en.addEventListener('keydown', function (e) { if (e.key === 'Enter') commit(); });
    if (!editing && text) suggest(true); else if (!editing) de.focus();
    setTimeout(function () { if (en.value || !text) en.focus(); }, 60);
  }

  /* ---------- selection watcher ---------- */
  function inUI(n) { while (n) { if (n.id === 'b1d-root') return true; n = n.parentNode; } return false; }
  function check() {
    var s = window.getSelection ? window.getSelection() : null;
    if (!s || s.rangeCount === 0 || s.isCollapsed) { pop.style.display = 'none'; return; }
    var t = s.toString().replace(/\s+/g, ' ').trim(), r = s.getRangeAt(0);
    if (!t || t.length > MAXSEL || !/[A-Za-zÄÖÜäöüß]/.test(t) || inUI(r.commonAncestorContainer)) { pop.style.display = 'none'; return; }
    var an = r.commonAncestorContainer; an = an.nodeType === 1 ? an : an.parentElement;
    if (an && an.closest && an.closest('input,textarea,[contenteditable=true],select')) { pop.style.display = 'none'; return; }
    var rects = r.getClientRects(), last = rects.length ? rects[rects.length - 1] : r.getBoundingClientRect();
    if (!last || (!last.width && !last.height)) { pop.style.display = 'none'; return; }
    if (last.bottom < 0 || last.top > window.innerHeight) { pop.style.display = 'none'; return; }
    selText = t; selRange = r.cloneRange();
    pop.style.display = 'block';
    var w = pop.offsetWidth, x = Math.min(Math.max(8, last.right - w / 2), window.innerWidth - w - 8), y = last.bottom + 10;
    if (y + 44 > window.innerHeight) y = Math.max(8, rects.length ? rects[0].top - 48 : last.top - 48);
    pop.style.left = x + 'px'; pop.style.top = y + 'px';
  }
  function later(ms) { clearTimeout(tmr); tmr = setTimeout(check, ms); }

  function init() {
    if (!doc.body) return;
    css(); build();
    doc.addEventListener('selectionchange', function () { later(350); });
    doc.addEventListener('mouseup', function () { later(30); });
    doc.addEventListener('keyup', function (e) { if (e.shiftKey || /Arrow/.test(e.key)) later(200); });
    window.addEventListener('scroll', function () { pop.style.display = 'none'; later(250); }, { passive: true });
    window.addEventListener('resize', function () { pop.style.display = 'none'; });
    window.__b1dict = { add: function (t) { openDialog(t, null); }, list: load };
  }
  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', init); else init();
})();
