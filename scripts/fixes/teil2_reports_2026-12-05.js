// Replaces the quoted reports ("Manoj berichtet" / "Anna berichtet") by B1 paraphrases in own words.
// Usage: node scripts/fixes/teil2_reports_2026-12-05.js   (idempotent: always writes the same rows)
const fs = require('fs');
const path = require('path');
const F = path.join(__dirname, '..', '..', 'docs', 'Geschichten', 'stories.js');
const S = new Function(fs.readFileSync(F, 'utf8') + ';return S')();
const R = require('./teil2_flow_reports.js');
const autoAnnotate = require('../expand/auto_rules.js');
const strip = t => String(t).replace(/\[\[([^\]]*?)::[^\]]*?\]\]/g, '$1').replace(/\{([^}|]*)\|[^}]*\}/g, '$1').replace(/==/g, '');
function tooltips(t, w) {
  const keys = new Set(Object.keys(w || {}));
  return t.replace(/(\[\[[^\]]*\]\])|([A-Za-zÄÖÜäöüß]{3,})/g, (m, note, word, off) => {
    if (note) return note;
    if (/(Herrn?|Frau) $/.test(t.slice(0, off).slice(-6))) return word;
    return keys.has(word.toLowerCase()) ? '{' + word + '|' + word.toLowerCase() + '}' : word;
  });
}
let n = 0;
for (const s of S) {
  const rep = R[s.id]; if (!rep) throw new Error(s.id + ': no report');
  [['Text 1', 'Manoj berichtet', rep[0]], ['Text 2', 'Anna berichtet', rep[1]]].forEach(([tl, bl, [de, en]]) => {
    const t = s.s.find(r => r[2] === tl), k = s.s.findIndex(r => r[2] === bl || (bl === 'Anna berichtet' && r[2] === 'Peter berichtet'));
    if (!t || k < 0) throw new Error(s.id + ': flow rows missing');
    const nm = (strip(t[0]).match(/– ([^,]+),/) || [])[1].split(' ').pop();   // surname or first name
    if (!de.includes(nm)) throw new Error(s.id + ': name ' + nm + ' not in report');
    const row = [tooltips(de, s.w), en, s.s[k][2]];
    autoAnnotate([row], 2);
    s.s[k] = row; n++;
  });
}
fs.writeFileSync(F, 'const S=' + JSON.stringify(S) + ';');
console.log('reports written:', n);
