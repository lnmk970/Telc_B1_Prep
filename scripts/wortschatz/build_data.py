#!/usr/bin/env python3
"""Step 3: merge new_words.tsv (curated words that occur in Schreiben/Hören/Lesen/Sprechen) into docs/Wortschatz/data.js.
Row format (existing): [art, de, plural, en, type, level, ex, ex_en, def, source, days, stories]; new: r[12] = section letters (S Schreiben, H Hören, L Lesen, P Sprechen).
New words: level 5 (Prüfungstexte), source 4. Idempotent: rows with r[9]==4 are dropped and rebuilt from the TSV."""
import os, re, json, collections
H = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(H, '..', '..', 'docs', 'Wortschatz', 'data.js')
texts = json.load(open(os.path.join(H, 'texts.json'), encoding='utf-8'))
cand = json.load(open(os.path.join(H, 'candidates.json'), encoding='utf-8'))
old_tags = json.load(open(os.path.join(H, 'old_tags.json')))
s = open(DATA, encoding='utf-8').read()
V = json.loads(s[s.index('=') + 1:].rstrip().rstrip(';'))
V = [r[:12] for r in V if not (len(r) > 9 and r[9] == 4)]
for r in V:
    while len(r) < 13: r.append('')
SL = {'Schreiben': 'S', 'Hören': 'H', 'Lesen': 'L', 'Sprechen': 'P'}
ORDER = 'SHLP'
def tags(ls): return ''.join(c for c in ORDER if c in ls)
for r in V:
    r[12] = tags(old_tags.get(r[0] + '|' + r[1], ''))
EN = set('the and you your is are to of for with this that it in on at be have has not will can from but or if as an we they he she was were what when where how which there their our my me i do does'.split())
DE = set('der die das und ist sind ich du sie wir ihr nicht ein eine einen mit für auf von zu den dem des im am es auch aber wenn weil dass wie was wo wer hat haben kann'.split())
def english(line):
    w = re.findall(r"[A-Za-zÄÖÜäöüß']+", line.lower())
    if len(w) < 3: return False
    return sum(x in EN for x in w) > sum(x in DE for x in w) and sum(x in EN for x in w) >= 2
sents = []  # (sec, sentence)
for r in texts:
    for line in re.split(r'\s*\n\s*', r['text']):
        for st in re.split(r'(?<=[.!?])\s+', line):
            st = re.sub(r'^\s*[0-9a-z]\s{2,}', '', st).strip()
            if len(st) > 8 and not english(st): sents.append((SL[r['sec']], st))
ALIAS = {'beifügen': 'beigefügen', 'krankschreiben': 'krankgeschrieben', 'ummelden': 'ummelden', 'fit': 'fitt', 'folgend': 'folgend', 'weh': 'weh'}
W = r'(?<![A-Za-zÄÖÜäöüß])%s(?![A-Za-zÄÖÜäöüß])'
def forms(pos, de, pl, key):
    base = de.split(' – ')[0].replace('sich ', '')
    if pos == 'n':
        f = {base, base + 's', base + 'es', base + 'n'}
        if pl and pl != '-': f |= {pl, pl + 'n'}
        return [re.compile(W % re.escape(x)) for x in f]
    c = cand.get(ALIAS.get(base, base) + '|' + pos) or cand.get(base + '|' + pos)
    fs = set(c['forms']) if c else set()
    out = [re.compile(W % re.escape(x)) for x in fs]
    if pos == 'v':
        st = base[:-2] if base.endswith('en') else base
        out.append(re.compile(r'(?<![A-Za-zÄÖÜäöüß])' + re.escape(st) + r'(e|t|st|en|et|te|ten)?(?![A-Za-zÄÖÜäöüß])'))
        out.append(re.compile(re.escape(ALIAS.get(base, base)[:-2]) + r'(e|t|st|en|et|te|ten)?(?![a-zäöüß])'))
    else:
        out.append(re.compile(r'(?<![A-Za-zÄÖÜäöüß])' + re.escape(base) + r'(e|er|es|en|em)?(?![A-Za-zÄÖÜäöüß])', re.I))
    return out
def good(st):
    n = len(st.split())
    return 5 <= n <= 20 and '|' not in st and not re.search(r'[=→…]', st) and st[0].isupper() and st[-1] in '.!?“”"' and st.count('„') == st.count('“') and not re.search(r'\b(Teil|Aufgabe|Punkt)e?\s*\d', st)
added = 0; miss = []
for ln in open(os.path.join(H, 'new_words.tsv'), encoding='utf-8').read().split('\n'):
    if not ln.strip(): continue
    p = ln.split('\t'); pos, art, de, pl, en = p[:5]
    art = {'M': 'der', 'F': 'die', 'N': 'das', '': ''}[art]
    pats = forms(pos, de, pl, de)
    secs = set(); ex = {}
    for sec, st in sents:
        if any(q.search(st) for q in pats):
            secs.add(sec)
            if good(st): ex.setdefault(sec, st)
    if not secs: miss.append(de); continue
    e = next((ex[c] for c in 'SPLH' if c in ex), '')
    V.append([art, de, '' if pl == '-' else pl, en, pos, 5, e, '', '', 4, '', '', tags(secs)])
    added += 1
V.sort(key=lambda r: r[1].lower())
open(DATA, 'w', encoding='utf-8').write('const V=' + json.dumps(V, ensure_ascii=False, separators=(',', ':')) + ';')
print('added', added, 'missing', miss, 'total', len(V), 'tagged', sum(1 for r in V if r[12]))
