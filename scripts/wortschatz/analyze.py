#!/usr/bin/env python3
"""Step 2: lemmatise the section texts with spaCy (de_core_news_md) and write candidates.json:
{key: {lemma,pos,g:{Masc,Fem,Neut votes},c:{section:count},ex:{section:[sentences]},src:[...]}}"""
import os, re, json, collections
import spacy
H = os.path.dirname(os.path.abspath(__file__))
texts = json.load(open(os.path.join(H, 'texts.json'), encoding='utf-8'))
nlp = spacy.load('de_core_news_md', disable=['ner'])
EN = set('the and you your is are to of for with this that it in on at be have has not will can from but or if as an we they he she was were what when where how which there their our my me i do does'.split())
DE = set('der die das und ist sind ich du sie wir ihr nicht ein eine einen mit für auf von zu den dem des im am es auch aber wenn weil dass wie was wo wer hat haben kann'.split())
def english(line):
    w = re.findall(r"[A-Za-zÄÖÜäöüß']+", line.lower())
    if len(w) < 3: return False
    e = sum(x in EN for x in w); d = sum(x in DE for x in w)
    return e > d and e >= 2
POS = {'NOUN': 'n', 'VERB': 'v', 'ADJ': 'adj', 'ADV': 'adv'}
cand = {}
for r in texts:
    sec = r['sec']
    for line in re.split(r'\s*\n\s*', r['text']):
        line = line.strip()
        if len(line) < 4 or english(line): continue
        # split very long lines into chunks of sentences
        for doc in nlp.pipe([line]):
            for sent in doc.sents:
                st = sent.text.strip()
                if english(st) or len(st.split()) < 2: continue
                for t in sent:
                    if t.pos_ == 'AUX' and t.lemma_ in ('sein', 'haben', 'werden'): continue
                    p = POS.get(t.pos_)
                    if t.pos_ == 'AUX': p = 'v'
                    if not p: continue
                    lem = t.lemma_
                    if not lem.isalpha() or len(lem) < 3: continue
                    if p == 'n' and not t.text[:1].isupper(): continue
                    if p != 'n' and lem[:1].isupper() and t.pos_ != 'NOUN': continue
                    key = lem + '|' + p
                    c = cand.setdefault(key, {'lemma': lem, 'pos': p, 'g': collections.Counter(), 'c': collections.Counter(), 'ex': {}, 'src': collections.Counter(), 'forms': collections.Counter()})
                    c['c'][sec] += 1; c['src'][r['src']] += 1; c['forms'][t.text] += 1
                    if p == 'n':
                        for g in t.morph.get('Gender'): c['g'][g] += 1
                    ex = c['ex'].setdefault(sec, [])
                    if 5 <= len(st.split()) <= 22 and len(ex) < 3 and st not in ex and '|' not in st: ex.append(st)
out = {k: {'lemma': v['lemma'], 'pos': v['pos'], 'g': dict(v['g']), 'c': dict(v['c']), 'ex': v['ex'], 'n_src': len(v['src']), 'forms': [f for f, _ in v['forms'].most_common(4)]} for k, v in cand.items()}
json.dump(out, open(os.path.join(H, 'candidates.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print(len(out), collections.Counter(v['pos'] for v in out.values()))
