#!/usr/bin/env python3
"""Builds docs/Plan45/index.html: a 45-day compressed telc B1 plan (about 2 h a day) linking to existing pages."""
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
LK=[(2,'Imperative'),(10,'Word order'),(11,'Articles and pronouns'),(12,'Reflexive verbs'),(13,'Verbs with prepositions'),(5,'um … zu / damit'),(6,'Two-part connectors'),(16,'Relative clauses 2'),(17,'Fixed phrases'),(18,'Numbers, dates, times'),(3,'Präteritum')]
LK2=[(2, 'Imperative'), (3, 'Präteritum of regular verbs'), (4, 'Future and werden'), (5, 'um … zu / damit'), (6, 'Two-part connectors'), (7, 'Konjunktiv II of the past'), (8, 'Passive Präteritum and lassen'), (9, 'n-declension, man/jemand, word building'), (10, 'Word order'), (11, 'Articles, possessives, pronouns'), (12, 'Reflexive verbs'), (13, 'Verbs with prepositions'), (14, 'Participle I and II as adjective'), (15, 'Genitive'), (16, 'Relative clauses 2'), (17, 'Fixed phrases'), (18, 'Numbers, dates, times'), (1, 'Pronunciation')]
def L(t,h,k=''): return {'t':t,'h':h,'k':k}
days=[]
for i in range(1,62):
    T=[]; ph=''; goal=''
    if i<=18:
        ph='Phase 1 · Basics (Tag 1-18)'
        gi=[2*(i-1),2*(i-1)+1] if i>=1 else [0]
        # 24 grammar topics in 18 days: days 1-12 one topic, days 13-18 two topics
        idx=list(range(i-1,i)) if i<=12 else [12+2*(i-13),12+2*(i-13)+1]
        gs=[GR[k] for k in idx if k<len(GR)]
        T.append(L('Learn 20 new words and say each aloud 3 times','../Wortschatz/index.html','w'))
        for n,ti in gs:
            f=day(n); T.append(L('Grammar: '+ti+' (read, then do the exercises)',('../%s/day.html'%f) if f else '../index.html#plan','g'))
        r=i%3
        if i<=5:
            T.append(L('Sprechen Teil 1: learn 2 of the 7 points as full sentences (name, origin, city, job, hobby…)','../Sprechen/index.html#teil1','s'))
            T.append(L('Schreiben basics: greeting and closing for du and Sie','../Schreiben/index.html#grundlagen','s')); goal='Introduce yourself in 7 sentences.'
        elif r==0:
            T.append(L('Schreiben: write one reply to a telc task (4 Leitpunkte), then compare with the model','../Schreiben/index.html#telc','s'))
            T.append(L('Read one Geschichte aloud (10 min)','../Geschichten/index.html','r')); goal='One email written by yourself.'
        elif r==1:
            T.append(L('Sprechen Teil 2: report a text in your own words, say it aloud','../Sprechen/index.html#teil2','s'))
            T.append(L('Playground: one Sprechen Teil 2 task','%ssprechen&teil=2'%PG,'p')); goal='Report and opinion aloud, 2 minutes.'
        else:
            T.append(L('Sprechen Teil 3: plan together, practise proposing and reacting','../Sprechen/index.html#teil3','s'))
            T.append(L('Playground: one Lesen or Hören round','%slesen'%PG,'p')); goal='Agree a time and place aloud.'
    elif i<=28:
        ph='Phase 2 · Extra grammar and Wortschatz (Tag 19-28)'; k=i-19
        ns=[(LK2[2*k]),(LK2[2*k+1])] if 2*k+1<len(LK2) else [LK2[-1]]
        T.append(L('Learn 20 new words and review the old ones','../Wortschatz/index.html','w'))
        for n,ti in ns: T.append(L('Extra lesson N%d: %s'%(n,ti),'../Lektionen/N%d.html'%n,'g'))
        c=k%4
        if c==0:
            T.append(L('Schreiben: one informal and one semi-formal reply, each in 30 minutes','../Schreiben/index.html#telc','s')); goal='Two emails in time.'
        elif c==1:
            T.append(L('Sprechen Teil 2: two different topics, 2 minutes each','../Sprechen/index.html#teil2','s')); goal='Two topics reported and discussed.'
        elif c==2:
            T.append(L('Sprechen Teil 3: two planning cards with a partner (or aloud alone)','../Sprechen/index.html#teil3','s')); goal='Two plans agreed aloud.'
        else:
            T.append(L('Sprechen Teil 1 without notes, then answer questions','../Sprechen/index.html#teil1','s')); goal='Teil 1 without notes.'
        T.append(L('Playground: one round of Hören or Lesen','%s%s'%(PG,'hoeren' if k%2 else 'lesen'),'p'))
    elif i<=35:
        ph='Phase 3 · Every exam part, full practice (Tag 29-35)'; k=i-29
        part=['Lesen','Sprachbausteine','Hören','Schreiben','Sprechen','Lesen + Hören','Schreiben + Sprechen'][k]
        T.append(L('Learn 20 new words, review all old ones','../Wortschatz/index.html','w'))
        T.append(L('Exam part full practice: %s (timed, then check every answer)'%part,'../Modelltests/index.html','m'))
        T.append(L('Playground: two rounds of the weakest part','%s%s'%(PG,'schreiben' if 'Schreiben' in part else 'sprechen' if 'Sprechen' in part else 'hoeren' if 'Hören' in part else 'lesen'),'p'))
        T.append(L('Write down every mistake and the rule behind it','','g')); goal='Full practice: '+part+'.'
    elif i<=42:
        ph='Phase 4 · Mock tests (Tag 36-42)'; mt=i-35
        T=[L('Mock test %d: Lesen, Sprachbausteine and Hören (timed, ~110 min)'%mt,'../Modelltests/mock-test-%02d/index.html'%mt,'m'),
           L('Write the Schreiben task of this mock test in 30 minutes','../Modelltests/mock-test-%02d/index.html'%mt,'m'),
           L('Mark every mistake and write the correct answer next to it','../Modelltests/index.html','g'),
           L('Speak the Sprechen parts aloud (record on your phone, listen once)','../Sprechen/index.html','s')]
        goal='A full mock test with your score noted.'
    elif i==43:
        ph='Phase 4 · Mock tests (Tag 36-42)'; goal='Fix your repeated mistakes.'
        T=[L('Review all mistake notes from the mocks and redo those exercises','../Modelltests/index.html','g'),L('Repeat the weakest exam part once more, timed','../Modelltests/index.html','m'),L('Speak Teil 1, 2 and 3 once each, aloud','../Sprechen/index.html','s')]
    elif i==44:
        ph='Phase 4 · Final'; goal='Everything repeated, early bedtime.'
        T=[L('Repeat the email templates and connector list','../Schreiben/index.html#vergleich','s'),L('Say Teil 1 and the Teil 2 / Teil 3 phrases aloud','../Sprechen/index.html','s'),L('Check the telc exam-day checklist (ID, pens, time, place)','../index.html#guide','g'),L('Review your mistake list from the mock tests','../Modelltests/index.html','m')]
    elif i==45:
        ph='Phase 4 · Final'; goal='Rest. Short and light.'
        T=[L('30 minutes: read the phrase lists once, no new material','../Sprechen/index.html#telc','s'),L('Pack your documents and plan the way to the exam','../index.html#guide','g'),L('Go to bed early','','')]
    elif i==46:
        ph='Exam 1'; goal='EXAM DAY 1 (about day 45 from today).'
        T=[L('Exam day: be early, bring ID and pens, speak and write calmly','../index.html#guide','g'),L('Straight after: write down which parts felt weak (Lesen, Hören, Sprachbausteine, Schreiben, Sprechen)','','')]
    elif i==47:
        ph='Phase 5 · Second attempt'; goal='Know your weak parts.'
        T=[L('Rest, then list the weakest 2 parts from exam 1 and the mistakes you remember','../Modelltests/index.html','m'),L('Light review: 15 words and one Geschichte aloud','../Geschichten/index.html','r')]
    elif i<=59:
        ph='Phase 5 · Second attempt'; k=i-48; wk=['Schreiben','Sprechen','Sprachbausteine','Hören','Lesen','Sprechen']
        part=wk[k%len(wk)]
        T=[L('Weak-spot work: %s (your two weakest parts first, redo what you got wrong)'%part,'../Schreiben/index.html#telc' if part=='Schreiben' else ('../Sprechen/index.html#telc' if part=='Sprechen' else '../Modelltests/index.html'),'s'),
           L('Playground round: %s'%part,PG+('schreiben' if part=='Schreiben' else 'sprechen' if part=='Sprechen' else 'hoeren' if part=='Hören' else 'lesen'),'p'),
           L('Redo one old mock test part under time (%s)'%part,'../Modelltests/mock-test-%02d/index.html'%(k%7+1),'m'),
           L('15 new or weak words and one story aloud','../Wortschatz/index.html','w')]
        goal='Repair: '+part+'.'
    elif i==60:
        ph='Phase 5 · Second attempt'; goal='Light review, rest.'
        T=[L('Repeat templates and Sprechen phrases once','../Schreiben/index.html#vergleich','s'),L('Pack documents, early bedtime','../index.html#guide','g')]
    else:
        ph='Exam 2'; goal='EXAM DAY 2 (about day 60 from today).'
        T=[L('Exam day: calm start, ID and pens, one change from last time (e.g. start with the weak part)','../index.html#guide','g')]
    days.append({'n':i,'ph':ph,'goal':goal,'t':T})
PH={}
rows=[]
for d in days:
    items=''.join('<li><label><input type="checkbox" data-k="%d.%d"><span>%s</span></label>%s</li>'%(d['n'],j,html.escape(t['t']),(' <a class="go" href="%s">open</a>'%html.escape(t['h'])) if t['h'] else '') for j,t in enumerate(d['t']))
    head=''
    if not rows or days[d['n']-2]['ph']!=d['ph']: head='<h2 class="ph">%s</h2>'%html.escape(d['ph'])
    rows.append('%s<article class="day" id="d%d" data-n="%d"><header><b>Tag %d</b><span class="dt"></span><span class="gl">%s</span></header><ul>%s</ul></article>'%(head,d['n'],d['n'],d['n'],html.escape(d['goal']),items))
PAGE='''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>45-Tage-Plan · telc B1</title><link rel="icon" type="image/png" href="../icon-192.png"><style>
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
</style></head><body><header class="top"><div class="w"><a href="../index.html">← Übersicht</a><h1>45-Tage-Plan + Zweitversuch</h1><p class="sub">All learning done by Tag 43 · exam 1 about day 45–46, exam 2 about day 60–61 · about 2 to 3 hours a day · every task opens the right page</p></div></header>
<div class="ctl"><div class="w"><label>Start: <input type="date" id="st"></label><span id="cd"></span><div class="pb"><i id="bar"></i></div><b id="pc">0 %</b></div></div>
<main><div class="info"><b>How to use it</b><ul><li>Each day has 4 tasks of about 30 minutes. Tick them when done; your progress stays on this device.</li>
<li>Set your start date above. Today's day gets a yellow frame. If you miss a day, do not stack two days: finish the unticked tasks first.</li>
<li>Priority if time is short: Schreiben (45 points) and Sprechen (the oral part is a separate pass), then Sprachbausteine and Hören.</li>
<li>Speak every day. Say answers and phrases aloud, not only in your head.</li></ul></div>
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
 $('#cd').textContent=idx<1?'starts in '+(1-idx)+' days':idx>61?'plan finished':'Tag '+idx+' of 61';}
document.addEventListener('change',e=>{if(e.target.dataset&&e.target.dataset.k){if(e.target.checked)done[e.target.dataset.k]=1;else delete done[e.target.dataset.k];s('done',done);upd()}});
$('#st').onchange=()=>{s('start',$('#st').value);upd()};upd();
const t=document.querySelector('.day.today');if(t)t.scrollIntoView({block:'center'});
</script></body></html>'''
os.makedirs(os.path.join(D,'Plan45'),exist_ok=True)
open(os.path.join(D,'Plan45','index.html'),'w',encoding='utf-8').write(PAGE.replace('@@ROWS@@',''.join(rows)))
print('ok',len(days))
