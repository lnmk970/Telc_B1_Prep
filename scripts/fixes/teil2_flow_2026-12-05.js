// Restructures "Sprechen Teil 2" in all 78 stories to the real telc partner flow:
//   examiner prompt -> Manoj reports Text 1 (+ topic and experience) -> examiner prompt -> Anna reports Text 2 (+ own experience)
//   -> examiner prompt -> joint discussion (opinion, dialogue, conclusion) -> tips (how it works / how not to).
// Usage: node scripts/fixes/teil2_flow_2026-12-05.js   (idempotent: stories that already have a "Manoj berichtet" row are skipped)
const fs = require('fs');
const path = require('path');
const F = path.join(__dirname, '..', '..', 'docs', 'Geschichten', 'stories.js');
const S = new Function(fs.readFileSync(F, 'utf8') + ';return S')();
const ANNA = require('./teil2_flow_content.js');
const autoAnnotate = require('../expand/auto_rules.js');
const strip = t => String(t).replace(/\[\[([^\]]*?)::[^\]]*?\]\]/g, '$1').replace(/\{([^}|]*)\|[^}]*\}/g, '$1').replace(/==/g, '');

function tooltips(t, w) {
  const keys = new Set(Object.keys(w || {}));
  return t.replace(/(\[\[[^\]]*\]\])|([A-Za-zÄÖÜäöüß]{3,})/g, (m, note, word, off) => {
    if (note) return note;
    if (/(Herrn?|Frau) $/.test(t.slice(0, off).slice(-6))) return word;
    const k = word.toLowerCase();
    return keys.has(k) ? '{' + word + '|' + k + '}' : word;
  });
}

const THANKS_DE = /\s*Vielen Dank für Ihre Aufmerksamkeit[^.!?]*[.!?](\s*Haben Sie Fragen\?)?/;
const THANKS_EN = /\s*Thank you for your attention[^.!?]*[.!?](\s*Do you have (any )?questions\?)?/i;

const EX = (de, en) => [de, en, 'Prüfer'];
const stats = { done: 0, skipped: 0, thanks: 0 };

for (const s of S) {
  if (s.s.some(r => r[2] === 'Manoj berichtet')) { stats.skipped++; continue; }
  const a = s.s.findIndex(r => r[2] !== '§' && /^(\{Text\|text\}|Text) A/.test(strip(r[0])) && /^Text A/.test(strip(r[0])));
  if (a < 0) throw new Error(s.id + ': no Text A row');
  let h = a; while (h >= 0 && s.s[h][2] !== '§') h--;
  if (h < 0) throw new Error(s.id + ': no header above Text A');
  let e = h + 1; while (e < s.s.length && s.s[e][2] !== '§') e++;
  const sec = s.s.slice(h + 1, e);
  const rowA = sec.find(r => /^Text A/.test(strip(r[0])));
  const rowB = sec.find(r => /^Text B/.test(strip(r[0])));
  const rowAuf = sec.find(r => r[2] === 'Aufgabe');
  const rowSum = sec.find(r => r[2] === 'Zusammenfassung');
  const topic = (strip(rowAuf[0]).match(/Thema „([^“]+)“/) || [])[1];
  if (!rowA || !rowB || !rowAuf || !rowSum || !topic) throw new Error(s.id + ': incomplete section');
  if (!ANNA[s.id]) throw new Error(s.id + ': no content for Anna');

  // group the remaining rows by label (rows without label continue the previous group)
  const groups = [];
  sec.forEach(r => {
    if (r === rowA || r === rowB || r === rowAuf || r === rowSum) return;
    if (r[2]) {
      const last = groups[groups.length - 1];
      if (last && last.l === r[2] && r[2] === 'Dialog') last.rows.push(r); else groups.push({ l: r[2], rows: [r] });
    } else groups[groups.length - 1].rows.push(r);
  });
  const take = l => { const k = groups.findIndex(g => g.l === l); return k < 0 ? [] : groups.splice(k, 1)[0].rows; };
  const thema = take('Thema'), andere = take('Andere Seite'), meinung = take('Meinung'), dialog = take('Dialog'), fazit = take('Fazit'), tipp = take('Tipp');
  // old presentation-style tips -> partner-flow tips
  const TIPS = [
    [/^Eine gute Präsentation hat sechs Schritte/, 'Teil 2 hat eine feste Reihenfolge: zuerst kurz über Ihren Text berichten, dann Ihre Erfahrung und Meinung sagen, am Ende Ihre Partnerin fragen und auf ihre Antwort reagieren.', 'Part 2 has a fixed order: first report briefly on your text, then give your experience and opinion, and finally ask your partner and react to her answer.'],
    [/^Beginnen Sie Ihre Präsentation mit dem Thema/, 'Beginnen Sie mit dem Thema und mit einem kurzen Bericht über Ihren Text. So zeigen Sie, dass Sie die Aufgabe verstanden haben.', 'Begin with the topic and a short report on your text. That shows you have understood the task.'],
    [/^Für Teil 2 hilft eine feste Reihenfolge/, 'Für Teil 2 hilft eine feste Reihenfolge: Text berichten, Erfahrung, Vorteile und Nachteile, Meinung, Partnerin fragen. Üben Sie diese Reihenfolge mit jedem neuen Thema.', 'A fixed order helps in Part 2: report on the text, experience, advantages and disadvantages, opinion, ask your partner. Practise this order with every new topic.']
  ];
  tipp.forEach((r, i) => { const t = TIPS.find(x => x[0].test(strip(r[0]))); if (t) tipp[i] = [tooltips(t[1], s.w), t[2], r[2]]; });
  const manoj = [].concat(...groups.map(g => g.rows));   // Situation, Erfahrung, Vorteil, Nachteil, Beispiel, Detail ...

  // trailing presentation sentence ("Vielen Dank für Ihre Aufmerksamkeit ...")
  fazit.forEach(r => {
    const i = r[0].search(/\{?Vielen\b/);
    if (i >= 0 && /^Vielen Dank für Ihre Aufmerksamkeit/.test(strip(r[0].slice(i)))) { r[0] = r[0].slice(0, i).trimEnd(); stats.thanks++; }
    r[1] = r[1].replace(THANKS_EN, '');
  });

  // reports built from the annotated opinion texts
  const report = (row, lead) => {
    const body = row[0].replace(/^.*? – /, '');
    const cut = body.indexOf(': „');
    const who = body.slice(0, cut), rest = body.slice(cut + 3);
    const name = who.split(',')[0], info = who.slice(name.length + 2);
    const enBody = row[1].replace(/^.*? – /, '');
    const ec = enBody.indexOf(': “');
    const ewho = enBody.slice(0, ec), erest = enBody.slice(ec + 3);
    const ename = ewho.split(',')[0], einfo = ewho.slice(ename.length + 2);
    return [tooltips(lead[0] + 'Ich habe einen Text von ' + name.replace(/^Herr /, 'Herrn ') + ' gelesen (', s.w) + info + tooltips('). ' + name + ' sagt: „', s.w) + rest,
      lead[1] + 'I read a text by ' + ename + ' (' + einfo + '). ' + ename + ' says: “' + erest];
  };
  const [mDe, mEn] = report(rowA, ['', '']);
  const [aDe, aEn] = report(rowB, ['Danke, Manoj. ', 'Thank you, Manoj. ']);

  const EXAM = /(Ich finde|Meiner Meinung nach|Ein Vorteil ist|Ein Nachteil ist|Zum Beispiel)/g;
  const plain = (de, en, l) => [tooltips(de.replace(EXAM, '==$1=='), s.w), en, l];
  const fresh = [
    plain('Prüfer: Manoj, möchten Sie anfangen? Worum geht es auf dem Blatt, das Sie bekommen haben?', 'Examiner: Manoj, would you like to start? What is the sheet you received about?', 'Prüfer'),
    plain('Prüfer: Und worum geht es auf dem Blatt, das Sie bekommen haben, Anna?', 'Examiner: And what is the sheet you received about, Anna?', 'Prüfer'),
    plain('Prüfer: Wie sehen Sie beide das? Wie ist Ihre Meinung dazu?', 'Examiner: How do you both see it? What is your opinion?', 'Prüfer'),
    plain(ANNA[s.id][0], ANNA[s.id][1], 'Anna erzählt'),
    plain('So läuft es in der Prüfung: Zuerst berichtet jeder über seinen Text, Manoj über Text 1 und Anna über Text 2. Danach sprechen beide zusammen über das Thema: Meinung, Erfahrung, Beispiele.', 'This is how the exam goes: first each partner reports on their own text, Manoj on Text 1 and Anna on Text 2. After that both talk together about the topic: opinion, experience, examples.', 'So geht es'),
    plain('Nicht so: Den Text Wort für Wort vorlesen und dann still sein. Besser so: kurz mit eigenen Worten berichten, die eigene Erfahrung sagen, die Partnerin etwas fragen und auf ihre Antwort reagieren.', 'Not like this: reading the text out word for word and then falling silent. Better like this: report briefly in your own words, give your own experience, ask your partner something and react to her answer.', 'So nicht')
  ];
  fresh.forEach(r => { r[0] = r[0]; });
  autoAnnotate([fresh[3], fresh[4], fresh[5]], 2);

  const retag = (r, l) => (r[2] = l, r);
  const rowText1 = [rowA[0].replace(/^(\{Text\|text\}|Text) A – /, '{Text|text} 1 (Manoj) – '), rowA[1].replace(/^Text A – /, 'Text 1 (Manoj) – '), 'Text 1'];
  const rowText2 = [rowB[0].replace(/^(\{Text\|text\}|Text) B – /, '{Text|text} 2 (Anna) – '), rowB[1].replace(/^Text B – /, 'Text 2 (Anna) – '), 'Text 2'];

  const head = ['Sprechen Teil 2 · Über ein Thema sprechen: ' + topic, 'Part 2 (telc): each partner reports on a different opinion text, then you discuss the topic together.', '§'];
  const out = [head, fresh[4], rowText1, rowText2, rowAuf, rowSum,
    fresh[0], ...thema, [mDe, mEn, 'Manoj berichtet'], ...manoj,
    fresh[1], [aDe, aEn, 'Anna berichtet'], fresh[3], ...andere,
    fresh[2], ...meinung, ...dialog, ...fazit, ...tipp, fresh[5]];
  s.s.splice(h, e - h, ...out);
  stats.done++;
}
fs.writeFileSync(F, 'const S=' + JSON.stringify(S) + ';');
console.log(stats);
