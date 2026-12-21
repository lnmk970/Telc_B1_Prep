# -*- coding: utf-8 -*-
import os, re, json, random, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data as D
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs')
e = html.escape
rnd = random.Random(20261221)

def shuffle_q(opts, ans):
    idx = list(range(len(opts))); rnd.shuffle(idx)
    return [opts[i] for i in idx], idx.index(ans)

DATA = {'topics': [], 't1': [], 't2': []}
for T in D.TOPICS:
    qs = []
    for s, o, a, w in T['qs']:
        o2, a2 = shuffle_q(o, a)
        qs.append([s, o2, a2, w])
    DATA['topics'].append({'id': T['id'], 'qs': qs})
for S in D.T1:
    g = []
    for o, a, w in S['gaps']:
        o2, a2 = shuffle_q(o, a); g.append([o2, a2, w])
    DATA['t1'].append({'text': S['text'], 'gaps': g})
for S in D.T2:
    box = sorted(S['box'], key=lambda x: x.lower())
    DATA['t2'].append({'text': S['text'], 'box': box, 'ans': S['ans'], 'why': S['why']})

def topic_html(T):
    ex = ''.join('<li><span class="de">%s</span> <span class="en">%s</span></li>' % (e(a), e(b)) for a, b in T['ex'])
    ru = ''.join('<li>%s</li>' % e(r) for r in T['rules'])
    return ('<details class="tp" id="t-%s" data-t="%s"><summary><b>%s</b> <small>%s</small><span class="sc" data-sc="%s"></span></summary>'
            '<div class="in"><h4>Rules <small class="de">Regeln</small></h4><ul class="ru">%s</ul>'
            '<h4>Examples</h4><ul class="exl">%s</ul>'
            '<p class="trap"><b>Typical trap:</b> %s</p><p class="tip"><b>Quick test:</b> %s</p>'
            '<h4>Train it <small>6 questions · tap the right answer</small></h4><div class="qz" data-t="%s"></div></div></details>'
            % (T['id'], T['id'], e(T['t']), e(T['te']), T['id'], ru, ex, e(T['trap']), e(T['trick']), T['id']))

TOP = ''.join(topic_html(T) for T in D.TOPICS)
EX = ''.join('<div class="card"><h3>%s · %s</h3><p class="mut">%s</p><p>%s</p><p class="en">%s</p></div>' % (e(a), e(b), e(c), e(d), '') for a, b, c, d in D.EXAM)
EX = ''.join('<div class="card"><h3>%s <small>%s</small></h3><p>%s</p><p class="en">%s</p></div>' % (e(a), e(b), e(c), e(d)) for a, b, c, d in D.EXAM)
METH = ''.join('<li><b>%s.</b> %s</li>' % (e(a), e(b)) for a, b in D.METHOD)
TR1 = ''.join('<li><b>%s.</b> %s</li>' % (e(a), e(b)) for a, b in D.TRAPS1)
TR2 = ''.join('<li><b>%s.</b> %s</li>' % (e(a), e(b)) for a, b in D.TRAPS2)

CSS = '''
:root{--bg:#f4f1ea;--ink:#14262b;--mut:#5b6b70;--card:#fff;--ac:#ffd400;--blue:#1d4f7a;--g:#0b6b4a;--r:#a3281f;--line:#dcd6c6}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Segoe UI",system-ui,sans-serif}
header{background:var(--ink);color:#fff;padding:18px 16px 14px}.wrap{max-width:900px;margin:0 auto}
header a{color:#ffd400;text-decoration:none;font-weight:700}h1{margin:.3em 0 .1em;font-size:1.7rem}.sub{margin:0;color:#c9d6d9;font-size:.95rem}
.bar{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line);padding:8px 12px}.bar .wrap{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.bar a,.bar button{font:700 .85rem inherit;font-family:inherit;color:var(--ink);text-decoration:none;background:#f0ece0;border:1px solid var(--line);border-radius:99px;padding:5px 11px;cursor:pointer}
.bar a:hover,.bar button:hover{background:var(--ac)}.bar .sp{flex:1}
main{max-width:900px;margin:0 auto;padding:6px 14px 90px}section{margin-top:30px;scroll-margin-top:56px}h2{font-size:1.35rem;margin:0 0 10px;border-bottom:3px solid var(--ac);padding-bottom:4px}
h2 small,summary small,h4 small{font-weight:600;color:var(--mut);font-size:.8rem;margin-left:6px}h3{margin:0 0 4px;font-size:1.02rem}h4{margin:14px 0 6px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:10px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px}.mut{color:var(--mut)}
.en{color:var(--g);font-size:.92rem}body.noen .en{display:none}.de{font-weight:600}
.tip{background:#fff7cc;border-left:4px solid var(--ac);padding:6px 10px;border-radius:6px;font-size:.93rem;margin:.6em 0 0}
.trap{background:#fdeceb;border-left:4px solid var(--r);padding:6px 10px;border-radius:6px;font-size:.93rem;margin:.6em 0 0}
details.tp{background:#fff;border:1px solid var(--line);border-radius:12px;margin:8px 0}
details.tp>summary{list-style:none;cursor:pointer;padding:12px 14px;display:flex;flex-wrap:wrap;align-items:center;gap:8px}details.tp>summary::-webkit-details-marker{display:none}
details.tp>summary b{font-size:1.08rem}details.tp[open]>summary{border-bottom:1px solid var(--line);background:#faf8f2;border-radius:12px 12px 0 0}
.sc{margin-left:auto;font:800 .72rem system-ui;padding:2px 9px;border-radius:99px;background:#eee;color:#555}.sc.ok{background:var(--g);color:#fff}.sc.mid{background:#a05a00;color:#fff}
.in{padding:4px 14px 14px}.ru,.exl{margin:.2em 0;padding-left:1.2em}.ru li,.exl li{margin:.25em 0}
.q{background:#faf8f2;border:1px solid var(--line);border-radius:10px;padding:10px 12px;margin:8px 0}.q .s{font-size:1.05rem;margin:0 0 8px}
.opts{display:flex;flex-wrap:wrap;gap:8px}.opts button{font:inherit;font-weight:700;background:#fff;border:2px solid var(--line);border-radius:10px;padding:7px 14px;cursor:pointer;min-width:84px}
.opts button:hover:not(:disabled){border-color:var(--blue)}.opts button.good{background:#d8f0e4;border-color:var(--g)}.opts button.bad{background:#f9d9d6;border-color:var(--r)}
.fb{margin:8px 0 0;font-size:.93rem}.fb.good{color:var(--g)}.fb.bad{color:var(--r)}
.gapsel{font:inherit;font-weight:700;border:2px solid var(--ac);border-radius:8px;padding:2px 4px;background:#fffbe0;max-width:100%}
.gapsel.good{border-color:var(--g);background:#d8f0e4}.gapsel.bad{border-color:var(--r);background:#f9d9d6}
.txt{background:#fffef9;border:1px solid var(--line);border-radius:10px;padding:14px 16px;line-height:2.1;font-size:1.04rem;white-space:pre-line}
.box{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}.box span{background:#f0ece0;border:1px solid var(--line);border-radius:8px;padding:3px 10px;font-weight:700}
.bt{font:inherit;font-weight:800;background:var(--ac);border:0;border-radius:10px;padding:8px 18px;cursor:pointer;margin:10px 8px 0 0}.bt.sec{background:#f0ece0;border:1px solid var(--line)}
.res{margin-top:10px}.res li{margin:.2em 0}.res .good{color:var(--g)}.res .bad{color:var(--r)}
.mix{background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px}.prog{height:8px;background:#eee;border-radius:9px;overflow:hidden;margin:8px 0}.prog i{display:block;height:100%;background:var(--g);width:0}
ul.tr{padding-left:1.2em}ul.tr li{margin:.3em 0}
@media print{.bar{display:none}}
'''

JS = r'''
var DATA=%s;
var KEY='sb_scores_v1';
function sv(){try{return JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){return {}}}
function wr(o){try{localStorage.setItem(KEY,JSON.stringify(o))}catch(e){}}
function el(t,c,h){var x=document.createElement(t);if(c)x.className=c;if(h!=null)x.innerHTML=h;return x}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}
function showScore(id){var s=sv()[id],b=document.querySelector('[data-sc="'+id+'"]');if(!b)return;
 if(!s){b.textContent='not tried';b.className='sc';return}
 b.textContent='best '+s+'/6';b.className='sc '+(s>=5?'ok':'mid')}
function question(q,onDone){var d=el('div','q');d.appendChild(el('p','s',esc(q[0]).replace('___','<b>______</b>')));
 var o=el('div','opts');var fb=el('p','fb');var done=false;
 q[1].forEach(function(t,i){var b=el('button','',esc(t));b.type='button';b.onclick=function(){if(done)return;done=true;
  var ok=i===q[2];b.classList.add(ok?'good':'bad');
  if(!ok){o.children[q[2]].classList.add('good')}
  Array.prototype.forEach.call(o.children,function(x){x.disabled=true});
  fb.className='fb '+(ok?'good':'bad');fb.innerHTML=(ok?'Richtig. ':'Falsch. ')+'<span class="en">'+esc(q[3])+'</span>';
  if(onDone)onDone(ok)};o.appendChild(b)});
 d.appendChild(o);d.appendChild(fb);return d}
document.querySelectorAll('.qz').forEach(function(box){var id=box.getAttribute('data-t');
 var T=DATA.topics.filter(function(x){return x.id===id})[0];var n=0,score=0;var sc=el('p','fb');
 T.qs.forEach(function(q){box.appendChild(question(q,function(ok){n++;if(ok)score++;
  if(n===T.qs.length){var s=sv();if(!s[id]||score>s[id])s[id]=score;wr(s);showScore(id);
   sc.className='fb '+(score>=5?'good':'bad');sc.innerHTML='<b>Score: '+score+'/'+n+'.</b> '+(score>=5?'Good. Come back in a few days to check.':'Read the rules again and reload the page to try again.');}}))});
 box.appendChild(sc);showScore(id)});
/* mix trainer */
var all=[];DATA.topics.forEach(function(t){t.qs.forEach(function(q){all.push(q)})});
function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var x=a[i];a[i]=a[j];a[j]=x}return a}
var mixBox=document.getElementById('mixbox');
function startMix(){var qs=shuffle(all).slice(0,15),i=0,score=0;mixBox.innerHTML='';
 var pr=el('div','prog','<i></i>');var host=el('div');mixBox.appendChild(pr);mixBox.appendChild(host);
 function next(){pr.firstChild.style.width=(i/qs.length*100)+'%%';host.innerHTML='';
  if(i>=qs.length){var r=el('div','res','<h3>Result: '+score+' / '+qs.length+'</h3><p>'+(score>=13?'Very good.':score>=10?'Good. Repeat the topics you missed.':'Go back to the topic cards and read the rules, then try again.')+'</p>');
   var b=el('button','bt','New round');b.onclick=startMix;r.appendChild(b);host.appendChild(r);return}
  host.appendChild(el('p','mut','Question '+(i+1)+' / '+qs.length));
  var d=question(qs[i],function(ok){if(ok)score++;var b=el('button','bt','Next');b.onclick=function(){i++;next()};d.appendChild(b)});host.appendChild(d)}
 next()}
document.getElementById('mixgo').onclick=startMix;
/* Teil 1 */
function fillText(t,fn){return esc(t).replace(/\{(\d+)\}/g,function(m,n){return fn(+n)})}
DATA.t1.forEach(function(S,si){var host=document.getElementById('t1-'+si);
 var txt=el('div','txt');txt.innerHTML=fillText(S.text,function(n){var g=S.gaps[n-1];
  var h='<select class="gapsel" data-n="'+n+'"><option value="">'+n+'</option>';g[0].forEach(function(o,i){h+='<option value="'+i+'">'+'abc'[i]+') '+esc(o)+'</option>'});return h+'</select>'});
 host.appendChild(txt);var res=el('div','res');var b=el('button','bt','Check');var c=el('button','bt sec','Reset');
 b.onclick=function(){var ok=0,li='';S.gaps.forEach(function(g,k){var s=txt.querySelector('[data-n="'+(k+1)+'"]');var v=s.value;
   s.className='gapsel '+(v!==''&&+v===g[1]?'good':'bad');if(v!==''&&+v===g[1])ok++;
   li+='<li class="'+(v!==''&&+v===g[1]?'good':'bad')+'"><b>'+(k+1)+'.</b> '+esc(g[0][g[1]])+' <span class="en">– '+esc(g[2])+'</span></li>'});
  res.innerHTML='<h3>'+ok+' / 10 (= '+(ok*1.5)+' of 15 points)</h3><ol>'+li+'</ol>'};
 c.onclick=function(){txt.querySelectorAll('select').forEach(function(s){s.value='';s.className='gapsel'});res.innerHTML=''};
 host.appendChild(b);host.appendChild(c);host.appendChild(res)});
/* Teil 2 */
DATA.t2.forEach(function(S,si){var host=document.getElementById('t2-'+si);
 var bx=el('div','box');S.box.forEach(function(w,i){bx.appendChild(el('span','',esc(w)))});host.appendChild(bx);
 var txt=el('div','txt');txt.innerHTML=fillText(S.text,function(n){var h='<select class="gapsel" data-n="'+n+'"><option value="">'+n+'</option>';
  S.box.forEach(function(w){h+='<option value="'+esc(w)+'">'+esc(w)+'</option>'});return h+'</select>'});
 host.appendChild(txt);var res=el('div','res');var b=el('button','bt','Check');var c=el('button','bt sec','Reset');
 b.onclick=function(){var ok=0,li='';S.ans.forEach(function(a,k){var s=txt.querySelector('[data-n="'+(k+1)+'"]');var g=s.value===a;
   s.className='gapsel '+(g?'good':'bad');if(g)ok++;
   li+='<li class="'+(g?'good':'bad')+'"><b>'+(k+1)+'.</b> '+esc(a)+' <span class="en">– '+esc(S.why[k])+'</span></li>'});
  res.innerHTML='<h3>'+ok+' / 10 (= '+(ok*1.5)+' of 15 points)</h3><ol>'+li+'</ol>'};
 c.onclick=function(){txt.querySelectorAll('select').forEach(function(s){s.value='';s.className='gapsel'});res.innerHTML=''};
 host.appendChild(b);host.appendChild(c);host.appendChild(res)});
/* english toggle */
var en=document.getElementById('en');en.onclick=function(){document.body.classList.toggle('noen');en.textContent='Englisch: '+(document.body.classList.contains('noen')?'aus':'an')};
var op=document.getElementById('op');op.onclick=function(){var d=document.querySelectorAll('details.tp'),o=!d[0].open;d.forEach(function(x){x.open=o});op.textContent=o?'Alle schließen':'Alle öffnen'};
if(location.hash){var t=document.querySelector(location.hash);if(t&&t.tagName==='DETAILS')t.open=true}
'''

PAGE = '''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sprachbausteine · telc B1</title><link rel="icon" type="image/png" href="../icon-192.png"><style>%(css)s</style></head><body>
<header><div class="wrap"><a href="../index.html">← Startseite</a><h1>Sprachbausteine</h1><p class="sub">telc B1 · Grammatik verstehen, mit Fragen trainieren, besser sprechen und schreiben</p></div></header>
<div class="bar"><div class="wrap"><a href="#pruefung">Prüfung</a><a href="#methode">Methode</a><a href="#grammatik">Grammatik</a><a href="#mix">Mix-Training</a><a href="#teil1">Teil 1</a><a href="#teil2">Teil 2</a><a href="#fallen">Fallen</a><span class="sp"></span><button id="en" type="button">Englisch: an</button><button id="op" type="button">Alle öffnen</button></div></div>
<main>
<section id="pruefung"><h2>Die Prüfung <small>What the exam asks</small></h2><div class="grid">%(ex)s</div>
<p class="tip en"><b>Why this matters:</b> Sprachbausteine are 30 of 225 written points. The same 20 topics also decide whether your speaking and writing sound correct. Understand the rule, do the six questions, and use the form in your next Schreiben text.</p></section>
<section id="methode"><h2>Methode <small>6 steps for every gap</small></h2><div class="card"><ol>%(meth)s</ol></div></section>
<section id="grammatik"><h2>Grammatik verstehen und trainieren <small>20 topics · rules · examples · 6 questions each</small></h2>
<p class="en">Open a topic. Read the rules (2 minutes), look at the examples, then answer the six questions. Your best score is saved on this device. Aim for 5 of 6 on every topic.</p>%(top)s</section>
<section id="mix"><h2>Mix-Training <small>15 random questions from all topics</small></h2><div class="mix" id="mixbox"><p class="en">Mixed questions are closer to the exam: you do not know the topic in advance.</p></div><button class="bt" id="mixgo" type="button">Start a round</button></section>
<section id="teil1"><h2>Teil 1 Übung <small>an e-mail · 10 gaps · a / b / c</small></h2><p class="en">Choose one option for each gap, then press Check. Each correct answer is 1.5 points.</p>
<h3>Set A · to a friend (du)</h3><div id="t1-0"></div><h3 style="margin-top:22px">Set B · to a school (Sie)</h3><div id="t1-1"></div></section>
<section id="teil2"><h2>Teil 2 Übung <small>a text · 10 gaps · box with 15 words</small></h2><p class="en">Each word is used only once and five words stay unused. Fill the sure gaps first.</p>
<h3>Set A · about a sports club</h3><div id="t2-0"></div><h3 style="margin-top:22px">Set B · to a travel agency</h3><div id="t2-1"></div><h3 style="margin-top:22px">Set C · advice for a colleague who moves (du) <small>collocations and linking words</small></h3><div id="t2-2"></div><h3 style="margin-top:22px">Set D · complaint about a language course (Sie)</h3><div id="t2-3"></div><h3 style="margin-top:22px">Set E · answer to a birthday invitation (du)</h3><div id="t2-4"></div></section>
<section id="fallen"><h2>Die typischen Fallen <small>The traps</small></h2><div class="grid"><div class="card"><h3>Teil 1</h3><ul class="tr">%(tr1)s</ul></div><div class="card"><h3>Teil 2</h3><ul class="tr">%(tr2)s</ul></div></div>
<p class="tip en"><b>For speaking and writing:</b> pick two topics a week (for example connectors and Perfekt). In every Schreiben text, tick them: is the verb at the end after weil? Is the Partizip II at the end? A rule you use is a rule you keep.</p></section>
</main><script>%(js)s</script></body></html>'''

out = PAGE % dict(css=CSS, ex=EX, meth=METH, top=TOP, tr1=TR1, tr2=TR2, js=JS % json.dumps(DATA, ensure_ascii=False))
os.makedirs(os.path.join(ROOT, 'Sprachbausteine'), exist_ok=True)
open(os.path.join(ROOT, 'Sprachbausteine', 'index.html'), 'w', encoding='utf8').write(out)
print('built', len(out), 'bytes')
