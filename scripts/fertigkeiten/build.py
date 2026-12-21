# -*- coding: utf-8 -*-
import os, html
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs')
e = html.escape

CSS = '''
:root{--bg:#f4f1ea;--ink:#14262b;--mut:#5b6b70;--card:#fff;--ac:#ffd400;--blue:#1d4f7a;--g:#0b6b4a;--r:#a3281f;--line:#dcd6c6}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Segoe UI",system-ui,sans-serif}
header{background:var(--ink);color:#fff;padding:18px 16px 14px}.wrap{max-width:900px;margin:0 auto}
header a{color:#ffd400;text-decoration:none;font-weight:700}h1{margin:.3em 0 .1em;font-size:1.7rem}.sub{margin:0;color:#c9d6d9;font-size:.95rem}
.bar{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line);padding:8px 12px}.bar .wrap{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.bar a,.bar button{font:700 .85rem inherit;font-family:inherit;color:var(--ink);text-decoration:none;background:#f0ece0;border:1px solid var(--line);border-radius:99px;padding:5px 11px;cursor:pointer}
.bar a:hover,.bar button:hover{background:var(--ac)}.bar .sp{flex:1}
main{max-width:900px;margin:0 auto;padding:6px 14px 90px}section{margin-top:30px;scroll-margin-top:56px}h2{font-size:1.4rem;margin:0 0 10px;border-bottom:3px solid var(--ac);padding-bottom:4px}
h2 small,h3 small{font-weight:600;color:var(--mut);font-size:.8rem;margin-left:6px}h3{margin:16px 0 6px;font-size:1.05rem}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:10px}.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px}.card h3{margin-top:0}
table{border-collapse:collapse;width:100%;font-size:.93rem;background:#fff;border:1px solid var(--line);border-radius:10px;overflow:hidden}th{background:#f0ece0;text-align:left;padding:6px 8px}td{padding:6px 8px;border-top:1px solid #eee;vertical-align:top}.tw{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:8px 0}.tw table{min-width:560px}
.en{color:var(--g);font-size:.92rem}body.noen .en{display:none}
.tip{background:#fff7cc;border-left:4px solid var(--ac);padding:6px 10px;border-radius:6px;font-size:.93rem;margin:.6em 0 0}
.trap{background:#fdeceb;border-left:4px solid var(--r);padding:6px 10px;border-radius:6px;font-size:.93rem;margin:.6em 0 0}
ol,ul{margin:.3em 0;padding-left:1.25em}li{margin:.25em 0}
.go{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0 0}.go a{background:var(--ink);color:#fff;text-decoration:none;font-weight:700;border-radius:10px;padding:8px 14px}.go a:hover{background:var(--blue)}
.go a.alt{background:#f0ece0;color:var(--ink);border:1px solid var(--line)}
@media print{.bar{display:none}}
'''

def tbl(head, rows):
    return '<div class="tw"><table><tr>%s</tr>%s</table></div>' % (''.join('<th>%s</th>' % e(h) for h in head),
        ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r) for r in rows))
def li(items): return '<ul>%s</ul>' % ''.join('<li>%s</li>' % i for i in items)
def ol(items): return '<ol>%s</ol>' % ''.join('<li>%s</li>' % i for i in items)
def go(links): return '<div class="go">%s</div>' % ''.join('<a%s href="../%s">%s</a>' % (' class="alt"' if alt else '', h, e(t)) for t, h, alt in links)

OVER = tbl(['Part', 'Points', 'Time', 'What you do'], [
    ['<b>Lesen</b>', '75 (3 × 25)', 'about 90 min together with Sprachbausteine', 'Teil 1 headings to texts · Teil 2 article with a/b/c · Teil 3 situations to ads'],
    ['<b>Sprachbausteine</b>', '30 (2 × 15)', 'in the same 90 min', 'Teil 1 grammar a/b/c · Teil 2 word box'],
    ['<b>Hören</b>', '75 (3 × 25)', 'about 30 min', 'Teil 1 five short texts on one topic, right/wrong, heard ONCE · Teil 2 an interview or conversation, 10 statements, heard TWICE · Teil 3 five short announcements, heard TWICE'],
    ['<b>Schreiben</b>', '45', '30 min', 'One e-mail or letter with 4 content points'],
    ['<b>Sprechen</b>', '75 (15 + 30 + 30)', 'about 15 min in a pair, after 20 min preparation', 'Teil 1 introduce yourself (about 3 min) · Teil 2 report an opinion text and discuss (about 6 min) · Teil 3 plan something together (about 6 min). 20 minutes of preparation before'],
])

HOEREN = tbl(['Teil', 'Texts', 'How often', 'Points'], [
    ['<b>1</b>', 'Five short texts on <b>one</b> topic. Each is announced (Nummer 41, 42 …). Statement right or wrong.', '<b>Once only</b>', '5 each'],
    ['<b>2</b>', 'One interview or conversation (about 5 minutes). Ten statements, right or wrong, in the order of the text.', '<b>Twice</b> (the second time follows after a short pause)', '2.5 each'],
    ['<b>3</b>', 'Five short announcements on different topics (radio, phone, public announcements). A line tells you the type, for example advertisement on the radio.', '<b>Twice</b>', '5 each'],
]) + '<p class="en"><b>Check the numbers in your telc book:</b> they are taken from the book analysis in your project. Each Teil has a short pause before the text to read the statements and a pause after it to answer.</p>' + ol([
    '<b>Before the audio:</b> read every statement and underline who, what, when, where and numbers. You must know what to listen for. Use the pause fully.',
    '<b>Teil 1 is heard only once.</b> Mark right or wrong while you listen. Do not stay with one lost sentence: the next text starts at once.',
    '<b>Teil 2 is heard twice.</b> On the first listening mark the sure answers. On the second listening check the open ones and the ones you were unsure of. The statements follow the order of the interview.',
    '<b>Teil 3 is heard twice.</b> The context line (for example a radio advertisement) tells you what kind of information comes: prices, times, conditions. Listen for the number or the condition that the statement is about.',
    '<b>Listen for the changed word.</b> The audio rarely repeats the statement words. It says gratis where the statement says kostenlos.',
    '<b>Never leave a gap.</b> There are no minus points. If in doubt, guess after the second listening.',
])
HOEREN_TRAPS = li([
    '<b>Small words flip the meaning:</b> nicht, kein, nur, erst, ab, unter / über, ohne / mit, alle / jeder, selten / immer.',
    '<b>The speaker corrects himself:</b> the first time or number is often replaced by the final one (Eigentlich um acht, nein, um halb neun).',
    '<b>Numbers and times:</b> 15 and 50, halb acht (7:30) and acht, dreißig and dreizehn. Write numbers down at once.',
    '<b>Same word, wrong detail:</b> a word from the question is heard, but about a different person or day.',
    '<b>Trying to understand everything:</b> you need only who, what, and what has to be done.',
])
SYN = tbl(['In the audio', 'In the question (same meaning)'], [
    ['gratis · umsonst', 'kostenlos'], ['startet · fängt an', 'beginnt'], ['gleich · jetzt', 'sofort'],
    ['Rabatt · Preisnachlass', 'Ermäßigung'], ['erreichen · sich melden', 'anrufen'], ['sinkt', 'fällt'],
    ['aufhören · enden', 'zu Ende sein'], ['mieten', 'leihen (for a time)'], ['Termin', 'Verabredung'], ['abholen', 'mitnehmen (someone)'],
])
LESEN = '''
<h3>Teil 1 · headings and short texts <small>Globalverstehen · 5 texts, 10 headings a–j</small></h3>
''' + ol([
    'Read the five short texts first (one sentence of the main idea each). Do not read the headings yet.',
    'Now read the ten headings. Five do not fit any text: distractors.',
    'Match the obvious pairs, cross out the used headings and go back to the hard ones.',
    'The heading is the general idea, not a detail. A heading that repeats a detail word in the text is often the trap.']) + '''
<h3>Teil 2 · the article <small>Detailverstehen · 5 questions, a/b/c</small></h3>
''' + ol([
    'Read the title and subtitle, then skim the article once.',
    'Read all five questions before the options. They do not always follow the order of the text.',
    'Find the place in the text. Compare a, b and c with <i>that</i> passage, not with your memory.',
    'The correct answer says the same thing in <b>other words</b>. An option that repeats the text word for word is often wrong.',
    'Check who, what, when, how many. Never leave an answer empty.']) + '''
<h3>Teil 3 · situations and ads <small>Selektives Verstehen · 10 situations, ads a–l, or x</small></h3>
''' + ol([
    'Underline keywords in each situation: the action, the details and the target group. Count the conditions (one or two).',
    'Read each ad completely. The decisive detail is often in the last line.',
    'Match the obvious pairs first. Each ad is used only once.',
    'If nothing fits all conditions, choose x. Do not force an answer.'])
LESEN_TRAPS = li([
    '<b>Same topic, opposite meaning</b> (an ad that sells when the person wants to buy).',
    '<b>Different function:</b> a course and a service on the same subject.',
    '<b>Wrong audience</b> (for children, for companies).',
    '<b>Partial match:</b> only one of two conditions is met.',
    '<b>Absolute words</b> in an option: only, always, all, nobody. Does the text really say that?',
    '<b>Reversed meaning</b> with nicht, kein, wenig, nie. Past and present mixed up. Numbers swapped (age and years).',
    '<b>Sounds logical but is not in the text.</b> Only the text counts.',
])
SCHREIBEN = ol([
    '<b>Minute 0 to 5:</b> read the task and the four content points. Underline them. Decide du or Sie from the task.',
    '<b>Minute 5 to 25:</b> write: place and date, subject (e-mail), salutation, a short opening, the four points in order, a closing sentence, greeting, name.',
    '<b>Minute 25 to 30:</b> check: comma after the salutation, verb at the end after weil / dass / wenn, nouns with capital letters, du and Sie not mixed, all four points answered.',
    'Use at least three different connectors (weil, deshalb, außerdem, falls, obwohl) and ask at least one question.',
    'Write 80 to 100 words in correct, simple sentences. One mistake in a long sentence costs more than a short correct sentence.',
])
SCHREIBEN_TRAPS = li([
    'A content point forgotten or answered with only one word.',
    'Wrong register at the start or end (Liebe … and then Ihnen).',
    'Greeting does not match: Liebe Grüße to a boss, Mit freundlichen Grüßen to a friend.',
    'Very long sentences with verb mistakes. Keep them short.',
    'No closing sentence (a wish or a question).',
])
SB = ol([
    '<b>Teil 1</b> (a/b/c): read the whole e-mail first, then decide gap by gap. Look at the words before and after the gap: case, verb position, register.',
    '<b>Teil 2</b> (box): decide the word type first (connector, preposition, pronoun, verb). Fill the sure gaps first. Each word is used only once and five are not used.',
    'About 15 minutes for both parts together is enough. Do not stay long on one gap.',
    'Train the 20 topics on the Sprachbausteine page. That grammar is also what makes your speaking and writing correct.',
])
SB_TRAPS = li([
    'The word fits the meaning but not the word order (denn / weil, deshalb / weil).',
    'Wrong case: der / den / dem. Wrong du / Sie form.',
    'Fixed verb + preposition: warten <b>auf</b>, sich interessieren <b>für</b>.',
    'Konjunktiv II (würde, hätte, wäre) and wurde are mixed up.',
    'Small words (schon, noch, erst, nur) all fit grammatically: the meaning decides.',
])
SPRECHEN = '''
<h3>Preparation <small>20 minutes before the exam</small></h3>''' + li([
    'You prepare with your partner in the room before you go to the examiners. Use the time to read the cards and make short notes, not full sentences.']) + '''
<h3>Teil 1 · kennenlernen <small>15 points · about 3 minutes</small></h3>''' + ol([
    'The topics are always the same: name, where you are from, where you live, family, where you learned German, work or study, languages. Prepare each as two or three short sentences.',
    'Then ask your partner a question and react to the answer (Ach so, wirklich?).']) + '''
<h3>Teil 2 · an opinion text <small>30 points · about 6 minutes</small></h3>''' + ol([
    'Each of you reads a different text with the opinion of a named person. Report it: <i>In meinem Text geht es um … [Name] sagt, dass …</i>',
    'Then react to your partner\'s text, give your own opinion with a reason (weil, denn) and an example from your life. Ask your partner: <i>Und du? Was meinst du dazu?</i>']) + '''
<h3>Teil 3 · plan together <small>30 points · about 6 minutes</small></h3>''' + ol([
    'A situation with about three bullet points. Cover every point: suggest, react, decide, agree who does what.',
    'Use: Wie wäre es, wenn …? · Ich schlage vor, dass … · Gute Idee! · Das finde ich nicht so gut, weil … · Einverstanden.',
    'Let your partner speak. Ask: Was meinst du? Both of you must talk about equally long.'])
SPRECHEN_TRAPS = li([
    'Speaking in long memorised blocks. Short, clear sentences are better.',
    'Silence: say <i>Moment, ich überlege kurz</i> and carry on. Mistakes are normal; stopping is worse.',
    'Not reacting to the partner. Teil 3 is a conversation, not two talks.',
    'Mixing du and Sie with the examiner and partner. Use Sie with the examiner and du with the partner unless told otherwise.',
])

def block(id_, de, en, pts, content, traps, links, extra=''):
    return ('<section id="%s"><h2>%s <small>%s</small></h2><p class="en"><b>%s</b></p>%s%s'
            '<div class="trap"><b>Typical traps</b>%s</div>%s%s</section>' % (id_, e(de), e(en), pts, content, '', traps, extra, go(links)))

SECS = (
    block('hoeren', 'Hören', 'Listening', '75 points · about 30 minutes · three parts, all right/wrong', HOEREN, HOEREN_TRAPS,
          [('Modelltests (Hören)', 'Modelltests/index.html', False), ('Wortschatz', 'Wortschatz/index.html', True)],
          '<h3>Words that change in the audio</h3>' + SYN +
          '<p class="tip en"><b>Daily practice (10 min):</b> listen to one German announcement or news item. After it, write down who, what and one number. Do this every day and the exam recordings will feel normal.</p>') +
    block('lesen', 'Lesen', 'Reading', '75 points · about 90 minutes together with Sprachbausteine · three parts', LESEN, LESEN_TRAPS,
          [('Modelltests (Lesen)', 'Modelltests/index.html', False), ('Wortschatz', 'Wortschatz/index.html', True), ('Geschichten', 'Geschichten/index.html', True)],
          '<p class="tip en"><b>Time plan:</b> Teil 1 about 15 minutes, Teil 2 about 20, Teil 3 about 15. If a text blocks you, mark it and move on.</p>') +
    block('schreiben', 'Schreiben', 'Writing', '45 points · 30 minutes · one e-mail with 4 content points', SCHREIBEN, SCHREIBEN_TRAPS,
          [('Schreiben-Vorlagen', 'Schreiben/index.html', False), ('Themen Sie ↔ du', 'Schreiben/index.html#themen', True), ('Hinweise und Checkliste', 'Schreiben/index.html#hinweise', True), ('telc-Aufgaben', 'Schreiben/index.html#telc', True)]) +
    block('sprachbausteine', 'Sprachbausteine', 'Grammar and vocabulary in context', '30 points · 2 parts of 10 gaps · about 15 minutes', SB, SB_TRAPS,
          [('Zur Sprachbausteine-Seite', 'Sprachbausteine/index.html', False), ('Teil 1 Übung', 'Sprachbausteine/index.html#teil1', True), ('Teil 2 Übung', 'Sprachbausteine/index.html#teil2', True), ('Merk-Muster', 'Merken/index.html', True)]) +
    block('sprechen', 'Sprechen', 'Speaking', '75 points · about 15 minutes · with a partner', SPRECHEN, SPRECHEN_TRAPS,
          [('Sprechen: Vorlagen', 'Sprechen/index.html#vorlagen', False), ('Sprechen: alle Themen', 'Sprechen/index.html#themen', False), ('telc-Teil', 'Sprechen/index.html#telc', True), ('Zusatzlektionen', 'Lektionen/index.html', True)],
          '<p class="tip en"><b>Practice:</b> record yourself for one minute on a topic each day. Listen once, correct two mistakes, and say it again.</p>')
)

PAGE = '''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Fertigkeiten · telc B1</title><link rel="icon" type="image/png" href="../icon-192.png"><style>%s</style></head><body>
<header><div class="wrap"><a href="../index.html">← Startseite</a><h1>Fertigkeiten</h1><p class="sub">telc B1 · Hören, Lesen, Schreiben, Sprachbausteine, Sprechen: Aufbau, Strategie, Fallen</p></div></header>
<div class="bar"><div class="wrap"><a href="#ueberblick">Überblick</a><a href="#hoeren">Hören</a><a href="#lesen">Lesen</a><a href="#schreiben">Schreiben</a><a href="#sprachbausteine">Sprachbausteine</a><a href="#sprechen">Sprechen</a><span class="sp"></span><button id="en" type="button">Englisch: an</button></div></div>
<main>
<section id="ueberblick"><h2>Überblick <small>The exam on one page</small></h2>%s
<p class="en">300 points in total: written 225, oral 75. To pass you need 135 written points and 45 oral points (60 %% in each). The strategies below are short on purpose: read one section, then do a Modelltest part for it.</p>
<p class="tip en"><b>Every part has the same three habits:</b> read the question before the text or audio, find the changed word (synonyms), and never leave a gap empty. There is no penalty for a wrong answer.</p></section>
%s
</main><script>var en=document.getElementById('en');en.onclick=function(){document.body.classList.toggle('noen');en.textContent='Englisch: '+(document.body.classList.contains('noen')?'aus':'an')};</script></body></html>'''
out = PAGE % (CSS, OVER, SECS)
os.makedirs(os.path.join(ROOT, 'Fertigkeiten'), exist_ok=True)
open(os.path.join(ROOT, 'Fertigkeiten', 'index.html'), 'w', encoding='utf8').write(out)
print('built', len(out))
