# -*- coding: utf-8 -*-
"""Merges the two generated Sprechen parts (parts/vorlagen.html, parts/themen.html) into ONE page docs/Sprechen/index.html
with two tabs, and writes a redirect stub at docs/Sprechen/themen/index.html.
Run order: python scripts/sprechen/build.py; python scripts/sprechen_themen/build.py; python scripts/sprechen_merge/build.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(HERE, '..', '..', 'docs', 'Sprechen')
rd = lambda n: open(os.path.join(HERE, 'parts', n), encoding='utf-8').read()
V, T = rd('vorlagen.html'), rd('themen.html')

def blocks(css):
    """split css into top-level rules: (selector, body) with nested @media kept as (@media..., inner)"""
    out, i, n = [], 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0: break
        sel = css[i:j].strip(); d = 1; k = j + 1
        while k < n and d:
            if css[k] == '{': d += 1
            elif css[k] == '}': d -= 1
            k += 1
        out.append((sel, css[j + 1:k - 1])); i = k
    return out

SHELL = {':root', '*', 'body', 'header', 'header a', '.wrap', 'h1', '.sub'}
def scope(css, pre, keep_shell=False):
    res = []
    for sel, body in blocks(css):
        if sel.startswith('@'):
            res.append(sel + '{' + scope(body, pre, keep_shell) + '}'); continue
        parts = []
        for s in [x.strip() for x in sel.split(',')]:
            if s in SHELL or s.startswith('*,') : continue
            if s.startswith('body.'):
                a, _, b = s.partition(' ')
                parts.append(a + ' ' + pre + (' ' + b if b else ''))
            else:
                parts.append(pre + ' ' + s)
        if parts: res.append(','.join(parts) + '{' + body + '}')
    return ''.join(res)

cssV = re.search(r'<style>(.*?)</style>', V, re.S).group(1)
cssT = re.search(r'<style>(.*?)</style>', T, re.S).group(1)
shell = ':root{--bg:#f4f1ea;--ink:#14262b;--mut:#5b6b70;--card:#fff;--ac:#ffd400;--blue:#1d4f7a;--g:#0b6b4a;--r:#a3281f;--line:#dcd6c6}\n' \
        '*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Segoe UI",system-ui,sans-serif}\n' \
        'header{background:var(--ink);color:#fff;padding:18px 16px 14px}.wrap{max-width:900px;margin:0 auto}\n' \
        'header a{color:#ffd400;text-decoration:none;font-weight:700}h1{margin:.3em 0 .1em;font-size:1.7rem}.sub{margin:0;color:#c9d6d9;font-size:.95rem}\n' \
        '.tabs{position:sticky;top:0;z-index:9;background:#fff;border-bottom:3px solid var(--ac);height:50px}.tabs .wrap{display:flex;gap:6px;align-items:center;height:50px;padding:0 10px}\n' \
        '.tabs button{font:700 .92rem inherit;font-family:inherit;color:var(--ink);background:#f0ece0;border:1px solid var(--line);border-radius:10px;padding:7px 12px;cursor:pointer}\n' \
        '.tabs button[aria-selected=true]{background:var(--ink);color:#fff;border-color:var(--ink)}.tabs .sp{flex:1}.tabs #en{font-size:.82rem;padding:6px 10px;border-radius:99px}\n' \
        '.pane[hidden]{display:none}#pane-v .bar,#pane-t .bar{position:static}\n' \
        '@media (max-width:520px){.tabs button{padding:6px 8px;font-size:.84rem}.tabs .tl{display:none}}\n'
css = shell + scope(cssV, '#pane-v') + scope(cssT, '#pane-t')

def inner(h):
    a = h.index('</header>') + len('</header>'); b = h.index('<script>')
    return h[a:b]
def script(h): return re.findall(r'<script>(.*?)</script>', h, re.S)[-1]

pv = inner(V)
pv = pv.replace('<button id="en" type="button">Englisch: an</button>', '')
pv = pv.replace('<a href="themen/index.html" style="background:#ffd400">Alle Themen</a>', '<a href="#themen" style="background:#ffd400">Alle Themen</a>')
pt = inner(T)
pt = pt.replace('<button id="bEn">Englisch: an</button>', '<button id="bEn" hidden></button>')
cnt = re.search(r'Gesamt: Teil 1 (\d+) · Teil 2 (\d+) · Teil 3 (\d+)', T)
tl = '%s · %s · %s Themen' % cnt.groups() if cnt else 'Themen'

tabs = ('<div class="tabs"><div class="wrap" role="tablist" aria-label="Sprechen">'
        '<button type="button" role="tab" id="tab-v" aria-controls="pane-v" aria-selected="true">Prüfung und Vorlagen</button>'
        '<button type="button" role="tab" id="tab-t" aria-controls="pane-t" aria-selected="false">Themen und Antworten <span class="tl">(%s)</span></button>'
        '<span class="sp"></span><button id="en" type="button">Englisch: an</button></div></div>' % tl)

tabjs = '''(function(){
var pv=document.getElementById('pane-v'),pt=document.getElementById('pane-t'),tv=document.getElementById('tab-v'),tt=document.getElementById('tab-t');
function show(k){pv.hidden=k!=='v';pt.hidden=k!=='t';tv.setAttribute('aria-selected',k==='v');tt.setAttribute('aria-selected',k==='t');
 try{if(window.__refilter)window.__refilter()}catch(e){}}
tv.onclick=function(){show('v');history.replaceState(null,'','#vorlagen');scrollTo(0,0)};
tt.onclick=function(){show('t');history.replaceState(null,'','#themen');scrollTo(0,0)};
function fromHash(){var h=decodeURIComponent(location.hash.slice(1));if(!h)return;
 if(h==='themen'){show('t');scrollTo(0,0);return}if(h==='vorlagen'){show('v');scrollTo(0,0);return}
 var el=document.getElementById(h);if(!el)return;var p=el.closest('.pane');if(p){show(p.id==='pane-t'?'t':'v');setTimeout(function(){el.scrollIntoView()},0)}}
addEventListener('hashchange',fromHash);fromHash();})();'''

head = ('<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Sprechen · telc B1</title><link rel="icon" type="image/png" href="../icon-192.png"><style>%s</style></head><body>'
        '<header><div class="wrap"><a href="../index.html">← Startseite</a><h1>Sprechen</h1>'
        '<p class="sub">telc B1 mündliche Prüfung (75 Punkte): Ablauf, Vorlagen und Bausteine, dazu alle Themen mit Beispielantworten</p></div></header>' % css)
page = (head + tabs + '<div class="pane" id="pane-v">' + pv + '</div><div class="pane" id="pane-t" hidden>' + pt + '</div>'
        '<script>' + script(V) + '</script><script>' + script(T) + '</script><script>' + tabjs + '</script></body></html>')

ids = re.findall(r'\sid="([^"]+)"', page)
dup = sorted({i for i in ids if ids.count(i) > 1})
assert not dup, dup
os.makedirs(os.path.join(DOCS, 'themen'), exist_ok=True)
open(os.path.join(DOCS, 'index.html'), 'w', encoding='utf-8').write(page)
open(os.path.join(DOCS, 'themen', 'index.html'), 'w', encoding='utf-8').write(
    '<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>Sprechen · telc B1</title><meta http-equiv="refresh" content="0;url=../index.html#themen">'
    '<script>location.replace("../index.html#themen")</script></head><body><p><a href="../index.html#themen">Weiter zu Sprechen · Themen</a></p></body></html>')
print('written', len(page), 'bytes; ids', len(ids))
