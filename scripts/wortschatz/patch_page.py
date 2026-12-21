#!/usr/bin/env python3
"""Step 4: patch docs/Wortschatz/index.html once (marker /*ws2*/): colours for adjectives/adverbs, section filter (Schreiben/Hören/Lesen/Sprechen), section chips on each card."""
import os, sys
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'Wortschatz', 'index.html')
s = open(P, encoding='utf-8').read()
if '/*ws2*/' in s: print('already patched'); sys.exit(0)
def rep(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:70])
    s = s.replace(a, b)
CSS = ('/*ws2*/:root{--adj:#1fa971;--adv:#8b5cf6}.w.adj{--c:var(--adj)}.w.adv{--c:var(--adv)}.i-adj{background:#1fa971;color:#fff}.i-adv{background:#8b5cf6;color:#fff}'
       '.pill i.sc{min-width:22px;text-align:center;color:#fff}.sc-S{background:#0f766e}.sc-H{background:#b45309}.sc-L{background:#4338ca}.sc-P{background:#be185d}'
       '#sf{padding-top:6px}.scm{font:700 .7rem var(--sans);border-radius:7px;padding:3px 8px;color:#fff}')
rep('.w:hover{border-color:#3b4f8f}\n</style>', '.w:hover{border-color:#3b4f8f}\n' + CSS + '\n</style>')
rep('<div class="pills" id="af"></div>', '<div class="pills" id="af"></div><div class="pills" id="sf"></div>')
rep('LV={0:"Tagesplan",1:"A1",2:"A2",3:"B1",4:"B1+"}', 'LV={0:"Tagesplan",1:"A1",2:"A2",3:"B1",4:"B1+",5:"Prüfungstexte"}')
rep('<option value="0">nur Tagesplan</option></select>', '<option value="0">nur Tagesplan</option><option value="5">nur Prüfungstexte</option></select>')
rep('<option value="3">in beiden</option></select>', '<option value="3">in beiden</option><option value="4">Prüfungstexte (neu)</option></select>')
rep("const kind=r=>r[0]||(r[4]==='v'?'v':'no');", "const kind=r=>r[0]||({v:'v',adj:'adj',adv:'adv'}[r[4]]||'no');")
rep('const C={der:0,die:0,das:0,v:0,no:0}', 'const C={der:0,die:0,das:0,v:0,adj:0,adv:0,no:0}')
rep("['v','Verben','i-v'],['no','Sonstige','i-no']]", "['v','Verben','i-v'],['adj','Adjektive','i-adj'],['adv','Adverbien','i-adv'],['no','Sonstige','i-no']]")
rep("${p[1]==='Sonstige'?'·':p[1]==='Verben'?'V':p[1]}", "${({Sonstige:'·',Verben:'V',Adjektive:'Adj',Adverbien:'Adv'})[p[1]]||p[1]}")
SUB_OLD = "$('#sub').textContent=V.length+' Wörter aus Wortwunder und deinem Tagesplan, mit Artikel, Plural, Englisch und Beispiel.';"
SUB_NEW = ("let sf=null;const SN={S:'Schreiben',H:'Hören',L:'Lesen',P:'Sprechen'},SC={S:0,H:0,L:0,P:0};let NSEC=0;V.forEach(r=>{const t=r[12]||'';if(t)NSEC++;for(const c of t)SC[c]++});\n"
           "$('#sf').innerHTML=''+Object.keys(SN).map(c=>`<button class=\"pill\" data-s=\"${c}\" title=\"${SC[c]} Wörter aus ${SN[c]}\" aria-pressed=\"false\"><i class=\"sc sc-${c}\">${c}</i>${SN[c]}</button>`).join('');\n"
           "$('#sub').textContent=V.length+' Wörter mit Artikel, Plural, Englisch und Beispiel. '+NSEC+' davon kommen in Schreiben, Hören, Lesen oder Sprechen vor.';")
rep(SUB_OLD, SUB_NEW)
rep("if(af&&kind(r)!==af)continue;", "if(af&&kind(r)!==af)continue;if(sf&&(r[12]||'').indexOf(sf)<0)continue;")
rep("const chip=a?`<span class=\"chip i-${a}\">${a}</span>`:(r[4]==='v'?`<span class=\"chip i-v\">Verb</span>`:`<span class=\"chip i-no\">${TY[r[4]]||''}</span>`);",
    "const chip=a?`<span class=\"chip i-${a}\">${a}</span>`:`<span class=\"chip i-${kind(r)}\">${TY[r[4]]||''}</span>`;")
rep("if(r[9]&1)m.push('Wortwunder');", "if(r[9]&1)m.push('Wortwunder');(r[12]||'').split('').forEach(c=>m.push('<b class=\"scm sc-'+c+'\">'+SN[c]+'</b>'));")
rep("x.startsWith('<a')?`<span>${x}</span>`:`<span>${esc(x)}</span>`", "x.startsWith('<b')?x:x.startsWith('<a')?`<span>${x}</span>`:`<span>${esc(x)}</span>`")
rep("$('#ft').onclick=", "document.querySelectorAll('#sf .pill').forEach(b=>b.onclick=()=>{const on=b.getAttribute('aria-pressed')==='true';document.querySelectorAll('#sf .pill').forEach(x=>x.setAttribute('aria-pressed','false'));sf=on?null:b.dataset.s;if(!on)b.setAttribute('aria-pressed','true');filt()});\n$('#ft').onclick=")
open(P, 'w', encoding='utf-8').write(s)
print('patched')
