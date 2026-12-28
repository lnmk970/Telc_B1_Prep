# -*- coding: utf-8 -*-
"""Sprechen Themen: Teil 1 (my data), Teil 2 (opinion cards), Teil 3 (plan dialogues). Builds docs/Sprechen/themen/index.html"""
import os, re, html, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from data_t1 import T1, T1_INTRO, T1_ASK, T1_TIPS
from data_t2a import T2A
from data_t2b import T2B, QUICK, T2_PHR, T2_TIPS
from data_t3a import T3A
from data_t3b import T3S, T3_STEPS, T3_TIME, T3_TIPS
from data_t1b import T1B
from data_t2c import T2C, QUICK2
from data_t3c import T3C, T3S2
T1 = T1 + T1B
T2B = T2B + T2C
QUICK = QUICK + QUICK2
T3A = T3A + T3C
T3S = T3S + T3S2

OUT = os.path.join(HERE, '..', 'sprechen_merge', 'parts')
e = html.escape

def mk(s):
    s = e(s, quote=False)
    s = re.sub(r'\{\{(.+?)\}\}', r'<u class="re">\1</u>', s)
    return s

def de_en(de, en, cls='de'):
    return '<div class="%s">%s</div><div class="en">%s</div>' % (cls, mk(de), mk(en))

CSS = '''
:root{--bg:#f4f1ea;--ink:#14262b;--mut:#5b6b70;--card:#fff;--ac:#ffd400;--blue:#1d4f7a;--g:#0b6b4a;--r:#a3281f;--line:#dcd6c6}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Segoe UI",system-ui,sans-serif}
header{background:var(--ink);color:#fff;padding:18px 16px 14px}.wrap{max-width:900px;margin:0 auto}
header a{color:#ffd400;text-decoration:none;font-weight:700}h1{margin:.3em 0 .1em;font-size:1.7rem}.sub{margin:0;color:#c9d6d9;font-size:.95rem}
.bar{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line);padding:8px 12px}.bar .wrap{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.bar a,.bar button{font:700 .85rem inherit;font-family:inherit;color:var(--ink);text-decoration:none;background:#f0ece0;border:1px solid var(--line);border-radius:99px;padding:5px 11px;cursor:pointer}
.bar a:hover,.bar button:hover{background:var(--ac)}.bar .sp{flex:1}
main{max-width:900px;margin:0 auto;padding:6px 14px 90px}section{margin-top:30px;scroll-margin-top:56px}h2{font-size:1.4rem;margin:0 0 10px;border-bottom:3px solid var(--ac);padding-bottom:4px}
h3{margin:16px 0 6px;font-size:1.05rem}h2 small{font-weight:600;color:var(--mut);font-size:.8rem;margin-left:6px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:8px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:10px}
.en{color:var(--g);font-size:.92rem}body.noen .en{display:none}
u.re{text-decoration:none;background:#fff0a0;border-radius:3px;padding:0 2px;border-bottom:2px solid var(--ac)}
.tip{background:#fff7cc;border-left:4px solid var(--ac);padding:6px 10px;border-radius:6px;font-size:.93rem;margin:.6em 0 0}
.note{background:#fdeceb;border-left:4px solid var(--r);padding:6px 10px;border-radius:6px;font-size:.93rem;margin:.6em 0 0}
ul,ol{margin:.3em 0;padding-left:1.25em}li{margin:.25em 0}
details.tc{background:var(--card);border:1px solid var(--line);border-radius:12px;margin:8px 0;padding:0}
details.tc>summary{cursor:pointer;padding:10px 14px;font-weight:700;list-style:none;display:flex;gap:8px;align-items:center;flex-wrap:wrap}
details.tc>summary::-webkit-details-marker{display:none}
details.tc>summary:before{content:"\\25B8";color:var(--blue)}details.tc[open]>summary:before{content:"\\25BE"}
details.tc>summary small{color:var(--mut);font-weight:600;font-size:.82rem}
details.tc .in{padding:0 14px 12px}
details.tc.done>summary{background:#e6f4ea;border-radius:12px}
.chk{margin:0 10px 0 0;cursor:pointer;display:inline-flex;align-items:center}.chk input{width:20px;height:20px;accent-color:#1fa971;cursor:pointer}
.sec{border-top:1px dashed var(--line);margin-top:10px;padding-top:6px}
.lab{display:inline-block;background:var(--ink);color:#fff;border-radius:6px;font-size:.75rem;font-weight:700;padding:1px 8px;margin-right:6px}
.lab.b{background:var(--blue)}.lab.g{background:var(--g)}.lab.r{background:var(--r)}
.box{background:#f8f6ee;border:1px solid var(--line);border-radius:10px;padding:8px 12px;margin:6px 0}
.box .who{font-weight:700;font-size:.85rem;color:var(--blue)}
.step{margin:5px 0}
.dl{margin:6px 0}.dl .row{display:flex;gap:8px;margin:7px 0}.dl .nm{flex:0 0 74px;font-weight:700;font-size:.85rem;color:var(--blue);padding-top:2px}.dl .P .nm{color:var(--r)}
.dl .P .de,.dl .P .en{opacity:.9}
.pts{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0}.pts span{background:#eef3f7;border:1px solid #cfdbe5;border-radius:8px;padding:3px 9px;font-size:.9rem}
.plan{background:#e6f4ea;border-left:4px solid var(--g);padding:6px 10px;border-radius:6px;margin-top:8px}
.tool{position:sticky;top:46px;z-index:4;background:var(--bg);padding:8px 0}
.tool input{width:100%;padding:9px 12px;border:1px solid var(--line);border-radius:10px;font:inherit}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}.chips button{font:600 .82rem inherit;font-family:inherit;border:1px solid var(--line);background:#fff;border-radius:99px;padding:3px 10px;cursor:pointer}
.chips button.on{background:var(--ac);border-color:#c9a900}
table{border-collapse:collapse;width:100%;font-size:.93rem;background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden}th{background:#f0ece0;text-align:left;padding:6px 8px}td{padding:6px 8px;border-top:1px solid var(--line);vertical-align:top}
.cnt{color:var(--mut);font-size:.88rem;margin:4px 0}
@media print{.bar,.tool{display:none}details.tc>*{display:block}}
'''

# ---------------- Teil 1 ----------------
def t1_card(t):
    o = '<div class="sec"><span class="lab">1</span><b>Model: how I can say it</b></div>'
    o += '<div class="box">' + ''.join('<div class="step">%s</div>' % de_en(d, n) for d, n in t['model']) + '</div>'
    o += '<div class="sec"><span class="lab b">2</span><b>Examiner asks, I answer</b></div>'
    for q, qe, a, ae in t['qa']:
        o += '<div class="box"><div class="who">Prüfer / Prüferin:</div>%s<div class="who" style="margin-top:4px">Ich:</div>%s</div>' % (de_en(q, qe), de_en(a, ae))
    o += '<div class="sec"><span class="lab g">3</span><b>I ask my partner</b></div><ul>' + ''.join('<li>%s</li>' % de_en(d, n) for d, n in t['pq']) + '</ul>'
    return o

def card(part, cid, title_de, title_en, cat, body, small=''):
    q = (title_de + ' ' + title_en + ' ' + cat).lower()
    return ('<details class="tc" id="%s" data-part="%s" data-cat="%s" data-q="%s"><summary>'
            '<label class="chk" title="Mark as practised" onclick="event.stopPropagation()"><input type="checkbox" data-k="%s" aria-label="geübt"></label>'
            '<span>%s <small>%s</small></span></summary><div class="in">%s</div></details>'
            % (cid, part, e(cat), e(q), cid, e(title_de), e(title_en + (' · ' + small if small else '')), body))

def phr_table(rows):
    return '<table><tr><th>Wann?</th><th>Frequent sentences</th></tr>' + ''.join(
        '<tr><td><b>%s</b><div class="en">%s</div></td><td>%s</td></tr>' % (e(a), e(b), '<br>'.join(mk(x) for x in c)) for a, b, c in rows) + '</table>'

def chips(cats, part):
    return '<div class="chips" data-part="%s"><button class="on" data-c="">Alle</button>%s</div>' % (part, ''.join('<button data-c="%s">%s</button>' % (e(c), e(c)) for c in cats))

# ---------------- Teil 2 ----------------
def t2_card(c):
    A, B = c['A'], c['B']
    o = '<div class="grid"><div class="box"><div class="who">Mein Text · %s</div>%s</div><div class="box"><div class="who">Text des Partners · %s</div>%s</div></div>' % (
        e(A[0]), de_en(A[1], A[2]), e(B[0]), de_en(B[1], B[2]))
    o += '<div class="tip"><b>Aufgabe:</b> Lies deinen Text. Berichte kurz, sage deine Meinung, erzähle von deinen Erfahrungen. Danach sprecht ihr zusammen.<div class="en">Task: read your text. Report briefly, give your opinion, tell about your experience. Then talk together.</div></div>'
    o += '<div class="sec"><span class="lab">1</span><b>Bericht</b></div><div class="box">%s</div>' % de_en(*c['bericht'])
    o += '<div class="sec"><span class="lab b">2</span><b>Meine Meinung</b></div><div class="box">%s</div>' % de_en(*c['meinung'])
    o += '<div class="sec"><span class="lab g">3</span><b>Meine Erfahrung</b></div><div class="box">%s</div>' % de_en(*c['erf'])
    o += '<div class="sec"><span class="lab r">4</span><b>Reaktion auf den Partner</b></div><div class="box">%s</div>' % de_en(*c['react'])
    q, qe, a, ae = c['frage']
    o += '<div class="sec"><span class="lab">5</span><b>Frage an den Partner und Antwort</b></div><div class="box"><div class="who">Ich:</div>%s<div class="who" style="margin-top:4px">Partner fragt zurück · meine Antwort:</div>%s</div>' % (de_en(q, qe), de_en(a, ae))
    return o

def quick_card(q):
    de, en, p, pe, c, ce = q
    body = ('<div class="box"><b>Pro</b>%s<b>Kontra</b>%s</div>' % (de_en('{{Ein Vorteil ist:}} ' + p, 'An advantage: ' + pe), de_en('{{Ein Nachteil ist:}} ' + c, 'A disadvantage: ' + ce)) +
            '<div class="tip">Build your answer with the Teil 2 order: %s<div class="en">Report the text · opinion + reason · own experience · react · ask your partner.</div></div>' % mk('{{In meinem Text geht es um}} „%s“. {{Meiner Meinung nach}} … {{Zu meiner Erfahrung:}} … {{Und du?}}' % de))
    return body

# ---------------- Teil 3 ----------------
def t3_card(c):
    o = '<div class="box"><div class="who">Situation</div>%s</div>' % de_en(*c['sit'])
    o += '<div class="pts">' + ''.join('<span>%s <span class="en" style="border:0;padding:0;background:none"> · %s</span></span>' % (e(d), e(n)) for d, n in c['pts']) + '</div>'
    o += '<div class="dl">'
    for who, de, en in c['dlg']:
        nm = 'Ich (Manoj)' if who == 'M' else 'Partner/in'
        o += '<div class="row %s"><div class="nm">%s</div><div>%s</div></div>' % (who, nm, de_en(de, en))
    o += '</div><div class="plan"><b>Plan:</b> %s<div class="en">%s</div></div>' % (e(c['plan'][0]), e(c['plan'][1]))
    return o

def skel_card(s):
    de, en, pts, pd, pe = s
    o = '<div class="pts">' + ''.join('<span>%s</span>' % e(p) for p in pts) + '</div>'
    o += '<div class="dl">'
    o += '<div class="row M"><div class="nm">Ich</div><div>%s</div></div>' % de_en('{{Hallo! Wir wollen ja}} … (%s). {{Hast du eine Idee, wie wir das organisieren können?}}' % de, 'Hello! We want to … Do you have an idea how we can organise this?')
    for p in pts:
        o += '<div class="row M"><div class="nm">Ich</div><div>%s</div></div>' % de_en('Zu „%s“: {{Ich schlage vor, dass wir …}} {{Was meinst du?}}' % p, 'For this point: I suggest that we … What do you think?')
        o += '<div class="row P"><div class="nm">Partner/in</div><div>%s</div></div>' % de_en('{{Das ist eine gute Idee.}} / {{Ja, aber …}}', 'That is a good idea. / Yes, but …')
    o += '<div class="row M"><div class="nm">Ich</div><div>%s</div></div>' % de_en('{{Also, zusammengefasst:}} ' + pd, 'So, in summary: ' + pe)
    o += '</div>'
    return o

def build():
    cats2 = sorted({c['cat'] for c in T2A + T2B})
    cats3 = sorted({c['cat'] for c in T3A} | {'Weitere Situationen'})
    n2 = len(T2A) + len(T2B) + len(QUICK)
    n3 = len(T3A) + len(T3S)

    h = ['<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
         '<title>Sprechen Themen – Teil 1, 2, 3 | telc B1</title><style>%s</style></head><body>' % CSS]
    h.append('<header><div class="wrap"><a href="../">&larr; Sprechen</a><h1>Sprechen: alle Themen</h1><p class="sub">Teil 1 mit deinen Daten · Teil 2 Meinungen · Teil 3 Planen zu zweit · {{}}</p></div></header>'.replace('{{}}', 'Satzbausteine markiert'))
    h.append('<div class="bar"><div class="wrap"><a href="#th1">Teil 1</a><a href="#th2">Teil 2</a><a href="#th3">Teil 3</a><span class="sp"></span><button id="bEn">Englisch: an</button><button id="bAll">Alle aufklappen</button></div></div>')
    h.append('<main>')
    h.append('<div class="card"><b>So benutzt du die Seite</b><ul><li>Choose a Teil, search for a topic or pick a category and open the card.</li><li>Read the German aloud 3 times. The <u class="re">marked phrases</u> are the ones you can reuse in every topic.</li><li>Tick “geübt” when you can say it almost without reading.</li></ul>'
             '<div class="note"><b>Wichtig:</b> The topic lists come from public telc practice collections (topic names only, texts are my own). The real exam may bring other topics, so learn the <b>structure</b>, not the sentences by heart. The experiences in the model answers are examples built from your Geschichten; if something is not true for you, change it. Your German has not been checked by a German teacher yet.</div></div>')
    h.append('<div class="tool"><input id="q" type="search" placeholder="Thema suchen / search a topic (z. B. Umwelt, Konzert, Hochzeit)"><div class="cnt" id="cnt"></div></div>')

    # Teil 1
    h.append('<section id="th1"><h2>Teil 1 · Einander kennenlernen <small>about 3 min · 15 points</small></h2>')
    for ti, tx in T1_INTRO:
        h.append('<div class="card"><b>%s</b><div>%s</div></div>' % (e(ti), e(tx)))
    h.append('<p class="cnt">%d topics with your own data (Geschichten S01–S06)</p>' % len(T1))
    for t in T1:
        h.append(card('1', 't1_' + t['id'], t['t'], t['te'], 'Teil 1', t1_card(t)))
    h.append('<h3>Fragen an den Partner <small>(you must ask 2–3)</small></h3><ul>' + ''.join('<li>%s</li>' % de_en(d, n) for d, n in T1_ASK) + '</ul>')
    h.append('<div class="tip">' + '<br>'.join(e(x) for x in T1_TIPS) + '</div></section>')

    # Teil 2
    h.append('<section id="th2"><h2>Teil 2 · Über ein Thema sprechen <small>about 6 min · 30 points</small></h2>')
    h.append('<div class="card"><b>Official format</b><div class="en" style="display:block">You and your partner each get a different short text (about 55–65 words) with the opinion of a named person on the same topic. You prepare 20 minutes (together with Teil 3). You report your text, give your opinion, tell your experience, react to your partner and ask questions.</div>'
             '<div class="tip"><b>Reihenfolge:</b> 1 Bericht · 2 Meinung + Grund · 3 Erfahrung (auch Heimat) · 4 Reaktion · 5 Frage an den Partner</div></div>')
    h.append('<h3>Satzbausteine für alle Themen <small>(frequent sentences)</small></h3>' + phr_table(T2_PHR))
    h.append('<div class="tip">' + '<br>'.join(e(x) for x in T2_TIPS) + '</div>')
    h.append('<h3>%d vollständige Themen <small>(with texts A/B and a full model answer)</small></h3>' % (len(T2A) + len(T2B)))
    h.append(chips(cats2, '2'))
    for c in T2A + T2B:
        h.append(card('2', 't2_' + c['id'], c['t'], c['te'], c['cat'], t2_card(c)))
    h.append('<h3>Weitere Themen: Kurzkarten <small>(%d topics, pro and contra)</small></h3>' % len(QUICK))
    for i, q in enumerate(QUICK):
        h.append(card('2', 't2q_%d' % i, q[0], q[1], 'Kurzkarte', quick_card(q)))
    h.append('</section>')

    # Teil 3
    h.append('<section id="th3"><h2>Teil 3 · Gemeinsam etwas planen <small>about 6 min · 30 points</small></h2>')
    h.append('<div class="card"><b>Official format</b><div class="en" style="display:block">You and your partner get the same situation card with 3–4 points (for example: where, when, who brings what). You plan the event together, like a real conversation between two people. You use “du”. Everybody must speak about equally.</div></div>')
    h.append('<h3>Der Ablauf: Vorschlagen · Reagieren · Aufteilen · Abschluss</h3>')
    h.append('<table><tr><th>Step</th><th>What to do</th><th>Frequent sentences</th></tr>' + ''.join(
        '<tr><td><b>%s</b><div class="en">%s</div></td><td class="en" style="display:table-cell">%s</td><td>%s</td></tr>' % (e(a), e(b), e(c), '<br>'.join(mk(x) for x in d)) for a, b, c, d in T3_STEPS) + '</table>')
    h.append('<h3>Mehr Satzbausteine</h3>' + phr_table(T3_TIME))
    h.append('<div class="tip">' + '<br>'.join(e(x) for x in T3_TIPS) + '</div>')
    h.append('<h3>%d Dialoge zu zweit <small>(Ich = Manoj, Partner/in = your partner)</small></h3>' % len(T3A))
    h.append(chips(cats3, '3'))
    for c in T3A:
        h.append(card('3', 't3_' + c['id'], c['t'], c['te'], c['cat'], t3_card(c)))
    h.append('<h3>Weitere Situationen <small>(%d topics: points + a ready skeleton)</small></h3>' % len(T3S))
    for i, s in enumerate(T3S):
        h.append(card('3', 't3s_%d' % i, s[0], s[1], 'Weitere Situationen', skel_card(s)))
    h.append('</section>')
    h.append('<p class="cnt">Gesamt: Teil 1 %d · Teil 2 %d · Teil 3 %d Themen.</p>' % (len(T1), n2, n3))
    h.append('</main>')
    h.append('''<script>
(function(){
var K='sp_done_v1',done={};try{done=JSON.parse(localStorage.getItem(K)||'{}')}catch(x){}
function sv(){try{localStorage.setItem(K,JSON.stringify(done))}catch(x){}}
document.querySelectorAll('input[data-k]').forEach(function(c){var k=c.dataset.k;if(done[k]){c.checked=true;c.closest('details').classList.add('done')}
 c.addEventListener('change',function(){done[k]=c.checked;if(!c.checked)delete done[k];c.closest('details').classList.toggle('done',c.checked);sv()})});
var cards=[].slice.call(document.querySelectorAll('details.tc')),q=document.getElementById('q'),cnt=document.getElementById('cnt'),cat={'2':'','3':''};
function f(){var s=q.value.trim().toLowerCase(),n=0;cards.forEach(function(d){var p=d.dataset.part,ok=(!s||d.dataset.q.indexOf(s)>-1)&&(!cat[p]||d.dataset.cat===cat[p]||p==='1');d.style.display=ok?'':'none';if(ok)n++});cnt.textContent=n+' / '+cards.length+' Themen'}
q.addEventListener('input',f);
document.querySelectorAll('.chips').forEach(function(w){w.addEventListener('click',function(ev){var b=ev.target.closest('button');if(!b)return;w.querySelectorAll('button').forEach(function(x){x.classList.remove('on')});b.classList.add('on');cat[w.dataset.part]=b.dataset.c;f()})});
var be=document.getElementById('bEn');be.addEventListener('click',function(){var o=document.body.classList.toggle('noen');be.textContent='Englisch: '+(o?'aus':'an')});
var ba=document.getElementById('bAll'),open=false;ba.addEventListener('click',function(){open=!open;cards.forEach(function(d){if(d.style.display!=='none')d.open=open});ba.textContent=open?'Alle zuklappen':'Alle aufklappen'});
if(location.hash){var t=document.querySelector(location.hash);if(t&&t.tagName==='DETAILS')t.open=true}
f();
})();
</script></body></html>''')
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, 'themen.html')
    open(p, 'w', encoding='utf-8').write('\n'.join(h))
    print('written', p, 'T1', len(T1), 'T2', n2, 'T3', n3)

if __name__ == '__main__':
    build()
