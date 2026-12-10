#!/usr/bin/env python3
"""Builds docs/Plan28/index.html: a 28-day compressed telc B1 plan (about 2 h a day) linking to existing pages."""
import os,glob,json,html
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','docs')
def day(n):
    g=glob.glob(os.path.join(D,'D%02d_*'%n))
    return os.path.basename(g[0]) if g else None
PG='https://lnmk970.github.io/German_Exam_Prep/playground/?ex=telc&sec='
# grammar days (Tag 1-24): (Tagesplan day number, English title)
GR=[(5,'Present tense'),(6,'sein and haben'),(7,'Questions and nominative'),(12,'Accusative'),(14,'Modal verbs'),(15,'Separable verbs'),
(19,'Dative'),(20,'Dative prepositions'),(21,'Personal pronouns'),(22,'Perfect tense'),(26,'Conjunctions (und, aber, denn)'),(27,'weil'),
(28,'dass'),(29,'wenn'),(35,'Präteritum war/hatte'),(33,'Two-way prepositions'),(40,'Adjective endings'),(43,'Relative clauses'),
(47,'deshalb / trotzdem'),(49,'Infinitive with zu'),(54,'Konjunktiv II (polite wishes)'),(61,'als / wenn'),(68,'Passive'),(70,'wegen / trotz')]
LK_OLD=[(2,'Imperative'),(10,'Word order'),(11,'Articles and pronouns'),(12,'Reflexive verbs'),(13,'Verbs with prepositions'),(5,'um … zu / damit'),(6,'Two-part connectors'),(16,'Relative clauses 2'),(17,'Fixed phrases'),(18,'Numbers, dates, times'),(3,'Präteritum')]
LK2=[(2, 'Imperative'), (3, 'Präteritum of regular verbs'), (4, 'Future and werden'), (5, 'um … zu / damit'), (6, 'Two-part connectors'), (7, 'Konjunktiv II of the past'), (8, 'Passive Präteritum and lassen'), (9, 'n-declension, man/jemand, word building'), (10, 'Word order'), (11, 'Articles, possessives, pronouns'), (12, 'Reflexive verbs'), (13, 'Verbs with prepositions'), (14, 'Participle I and II as adjective'), (15, 'Genitive'), (16, 'Relative clauses 3'), (17, 'Fixed phrases'), (18, 'Numbers, dates, times'), (1, 'Pronunciation')]
def L(t,h,k=''): return {'t':t,'h':h,'k':k}
days=[]

DT={1:'Starter 1: greetings and alphabet',2:'Starter 2',3:'Starter 3',4:'Starter 4',5:'Present tense',6:'sein and haben',7:'Questions and nominative',8:'Plural',9:'Clock time',12:'Accusative',13:'kein and nicht',14:'Modal verbs',15:'Separable verbs',19:'Dative',20:'Dative prepositions',21:'Personal pronouns',22:'Perfect tense',26:'Conjunctions (und, aber, denn)',27:'weil',28:'dass',29:'wenn',33:'Two-way prepositions',34:'stellen / legen',35:'Präteritum war / hatte',36:'Modal verbs in the Präteritum',37:'Komparativ and Superlativ',40:'Adjective endings',43:'Relative clauses',44:'Relative clauses 2',47:'deshalb / trotzdem',48:'obwohl',49:'Infinitive with zu',54:'Konjunktiv II (polite wishes)',55:'Indirect questions',61:'als / wenn',62:'während / bevor',63:'nachdem and Plusquamperfekt',68:'Passive',69:'Passive with modal verbs',70:'wegen / trotz'}
ALLD=sorted(DT.items())
MBOX=['satz','artikel','praep','verb','modal','perfekt','plusq','konj','passiv','adj','rel','konn','praepv','komp','neg','indir','zahl','gen','voc']
TOPICS=['Arbeit','Wohnen','Gesundheit','Verkehr','Einkaufen','Bildung','Reisen','Freizeit','Behörden','Essen']
def WORDS(i): return L('25 words of the day, topic: %s (with article, aloud) + 10 flip cards'%TOPICS[(i-1)%len(TOPICS)],'../Wortschatz/index.html','w')
for i in range(1,29):
    T=[];goal=''
    W=WORDS(i)
    if i<=14:
        ph='Phase 1 · All 40 grammar lessons (Tag 1-14)'
        sz=[3]*12+[2,2];st0=sum(sz[:i-1]);gs=ALLD[st0:st0+sz[i-1]]
        T=[W]
        for n,ti in gs:
            f=day(n);T.append(L('Grammar: '+ti+' (read, then do the exercises)',('../%s/day.html'%f) if f else '../index.html#plan','g'))
        T.append(L('Merk-Muster: boxes %s'%', '.join(MBOX[(i-1)*19//14:(i)*19//14] or [MBOX[-1]]),'../Merken/index.html#%s'%MBOX[min((i-1)*19//14,18)],'g'))
        if i>=12: T.append(L('Sprachbausteine: gap-fill practice for the grammar of the last days','../Modelltests/index.html','m'))
        r=i%4
        if i<=3:
            T.append(L('Sprechen Teil 1: learn all 7 points as full sentences','../Sprechen/index.html#teil1','s'));T.append(L('Schreiben basics: greetings, closings, du and Sie','../Schreiben/index.html#grundlagen','s'));goal='Teil 1 and email basics.'
        elif r==0:
            T.append(L('Schreiben: one reply to a telc task (4 Leitpunkte, 30 min), compare with the model','../Schreiben/index.html#telc','s'));T.append(L('Read one Geschichte aloud','../Geschichten/index.html','r'));goal='One email.'
        elif r==1:
            T.append(L('Sprechen Teil 2: report a text, give your opinion, aloud','../Sprechen/index.html#teil2','s'));T.append(L('Playground: Sprechen Teil 2 task','%ssprechen&teil=2'%PG,'p'));goal='Teil 2 aloud.'
        elif r==2:
            T.append(L('Sprechen Teil 3: plan together, propose and react','../Sprechen/index.html#teil3','s'));T.append(L('Playground: one Lesen round','%slesen'%PG,'p'));goal='Teil 3 aloud.'
        else:
            T.append(L('Hören: one Playground round, then read the explanations','%shoeren'%PG,'p'));T.append(L('Sprechen Teil 1 without notes','../Sprechen/index.html#teil1','s'));goal='Hören and Teil 1.'
    elif i<=23:
        ph='Phase 2 · Extra lessons N1-N18 (Tag 15-23)';k=i-15
        ns=LK2[2*k:2*k+2]
        T=[W]
        for n,ti in ns: T.append(L('Extra lesson N%d: %s'%(n,ti),'../Lektionen/N%d.html'%n,'g'))
        c=k%3
        if c==0: T.append(L('Schreiben: informal and semi-formal reply, 30 min each','../Schreiben/index.html#telc','s'));goal='Two emails.'
        elif c==1: T.append(L('Sprechen Teil 2 and Teil 3, one task each, aloud','../Sprechen/index.html#teil2','s'));goal='Teil 2 and 3.'
        else: T.append(L('Lesen and Hören: one Playground round each','%slesen'%PG,'p'));goal='Lesen and Hören.'
    else:
        ph='Phase 3 · Mock tests and exam skills (Tag 24-28)';mt={24:1,25:2,27:3,28:4}.get(i)
        if i==26:
            T=[WORDS(i),L('Official telc Übungstest 1 from your book: timed, note your score per part','../Modelltests/index.html','m'),L('Handwritten email, 30 minutes','../Schreiben/index.html#telc','s'),L('Mark every mistake and write the rule next to it','../Modelltests/index.html','g')];goal='Official test with scores.'
        else:
            T=[WORDS(i),L('Mock test %d: Lesen, Sprachbausteine, Hören (timed, ~110 min), then copy answers onto an answer sheet (Antwortbogen)'%mt,'../Modelltests/mock-test-%02d/index.html'%mt,'m'),
               L('Write the Schreiben task BY HAND in 30 minutes','../Modelltests/mock-test-%02d/index.html'%mt,'m'),
               L('Mark every mistake, write the rule next to it','../Modelltests/index.html','g')]
            goal='Mock test %d with score.'%mt
            if i==27: T.append(L('Speaking simulation with a real partner: 20 minutes preparation, then Teil 1, 2, 3 timed (15 minutes)','../Sprechen/index.html','s'))
            else: T.append(L('Speak Teil 1, 2 and 3 aloud (record, listen once)','../Sprechen/index.html','s'))
    days.append({'n':i,'ph':ph,'goal':goal,'t':T})
PH={}
rows=[]
for d in days:
    items=''.join('<li><label><input type="checkbox" data-k="%d.%d"><span>%s</span></label>%s</li>'%(d['n'],j,html.escape(t['t']),(' <a class="go" href="%s">open</a>'%html.escape(t['h'])) if t['h'] else '') for j,t in enumerate(d['t']))
    head=''
    if not rows or days[d['n']-2]['ph']!=d['ph']: head='<h2 class="ph">%s</h2>'%html.escape(d['ph'])
    rows.append('%s<article class="day" id="d%d" data-n="%d"><header><b>Tag %d</b><span class="dt"></span><span class="gl">%s</span></header><ul>%s</ul></article>'%(head,d['n'],d['n'],d['n'],html.escape(d['goal']),items))
PAGE='''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>28-Tage-Plan · telc B1</title><link rel="icon" type="image/png" href="../icon-192.png"><style>
:root{--bg:#f4f1ea;--ink:#14262b;--mut:#5b6b70;--ac:#ffd400;--g:#0b6b4a;--line:#dcd6c6}*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Segoe UI",system-ui,sans-serif}
header.top{background:var(--ink);color:#fff;padding:16px}.w{max-width:820px;margin:0 auto}header.top a{color:var(--ac);font-weight:700;text-decoration:none}
h1{margin:.3em 0 .1em;font-size:1.6rem}.sub{margin:0;color:#c9d6d9;font-size:.92rem}
.ctl{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line);padding:8px 12px}.ctl .w{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.pb{flex:1;min-width:140px;height:12px;background:#eee7d3;border-radius:9px;overflow:hidden}.pb i{display:block;height:100%;background:var(--g);width:0}
input[type=date]{font:inherit;padding:3px 6px;border:1px solid var(--line);border-radius:8px}
main{max-width:820px;margin:0 auto;padding:6px 14px 90px}.info{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:14px 0}
.info ul{margin:6px 0 0 18px;padding:0}h2.ph{margin:26px 0 8px;border-bottom:3px solid var(--ac);padding-bottom:3px;font-size:1.25rem}
.day{background:#fff;border:1px solid var(--line);border-radius:12px;margin:10px 0;padding:10px 14px}.day.today{outline:3px solid var(--ac)}.day.done{opacity:.6}
.day header{display:flex;gap:10px;flex-wrap:wrap;align-items:baseline;margin-bottom:4px}.dt{color:var(--mut);font-size:.85rem}.gl{color:var(--g);font-size:.88rem;margin-left:auto}
.day ul{list-style:none;margin:0;padding:0}.day li{padding:5px 0;border-top:1px dashed var(--line)}.day label{display:flex;gap:9px;align-items:flex-start;cursor:pointer}
input[type=checkbox]{width:20px;height:20px;margin-top:2px;flex:none}.go{font-weight:700;color:#1d4f7a;white-space:nowrap}
</style></head><body><header class="top"><div class="w"><a href="../index.html">← Übersicht</a><h1>28-Tage-Plan</h1><p class="sub">All B1 content in 28 days · about 4 to 5 hours a day · the remaining days before the exam are for repeating and mock tests</p></div></header>
<div class="ctl"><div class="w"><label>Start: <input type="date" id="st"></label><span id="cd"></span><div class="pb"><i id="bar"></i></div><b id="pc">0 %</b></div></div>
<main><div class="info"><b>How to use it</b><ul><li>Each day has 4 to 5 tasks, about 4 to 5 hours in total. Tick them when done; your progress stays on this device.</li>
<li>Set your start date above. Today's day gets a yellow frame. If you miss a day, do not stack two days: finish the unticked tasks first.</li>
<li>Priority if time is short: Schreiben (45 points) and Sprechen (the oral part is a separate pass), then Sprachbausteine and Hören.</li>
<li>After Tag 28: redo mock tests 6 and 7, repeat your weakest parts, and read the Plan45 final days. Nobody can promise a pass, but this covers every exam part and all grammar topics on the site.</li><li>Speak every day. Say answers and phrases aloud, not only in your head.</li></ul></div>
@@ROWS@@</main><script>
const K='plan45:',$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const g=(k,d)=>{try{return JSON.parse(localStorage.getItem(K+k))??d}catch(e){return d}},s=(k,v)=>{try{localStorage.setItem(K+k,JSON.stringify(v))}catch(e){}};
let st=g('start',null);if(!st){const t=new Date();st=t.toISOString().slice(0,10);s('start',st)}$('#st').value=st;
const done=g('done',{});
function upd(){const b=$$('input[type=checkbox]');let c=0;b.forEach(x=>{x.checked=!!done[x.dataset.k];if(x.checked)c++});
 $$('.day').forEach(d=>d.classList.toggle('done',[...d.querySelectorAll('input')].every(i=>i.checked)));
 const p=Math.round(c/b.length*100);$('#bar').style.width=p+'%';$('#pc').textContent=p+' %';
 const s0=new Date($('#st').value+'T00:00:00'),t=new Date();t.setHours(0,0,0,0);const idx=Math.round((t-s0)/864e5)+1;
 $$('.day').forEach(d=>{const n=+d.dataset.n,dt=new Date(s0);dt.setDate(dt.getDate()+n-1);d.querySelector('.dt').textContent=dt.toLocaleDateString('de-DE',{weekday:'short',day:'numeric',month:'short'});d.classList.toggle('today',n===idx)});
 $('#cd').textContent=idx<1?'starts in '+(1-idx)+' days':idx>28?'learning done, now repeat':'Tag '+idx+' of 28';}
document.addEventListener('change',e=>{if(e.target.dataset&&e.target.dataset.k){if(e.target.checked)done[e.target.dataset.k]=1;else delete done[e.target.dataset.k];s('done',done);upd()}});
$('#st').onchange=()=>{s('start',$('#st').value);upd()};upd();
const t=document.querySelector('.day.today');if(t)t.scrollIntoView({block:'center'});
</script></body></html>'''
os.makedirs(os.path.join(D,'Plan28'),exist_ok=True)
open(os.path.join(D,'Plan28','index.html'),'w',encoding='utf-8').write(PAGE.replace('@@ROWS@@',''.join(rows)))
print('ok',len(days))
