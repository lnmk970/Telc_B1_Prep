#!/usr/bin/env python3
"""Step 1: collect German text of the four exam sections (Schreiben, Hören, Lesen, Sprechen) from the repo
and write scripts/wortschatz/texts.json = [{sec, src, text}]. Needs beautifulsoup4 + lxml."""
import os, re, json, glob
from bs4 import BeautifulSoup
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs')
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'texts.json')
DROP = '.en,[lang=en],.len,.mut,small,script,style,.toc,.toc-btn,nav,.rail,#homebtn,#backbtn,button,select,input,textarea,.tk-row,.meta.en,.score,.badge,.pts,.chk,label'
res = []
def soup(p): return BeautifulSoup(open(p, encoding='utf-8').read(), 'lxml')
def clean(el):
    for x in el.select(DROP): x.decompose()
    for br in el.find_all(['br','p','div','li','tr','h1','h2','h3','h4','td','th','span']): br.append(' \n ' if br.name!='span' else ' ')
    return re.sub(r'[ \t\r\f\v]+', ' ', el.get_text(' ')).strip()
def add(sec, src, text):
    if text and len(text) > 20: res.append({'sec': sec, 'src': src, 'text': text})
# Schreiben / Sprechen pages
for sec, rel in (('Schreiben', 'Schreiben/index.html'), ('Sprechen', 'Sprechen/index.html')):
    s = soup(os.path.join(ROOT, rel)); b = s.body
    for x in b.select('.lt,.pill,.views,header,.hero'): pass
    add(sec, rel, clean(b))
# day pages
for p in sorted(glob.glob(ROOT + '/D*/day.html')):
    rel = os.path.relpath(p, ROOT); s = soup(p)
    for sec, sid in (('Lesen', 'lesen'), ('Hören', 'hoeren'), ('Schreiben', 'schreiben'), ('Sprechen', 'sprechen')):
        el = s.find('section', id=sid)
        if el: add(sec, rel, clean(el))
    aj = os.path.join(os.path.dirname(p), 'audio.json')
    if os.path.exists(aj):
        for k, segs in json.load(open(aj, encoding='utf-8')).items():
            if k.startswith('hoeren'): add('Hören', os.path.relpath(aj, ROOT), ' \n '.join(x.get('t', '') for x in segs if x.get('t')))
# mock tests
for p in sorted(glob.glob(ROOT + '/Modelltests/mock-test-*/index.html')):
    rel = os.path.relpath(p, ROOT); s = soup(p)
    les = s.find('section', id='lesen')
    if les:
        for it in les.select('div.item[id^=i-s]'): it.decompose()
        add('Lesen', rel, clean(les))
    for sec, sid in (('Hören', 'hoeren'), ('Schreiben', 'schreiben'), ('Sprechen', 'sprechen')):
        el = s.find('section', id=sid)
        if el: add(sec, rel, clean(el))
    aj = os.path.join(os.path.dirname(p), 'audio.json')
    if os.path.exists(aj):
        for k, segs in json.load(open(aj, encoding='utf-8')).items():
            if k.startswith('hoeren'): add('Hören', os.path.relpath(aj, ROOT), ' \n '.join(x.get('t', '') for x in segs if x.get('t')))
json.dump(res, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False)
import collections
c = collections.Counter(); n = collections.Counter()
for r in res: c[r['sec']] += len(r['text'].split()); n[r['sec']] += 1
print(dict(n), dict(c))
