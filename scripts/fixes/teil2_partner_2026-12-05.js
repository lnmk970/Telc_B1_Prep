// 1) Moves the Sprechen Teil 2 section to the top of every story (the story page starts with the exam answer).
// 2) Alternates the second candidate: odd stories Anna, even stories Peter (Manoj is always candidate A).
// Usage: node scripts/fixes/teil2_partner_2026-12-05.js   (idempotent)
const fs = require('fs');
const path = require('path');
const F = path.join(__dirname, '..', '..', 'docs', 'Geschichten', 'stories.js');
const S = new Function(fs.readFileSync(F, 'utf8') + ';return S')();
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
// German: Partnerin -> Partner (order matters)
const DE = [[/(Meinung|Text) Ihrer Partnerin/g, '$1 Ihres Partners'], [/Ihrer Partnerin/g, 'Ihrem Partner'], [/Ihre Partnerin hat/g, 'Ihr Partner hat'],
  [/Ihre Partnerin/g, 'Ihren Partner'], [/die Partnerin/g, 'den Partner'], [/ihre Antwort/g, 'seine Antwort'], [/Als Studentin/g, 'Als Student']];
const EN = [[/\bher\b/g, 'his'], [/\bshe\b/g, 'he']];
let moved = 0, peter = 0;
for (const s of S) {
  const n = +s.id.slice(1);
  let h = s.s.findIndex(r => r[2] === '§' && /Sprechen Teil 2/.test(r[0]));
  if (h < 0) throw new Error(s.id + ': no Teil 2');
  let e = h + 1; while (e < s.s.length && s.s[e][2] !== '§') e++;
  if (h > 0) { const sec = s.s.splice(h, e - h); s.s.unshift(...sec); moved++; h = 0; e = sec.length; }
  if (n % 2 === 0 && s.s.slice(h, e).some(r => /\bAnna\b/.test(r[0] + r[1]))) {
    for (let k = h; k < e; k++) {
      const r = s.s[k];
      const hasFem = /Partnerin|ihre Antwort|Als Studentin/.test(strip(r[0]));
      if (hasFem) { let t = strip(r[0]); DE.forEach(([a, b]) => { t = t.replace(a, b); }); r[0] = tooltips(t, s.w); let en = r[1]; EN.forEach(([a, b]) => { en = en.replace(a, b); }); r[1] = en; autoAnnotate([r], 2); }
      r[0] = r[0].replace(/\bAnna\b/g, 'Peter'); r[1] = r[1].replace(/\bAnna\b/g, 'Peter'); r[2] = r[2].replace(/^Anna /, 'Peter ');
      if (hasFem && /Partner/.test(r[0]) && /Aufgabe/.test(r[2])) { /* wording check below */ }
    }
    peter++;
  }
}
fs.writeFileSync(F, 'const S=' + JSON.stringify(S) + ';');
console.log({ moved, peter });
