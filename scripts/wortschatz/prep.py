import json,re,collections,sys
c=json.load(open('candidates.json',encoding='utf8'))
s=open('../../docs/Wortschatz/data.js',encoding='utf8').read()
V=json.loads(s[s.index('=')+1:].rstrip().rstrip(';'))
def norm(w): return w.lower().replace('ß','ss')
idx={}
for i,r in enumerate(V):
    w=r[1].split(' – ')[0].split(',')[0].strip()
    idx.setdefault(norm(w),i)
    if w.startswith('sich '): idx.setdefault(norm(w[5:]),i)
    for part in re.split(r'[/;]',w): idx.setdefault(norm(part.strip()),i)
SL={'Schreiben':'S','Hören':'H','Lesen':'L','Sprechen':'P'}
new=[];old={}
for k,v in c.items():
    n=sum(v['c'].values()); secs=''.join(SL[x] for x in v['c'])
    i=idx.get(norm(v['lemma']))
    if i is None:
        # try forms
        for f in v['forms']:
            if norm(f) in idx: i=idx[norm(f)];break
    if i is not None: old.setdefault(i,set()).update(secs); continue
    new.append((v,n,secs))
json.dump({str(i):sorted(s) for i,s in old.items()},open('old_tags.json','w'))
print('old words tagged',len(old),'new',len(new))
pos=sys.argv[1]; th=int(sys.argv[2])
rows=[(v,n,secs) for v,n,secs in new if v['pos']==pos and n>=th]
rows.sort(key=lambda x:x[0]['lemma'].lower())
print(len(rows))
out=[]
for v,n,secs in rows:
    g=max(v['g'],key=v['g'].get)[0] if v['g'] else '-'
    out.append('%s%s %d%s'%(v['lemma'],('/'+g) if pos=='n' else '',n,secs))
print(' ; '.join(out))
