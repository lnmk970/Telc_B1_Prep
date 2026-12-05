"""Removes the floating Home/Back buttons from all pages and puts a static yellow Home icon at the top left.
Usage: python3 scripts/fixes/home_static_2026-12-05.py [--dry]   (idempotent)"""
import re, sys, pathlib
DOCS = pathlib.Path(__file__).resolve().parents[2] / 'docs'
DRY = '--dry' in sys.argv
ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" width="18" height="18"><path d="M3 11l9-8 9 8"/><path d="M5 10v10h5v-6h4v6h5V10"/></svg>'
CSS = '<style>.hm,a.hm,.nav a.hm,.top a.hm{display:inline-flex;align-items:center;justify-content:center;background:#ffd400!important;color:#14262b!important;border:1px solid #ffd400!important;border-radius:999px;padding:8px 12px;margin:0 8px 0 0;text-decoration:none;line-height:1;vertical-align:middle;box-shadow:none}.hm svg{display:block}.hmw{margin:0 0 8px}@media print{.hm,.hmw{display:none}}</style>'
def chip(href): return '<a class="hm" href="%s" title="Zur Startseite" aria-label="Zur Startseite">%s</a>' % (href, ICON)
stats = {}; odd = []
for f in sorted(DOCS.rglob('*.html')):
    s = f.read_text(encoding='utf8')
    if '<!--homebtn-->' not in s: continue
    m = re.search(r'id="homebtn" href="([^"]+)"', s)
    href = m.group(1) if m else '../index.html'
    i = s.index('<!--homebtn-->'); j = s.rindex('</body>')
    tail = s[i:j]
    if '<!--backbtn-->' not in tail or tail.count('<style>') != 2: odd.append((str(f.relative_to(DOCS)), 'unexpected snippet'))
    s = s[:i] + s[j:]
    c = chip(href); kind = None
    rules = [
        ('day', r'(<div class="hd">)', r'\1<div class="hmw">' + c + '</div>', lambda p: p.name in ('day.html', 'answers.html')),
        ('lektion', r'(<a href="\.\./index\.html">← Übersicht</a>)', c + r'\1', lambda p: p.parent.name == 'Lektionen'),
        ('tag', r'(<div class="top">)', r'\1' + c, lambda p: p.parent.name == 'Tag60'),
        ('plan', r'(<a href="\.\./index\.html">← Übersicht</a>)', c + r'\1', lambda p: p.parent.name in ('Plan28', 'Plan45')),
        ('vorlage', r'(<a href="\.\./index\.html">← Startseite</a>)', c + r'\1', lambda p: p.parent.name in ('Schreiben', 'Sprechen', 'Wortschatz')),
        ('mock', None, None, lambda p: p.parent.parent.name == 'Modelltests'),   # keeps its own Startseite link
        ('modell-home', r'(<header class="hero">)', r'\1<div class="hmw" style="padding:10px 14px 0">' + c + '</div>', lambda p: p.parent.name == 'Modelltests' and p.name == 'index.html'),
    ]
    for name, pat, rep, cond in rules:
        if cond(f) and pat is None: kind = name; break
        if cond(f) and re.search(pat, s):
            s = re.sub(pat, rep, s, count=1); kind = name; break
    if kind is None: odd.append((str(f.relative_to(DOCS)), 'no insertion point')); 
    elif kind != 'mock': s = s.replace('</head>', CSS + '</head>', 1)
    stats[kind] = stats.get(kind, 0) + 1
    if not DRY: f.write_text(s, encoding='utf8')
print(stats); print('odd:', odd)
