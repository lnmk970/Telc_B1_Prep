#!/usr/bin/env python3
"""Builds docs/Merken/index.html: memory patterns for B1 grammar + vocabulary, with flip cards."""
import os,html,json
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','docs')
e=html.escape
def art(s):  # colour articles
    import re
    return re.sub(r'\b(der|die|das)\b',lambda m:'<b class="%s">%s</b>'%({'der':'m','die':'f','das':'n'}[m.group(1)],m.group(1)),s)
# Each topic: id, title, pattern (list of (rule EN, example DE)), memory trick, link
TOP=[
('satz','1 · Word order: where does the verb go?',
 [('Main clause: the verb is always in position 2.','Ich lerne heute Deutsch. · Heute lerne ich Deutsch.'),
  ('Yes/no question: verb in position 1.','Lernst du Deutsch?'),
  ('W-question: question word first, verb second.','Warum lernst du Deutsch?'),
  ('Subordinate clause (weil, dass, wenn, obwohl, als, ob, damit, bevor, nachdem, während): verb goes to the END.','Ich lerne, weil ich Deutsch brauche.'),
  ('Subordinate clause first: then verb–comma–verb.','Wenn ich Zeit habe, gehe ich spazieren.'),
  ('aber, und, oder, denn, sondern do not change the order (position 0).','Ich bin müde, aber ich lerne weiter.'),
  ('deshalb, trotzdem, darum take position 1, so the verb stays in position 2.','Ich bin müde, deshalb gehe ich ins Bett.'),
  ('Modal or Perfekt: the second verb goes to the end (Satzklammer).','Ich habe gestern Deutsch gelernt. · Ich muss heute lernen.'),
  ('Order of the middle: Time, Reason, Manner, Place (TeKaMoLo).','Ich fahre morgen wegen der Arbeit mit dem Bus nach Köln.')],
 'Verb = position 2 (like the 2nd chair). After weil, dass, wenn the verb "runs to the end". ADUSO words (aber, denn, und, sondern, oder) are outside the sentence.','../Lektionen/N10.html'),
('artikel','2 · Articles and cases: the one table to memorize',
 [('Only the masculine changes in the Akkusativ: der → den, ein → einen.','Ich sehe den Mann. · Ich habe einen Bruder.'),
  ('Dativ: dem / der / dem / den (+n in plural). Nouns in the plural add -n.','Ich helfe dem Mann, der Frau, dem Kind, den Kindern.'),
  ('Genitiv: des (+s) / der / des (+s) / der.','das Auto des Mannes · die Tasche der Frau'),
  ('Questions for the cases: Wer/Was? Wen/Was? Wem? Wessen?','Wem gehört das Buch? Dem Lehrer.'),
  ('kein, mein, dein, sein, ihr, unser, euer follow the same endings as ein.','Ich habe keinen Hund. · Mit meinem Bruder.')],
 'Table: Nominativ der die das die · Akkusativ den die das die · Dativ dem der dem den · Genitiv des der des der. Everything except "der→den" in the Akkusativ stays the same.','../Lektionen/N11.html'),
('praep','3 · Prepositions: three lists, learn them as songs',
 [('ALWAYS Akkusativ: durch, für, gegen, ohne, um.','Das Geschenk ist für dich. · Ohne meinen Bruder.'),
  ('ALWAYS Dativ: aus, außer, bei, mit, nach, seit, von, zu (also gegenüber).','Ich fahre mit dem Bus zur Arbeit. · Seit einem Jahr.'),
  ('Two-way (an, auf, hinter, in, neben, über, unter, vor, zwischen): movement = WOHIN? Akkusativ; place = WO? Dativ.','Ich gehe in die Küche. · Ich bin in der Küche.'),
  ('Genitiv: wegen, trotz, während, statt.','Wegen des Regens bleibe ich zu Hause.'),
  ('Short forms: im, am, zum, zur, beim, vom, ins, ans.','Ich gehe zum Arzt. · Wir sind im Büro.'),
  ('Wohin? stellen, legen, setzen, hängen + Akkusativ. Wo? stehen, liegen, sitzen, hängen + Dativ.','Ich stelle die Flasche auf den Tisch. · Die Flasche steht auf dem Tisch.')],
 'Chant: "durch, für, gegen, ohne, um" (Akk). "aus, bei, mit, nach, seit, von, zu" (Dat). Wechsel: ask Wohin? → Akk, Wo? → Dat.','../Lektionen/N11.html'),
('verb','4 · Verb forms: present tense and the three important irregulars',
 [('Endings: ich -e, du -st, er/sie/es -t, wir -en, ihr -t, sie/Sie -en.','ich lerne, du lernst, er lernt'),
  ('sein: bin, bist, ist, sind, seid, sind.','Ich bin Ingenieur.'),
  ('haben: habe, hast, hat, haben, habt, haben.','Er hat einen Hund.'),
  ('werden: werde, wirst, wird, werden, werdet, werden.','Es wird kalt.'),
  ('Stem change in du/er: e→i (essen: isst), e→ie (sehen: sieht), a→ä (fahren: fährt).','Er isst. · Sie fährt.'),
  ('Imperative: du Komm! · ihr Kommt! · Sie Kommen Sie!','Mach das Fenster zu!'),
  ('Separable verbs: the prefix goes to the end.','Ich stehe um sieben Uhr auf.')],
 'The "ich" and "er" forms of modals are equal: ich kann, er kann. Separable prefix = the verb throws its prefix to the end of the sentence.','../D05_2026-11-16_Mon_W1-Praesens/day.html'),
('modal','5 · Modal verbs: meaning in one line each',
 [('können (kann): can / be able to.','Ich kann schwimmen.'),
  ('müssen (muss): must. "nicht müssen" = need not.','Ich muss arbeiten. · Du musst nicht kommen.'),
  ('dürfen (darf): may. "nicht dürfen" = forbidden.','Hier darf man nicht rauchen.'),
  ('wollen (will): want to. möchten: would like (polite).','Ich möchte einen Kaffee.'),
  ('sollen (soll): should (someone told me).','Ich soll zum Arzt gehen.'),
  ('Position: modal 2, infinitive at the end.','Ich muss heute Deutsch lernen.'),
  ('Past (Präteritum): konnte, musste, wollte, sollte, durfte (ich and er are equal, no umlaut).','Ich musste gestern arbeiten.')],
 'müssen nicht ≠ dürfen nicht. "Nicht müssen" = not necessary; "nicht dürfen" = not allowed.','../D14_2026-11-25_Wed_W2-Modalverben-Einladung/day.html'),
('perfekt','6 · Perfekt: haben or sein, plus Partizip II',
 [('Most verbs use haben: ich habe gemacht.','Ich habe Deutsch gelernt.'),
  ('Use sein with movement or change of state: gehen, fahren, kommen, fliegen, bleiben, sein, werden, aufstehen, einschlafen.','Ich bin nach Köln gefahren. · Er ist geblieben.'),
  ('Regular: ge-…-t (gemacht). Strong: ge-…-en (gegangen, gesehen).','gespielt · gegangen'),
  ('Separable: prefix + ge: aufgestanden, eingekauft.','Ich bin um sieben aufgestanden.'),
  ('No ge- with be-, ge-, er-, ver-, zer-, ent- and -ieren.','besucht, verstanden, studiert'),
  ('Präteritum is mainly used for sein, haben, werden and modals (war, hatte, wurde, konnte, musste…).','Ich war gestern krank.')],
 'Movement or change = sein ("I went, I stayed, I woke up"). Everything else = haben. Prefix be/ver/ent/er/ge = no ge-.','../D22_2026-12-03_Thu_W3-Perfekt/day.html'),
('konj','7 · Politeness, wishes and advice: Konjunktiv II',
 [('Polite wishes: ich möchte, ich hätte gern, ich würde gern.','Ich hätte gern einen Tee.'),
  ('Polite questions: Könnten Sie…? Würden Sie…?','Könnten Sie mir helfen?'),
  ('Advice: Du solltest… · An deiner Stelle würde ich…','Du solltest mehr schlafen.'),
  ('Unreal "if": wenn + Konjunktiv II, würde + Infinitiv.','Wenn ich Zeit hätte, würde ich reisen.'),
  ('Past: hätte/wäre + Partizip II.','Ich hätte kommen sollen.')],
 'For the exam: learn könnten, würden, hätte, wäre, möchte as five fixed polite words. They fix 80 percent of formal emails.','../D54_2027-01-04_Mon_W8-Konjunktiv-II-Dienstleistungen/day.html'),
('passiv','8 · Passive: werden + Partizip II',
 [('Present: Das Auto wird repariert.','The car is being repaired.'),
  ('Past (Präteritum): Das Auto wurde repariert.','The car was repaired.'),
  ('Perfekt: Das Auto ist repariert worden.','The car has been repaired.'),
  ('With a modal: Das Auto muss repariert werden.','The car must be repaired.'),
  ('Agent with von (Dativ): …von dem Mechaniker.','Das Auto wird von dem Mechaniker repariert.')],
 'Passive = "werden at position 2, Partizip II at the end". The doer is not important (or comes with von).','../Lektionen/N8.html'),
('adj','9 · Adjective endings in two rules',
 [('After der/die/das: -e in Nominativ (all singular) and in Akkusativ f/n; -en everywhere else.','der große Mann · den großen Mann · mit dem großen Mann'),
  ('After ein/kein/mein: masculine Nom -er, neuter Nom/Akk -es; otherwise the same as above.','ein großer Mann · ein großes Kind · eine große Frau'),
  ('Plural: -en after der-words (die großen Leute), without article -e (große Leute).','Ich habe neue Schuhe.'),
  ('Dativ: always -en.','mit einer kleinen Katze'),
  ('When there is no article, the adjective takes the missing article ending.','kalter Kaffee, frisches Brot')],
 'Default is -en. Only the Nominativ (and Akkusativ f/n) gets -e/-er/-es/-e. "The article\'s missing ending moves to the adjective."','../D40_2026-12-21_Mon_W6-Adjektivendungen-Umwelt/day.html'),
('rel','10 · Relative clauses: who/which',
 [('The pronoun looks like the article: der, die, das, die. Exceptions: Dativ plural denen; Genitiv dessen/deren.','Der Mann, der dort wohnt, ist nett.'),
  ('Gender and number come from the noun before; the case comes from the role inside the relative clause.','Der Mann, den ich kenne… (kennen + Akk)'),
  ('The verb is at the end and the clause is separated by commas.','Das ist das Buch, das ich gelesen habe.'),
  ('With a preposition, the preposition goes first.','Die Frau, mit der ich arbeite…')],
 'Two questions: 1) What gender is the noun? (gives der/die/das). 2) What is its job in the new clause? (gives the case).','../D43_2026-12-24_Thu_W6-Relativsaetze-I-Sprechen/day.html'),
('konn','11 · Connectors: which group changes the word order?',
 [('Position 0 (no change): und, aber, oder, denn, sondern.','Ich bleibe, denn ich bin müde.'),
  ('Position 1, verb second: deshalb, deswegen, darum, trotzdem, dann, danach, außerdem.','Es regnet, trotzdem gehe ich.'),
  ('Verb at the END: weil, dass, wenn, obwohl, als, ob, damit, bevor, nachdem, während, falls.','Ich gehe, obwohl es regnet.'),
  ('als = once in the past; wenn = repeated or present/future.','Als ich klein war… · Wenn ich Zeit habe…'),
  ('obwohl = although (contrast, verb at the end).','Ich gehe, obwohl es regnet.'),
  ('um … zu + infinitive (purpose, same subject); damit (different subjects).','Ich lerne, um zu arbeiten.')],
 'Three boxes: [0: und aber oder denn sondern] [1: deshalb trotzdem außerdem] [END: weil dass wenn obwohl als ob damit].','../Schreiben/index.html#konnektoren'),
('praepv','12 · Verbs with prepositions: learn as pairs',
 [('warten auf + Akk · sich freuen auf (future) / über (now) + Akk · sich interessieren für + Akk · denken an + Akk','Ich warte auf den Bus.'),
  ('teilnehmen an + Dat · träumen von + Dat · Angst haben vor + Dat · sprechen mit + Dat','Ich nehme an dem Kurs teil.'),
  ('Question: Worauf? Wofür? Woran? · Answer: darauf, dafür, daran.','Worauf wartest du? Auf den Bus. → Ich warte darauf.')],
 'Learn the verb together with its preposition and a person-object sentence, never alone.','../Lektionen/N13.html'),
('plusq','13 · Past before past: Plusquamperfekt, nachdem, bevor, während',
 [('Plusquamperfekt = hatte/war + Partizip II (the earlier action).','Ich hatte gegessen. · Er war schon gegangen.'),
  ('nachdem + Plusquamperfekt in the subordinate clause; the main clause is Präteritum or Perfekt.','Nachdem ich gegessen hatte, bin ich gegangen.'),
  ('bevor = before, während = while. Both send the verb to the end.','Bevor ich gehe, rufe ich an. · Während ich koche, höre ich Musik.'),
  ('Do not mix up: nachdem = after (earlier action in Plusquamperfekt); seitdem = since then.','Seitdem ich hier wohne, lerne ich Deutsch.')],
 'The earlier action gets the earlier tense: first = hatte/war + Partizip II, then = Präteritum/Perfekt.','../D63_2027-01-13_Wed_W9-Nachdem-Reisebericht-Schreiben/day.html'),
('komp','14 · Comparing: Komparativ and Superlativ',
 [('Komparativ = adjective + -er, then als.','Berlin ist größer als Bonn.'),
  ('Superlativ = am + adjective + -sten.','Das ist am schönsten.'),
  ('Many one-syllable adjectives take an umlaut: alt, älter, am ältesten · groß, größer, am größten.','Mein Bruder ist älter als ich.'),
  ('Irregular: gut, besser, am besten · viel, mehr, am meisten · gern, lieber, am liebsten · hoch, höher, am höchsten.','Ich trinke lieber Tee als Kaffee.'),
  ('Equal: so … wie / genauso … wie.','Er ist so groß wie ich.'),
  ('Before a noun the adjective takes the normal ending.','das größere Zimmer · der schönste Tag')],
 'Just add -er and am -sten; remember the 4 irregular ones (besser, mehr, lieber, höher).','../D37_2026-12-18_Fri_W5-Komparativ-Sprachbausteine/day.html'),
('neg','15 · Negation: nicht, kein and friends',
 [('kein replaces ein or no article: negates a noun.','Ich habe kein Auto. · Ich trinke keinen Kaffee.'),
  ('nicht negates verbs, adjectives, adverbs and definite nouns. It usually goes to the end, or before the word it negates.','Ich komme nicht. · Das ist nicht gut. · Ich mag den Film nicht.'),
  ('Useful pairs: noch nicht, nicht mehr, kein … mehr, nie, niemand, nichts.','Ich habe noch keinen Termin. · Er arbeitet nicht mehr hier.'),
  ('Answer a negative question with "Doch!" if you mean yes.','Kommst du nicht mit? – Doch!')],
 'ein-word → kein; everything else → nicht. Ask: is there an ein-word or no article before the noun?','../D13_2026-11-24_Tue_W2-kein-Einkaufen/day.html'),
('indir','16 · Indirect questions',
 [('W-question inside a sentence: the question word stays, the verb goes to the end.','Ich weiß nicht, wo er wohnt.'),
  ('Yes/no question: use ob; verb at the end.','Können Sie mir sagen, ob der Zug pünktlich ist?'),
  ('The first part of the sentence has normal word order; the comma separates.','Ich möchte wissen, wann der Kurs beginnt.'),
  ('Polite starters: Wissen Sie, … / Können Sie mir sagen, … / Ich möchte wissen, …','Wissen Sie, wie spät es ist?')],
 'Embedded question = subordinate clause: question word (or ob) first, verb last.','../D55_2027-01-05_Tue_W8-Indirekte-Fragen-Hoeren-Teil-2/day.html'),
('zahl','17 · Numbers, dates, clock time, plural',
 [('Formal time: 14.30 = vierzehn Uhr dreißig. Everyday: halb drei (2:30), Viertel nach/vor drei, zehn vor drei.','Der Zug fährt um halb drei.'),
  ('Dates: am + ordinal in -ten; 1st = ersten, 3rd = dritten, 7th = siebten; from 20th -sten.','Am dritten Mai · Am zwanzigsten Juni'),
  ('Years: 2027 = zweitausendsiebenundzwanzig. Months: im Januar. Days: am Montag.','Im Januar · Am Freitag'),
  ('Plural patterns: -e, -er (+ umlaut), -(e)n, -s, no change; most feminine nouns take -(e)n.','der Tag, die Tage · das Kind, die Kinder · die Frau, die Frauen'),
  ('Phone numbers and prices are read in pairs or digits: 5,50 € = fünf Euro fünfzig.','Das kostet fünf Euro fünfzig.')],
 'Say numbers aloud every day (price, date, time of your next appointment).','../Lektionen/N18.html'),
]
GEN=[('die','-ung, -heit, -keit, -schaft, -ion, -tät, -ur, -ik, -ie, and most nouns ending in -e','die Zeitung, die Freiheit, die Möglichkeit, die Station, die Universität, die Kultur, die Lampe'),
('der','-er (people and tools), -ling, -ismus, days, months, seasons, most weather','der Lehrer, der Frühling, der Montag, der Regen'),
('das','-chen, -lein, -um, -ment, -nis (often), verbs used as nouns, colours as nouns','das Mädchen, das Zentrum, das Dokument, das Essen')]
VOC=[('Learn the noun with its article and plural in colour','der red · die pink · das white. Write "der Tisch, -e". Do not learn "Tisch" alone.'),
('Learn in chunks, not single words','"einen Termin vereinbaren", "Rücksprache halten", "in der Nähe von". Chunks give you the case and the preposition for free.'),
('Word families','arbeiten → die Arbeit → der Arbeiter → die Arbeitszeit → arbeitslos. One root, five words.'),
('Review schedule (spaced)','Day 1, Day 2, Day 4, Day 8, Day 15. Cover the German, say it aloud, then check. Wrong ones go back one step.'),
('Make one sentence for every new word','A sentence about your own life ("Ich arbeite bei Cerence in Aachen.") sticks 3 times better than a translation.'),
('Learn by exam topic','Arbeit, Wohnen, Gesundheit, Verkehr, Einkaufen, Bildung, Reisen, Freizeit. Use the Wortschatz page and Geschichten for the same words in context.'),
('Prefix tricks','ver- (change/wrong), be- (make transitive), ent- (away), er- (result), zu- (closed), auf- (open/up), ab- (off). aufmachen / zumachen, einsteigen / aussteigen.')]
# flip cards (Q, A)
CARDS=[
('Where is the verb in a main clause?','Position 2.'),('Where is the verb in a clause with weil?','At the end.'),
('Word order after "deshalb"?','Verb right after deshalb (position 2): Ich bin müde, deshalb gehe ich ins Bett.'),
('Which connectors do not change the word order?','und, aber, oder, denn, sondern.'),
('Order of the middle field?','TeKaMoLo: Time, Reason (Kausal), Manner (Modal), Place (Lokal).'),
('Which article changes in the Akkusativ?','Only masculine: der → den, ein → einen.'),
('Dativ articles?','dem / der / dem / den (+n on plural nouns).'),
('Genitiv articles?','des (+s) / der / des (+s) / der.'),
('Prepositions with Akkusativ?','durch, für, gegen, ohne, um.'),
('Prepositions with Dativ?','aus, bei, mit, nach, seit, von, zu.'),
('Two-way prepositions?','an, auf, hinter, in, neben, über, unter, vor, zwischen: Wohin? Akk · Wo? Dat.'),
('Prepositions with Genitiv?','wegen, trotz, während, statt.'),
('Conjugate sein.','bin, bist, ist, sind, seid, sind.'),('Conjugate haben.','habe, hast, hat, haben, habt, haben.'),
('Conjugate werden.','werde, wirst, wird, werden, werdet, werden.'),
('Where do modal verb and infinitive go?','Modal at position 2, infinitive at the end.'),
('"Du musst nicht" vs "Du darfst nicht"?','You do not have to vs you are not allowed to.'),
('When do you use sein in the Perfekt?','Movement or change of state (gehen, fahren, kommen, bleiben, sein, werden, aufstehen).'),
('Partizip II of a regular verb?','ge- + stem + -t: gemacht. Strong verbs ge-…-en: gegangen.'),
('Which verbs have no ge- in Partizip II?','Verbs starting with be-, ge-, er-, ver-, zer-, ent- and verbs ending in -ieren.'),
('Politeness in an email: three Konjunktiv II forms?','Könnten Sie…? Ich hätte gern… Ich würde gern…'),
('How do you form the passive?','werden + Partizip II (Das Auto wird repariert).'),
('Rule for adjective endings after der/die/das?','-e in Nominativ and Akkusativ f/n, otherwise -en.'),
('How do you choose the relative pronoun?','Gender and number from the noun before it; case from its job in the relative clause.'),
('als or wenn?','als = single event in the past; wenn = repeated, present or future.'),
('um … zu or damit?','um … zu = same subject; damit = different subjects.'),
('Gender: -ung, -heit, -keit, -schaft, -ion?','Always die.'),('Gender: -chen, -lein, -um, -ment?','Always das (Dokument, Zentrum).'),
('Gender: -er for people (Lehrer)?','der.'),
('Imperative of "kommen" for du / ihr / Sie?','Komm! / Kommt! / Kommen Sie!'),
('Perfekt of "aufstehen"?','Ich bin aufgestanden.'),
('Present-tense endings?','-e, -st, -t, -en, -t, -en.'),
('Stem changes in du/er?','e→i (isst), e→ie (sieht), a→ä (fährt).'),
('Which question word asks for a person in the Akkusativ?','Wen? (Wen siehst du?)'),
('Pronominaladverb: "Ich warte auf den Bus." → ?','Ich warte darauf. Question: Worauf wartest du?'),
('Plusquamperfekt formula?','hatte/war + Partizip II (Nachdem ich gegessen hatte, …).'),
('Komparativ of gut, viel, gern, hoch?','besser, mehr, lieber, höher (am besten, am meisten, am liebsten, am höchsten).'),
('kein or nicht?','kein replaces ein/no article before a noun; nicht for everything else.'),
('Word order in an indirect question?','Question word (or ob) first, verb at the end: Ich weiß nicht, wo er wohnt.'),
('How do you say 14:30 in the afternoon?','vierzehn Uhr dreißig (formal) or halb drei (everyday).'),
('Date: 3 May?','am dritten Mai (ordinal -ten up to 19, -sten from 20).'),
('stellen/legen or stehen/liegen?','stellen/legen = Wohin? Akkusativ; stehen/liegen = Wo? Dativ.'),
('Präteritum of müssen and können?','ich musste, ich konnte (er = ich form).'),
('Why is Teil 1 easy?','The seven points are always the same: Name, Herkunft, Wohnort, Sprachen, Beruf, Hobbys, Familie.'),
('Order of the 4 telc Leitpunkte in an email?','Answer them in the same order, one short paragraph each, with greeting and closing.'),
]
def card(t):
    i,ti,rules,trick,lk=t
    r=''.join('<li><span class="rl">%s</span><span class="ex">%s</span></li>'%(e(a),art(e(b))) for a,b in rules)
    return '<section class="top" id="%s"><h2>%s</h2><ul class="rules">%s</ul><p class="trick"><b>Memory trick:</b> %s</p><p class="lk"><a href="%s">Open the full lesson</a></p></section>'%(i,e(ti),r,e(trick),e(lk))
gen='<section class="top" id="gen"><h2>18 · Noun gender and plurals</h2><ul class="rules">'+''.join('<li><span class="rl"><b class="%s">%s</b>: %s</span><span class="ex">%s</span></li>'%({'die':'f','der':'m','das':'n'}[a],a,e(b),art(e(c))) for a,b,c in GEN)+'<li><span class="rl">Plural patterns: -e, -er (with umlaut), -(e)n (most feminine nouns), -s (foreign words), no change (-er, -el nouns).</span><span class="ex">'+art("die Tage, die Kinder, die Frauen, die Autos, die Lehrer")+'</span></li></ul><p class="trick"><b>Memory trick:</b> Do not learn gender rules by heart alone. Colour every new noun (der red, die pink, das white) and the colour memory does the rest.</p></section>'
voc='<section class="top" id="voc"><h2>19 · Vocabulary: how to remember</h2><ul class="rules">'+''.join('<li><span class="rl"><b>%s</b></span><span class="ex">%s</span></li>'%(e(a),art(e(b))) for a,b in VOC)+'</ul><p class="lk"><a href="../Wortschatz/index.html">Open the Wortschatz page</a> · <a href="../Geschichten/index.html">Open the Geschichten</a></p></section>'
loop='''<section class="top" id="loop"><h2>The daily 15-minute loop</h2><ol class="rules loop"><li><span class="rl"><b>3 min · Cards.</b> Do 10 flip cards below. Wrong ones come back.</span></li><li><span class="rl"><b>4 min · Vocabulary.</b> 10 new words in sentences, 10 old words cover-and-say.</span></li><li><span class="rl"><b>4 min · One pattern aloud.</b> Take one box above, say its sentences aloud, then make 2 new sentences about your life.</span></li><li><span class="rl"><b>4 min · One writing line.</b> Write 3 sentences using today's pattern. Next day, correct them with the rule.</span></li></ol></section>'''
PAGE='''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Merk-Muster · telc B1</title><link rel="icon" type="image/png" href="../icon-192.png"><style>
:root{--bg:#f4f1ea;--ink:#14262b;--mut:#5b6b70;--ac:#ffd400;--g:#0b6b4a;--line:#dcd6c6}*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 "Segoe UI",system-ui,sans-serif}
header.t{background:var(--ink);color:#fff;padding:16px}.w{max-width:820px;margin:0 auto}header.t a{color:var(--ac);font-weight:700;text-decoration:none}
h1{margin:.3em 0 .1em;font-size:1.6rem}.sub{margin:0;color:#c9d6d9;font-size:.92rem}
nav.ix{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--line);padding:6px 10px;overflow-x:auto;white-space:nowrap}
nav.ix a{display:inline-block;margin:2px 3px;padding:4px 10px;border:1px solid var(--line);border-radius:99px;background:#f0ece0;color:var(--ink);text-decoration:none;font-weight:700;font-size:.82rem}
main{max-width:820px;margin:0 auto;padding:4px 14px 100px}.top{background:#fff;border:1px solid var(--line);border-radius:12px;margin:16px 0;padding:12px 14px}
h2{margin:0 0 8px;font-size:1.15rem;border-bottom:3px solid var(--ac);padding-bottom:3px}
ul.rules{list-style:none;margin:0;padding:0}ul.rules li,ol.rules li{padding:6px 0;border-top:1px dashed var(--line)}ul.rules li:first-child{border-top:0}
ol.rules{margin:0;padding-left:20px}.rl{display:block}.ex{display:block;margin-top:2px;color:#1d4f7a;font-weight:600;overflow-wrap:anywhere}
.trick{background:#fff8d6;border-left:5px solid var(--ac);padding:8px 10px;margin:10px 0 4px;border-radius:6px}.lk{margin:6px 0 0;font-size:.9rem}.lk a{color:#1d4f7a;font-weight:700}
b.m,b.f,b.n{border-radius:999px;padding:1px 9px;font-weight:800}b.m{background:#ff5a1f;color:#fff}b.f{background:#ffc4dd;color:#6b1040}b.n{background:#fff;color:#16203a;box-shadow:inset 0 0 0 1.5px #aab2c6}.ex b.m,.ex b.f,.ex b.n{font-size:.82em;padding:0 7px;margin-right:1px}
.fc{background:#fff;border:1px solid var(--line);border-radius:12px;padding:14px;margin:16px 0}.fcc{min-height:130px;border:2px solid var(--ink);border-radius:14px;padding:18px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:1.15rem;cursor:pointer;background:#fffdf4}
.fcc.a{background:#e8f5ee;border-color:var(--g)}.fb{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}.fb button{font:700 .95rem inherit;font-family:inherit;border:1px solid var(--line);background:#f0ece0;border-radius:99px;padding:8px 14px;cursor:pointer}
.fb button.ok{background:#d6f0e0}.fb button.no{background:#fbe0dc}#fst{color:var(--mut);font-size:.9rem;margin:8px 0 0}
</style></head><body><header class="t"><div class="w"><a href="../index.html">← Übersicht</a><h1>Merk-Muster</h1><p class="sub">Every grammar topic as a short pattern with a memory trick · plus flip cards and a vocabulary method</p></div></header>
<nav class="ix"><a href="#cards">Flip cards</a><a href="#loop">Daily loop</a>@@NAV@@</nav><main>
<section class="fc" id="cards"><h2>Flip cards</h2><div class="fcc" id="fq" tabindex="0">…</div><div class="fb"><button id="flip">Show answer</button><button class="ok" id="ok">I knew it</button><button class="no" id="no">Again</button></div><p id="fst"></p></section>
@@LOOP@@@@TOPS@@</main><script>
const C=@@CARDS@@;const K='merken:';let st;try{st=JSON.parse(localStorage.getItem(K+'st'))||{}}catch(e){st={}}
let q=[],cur=null,show=false;const save=()=>{try{localStorage.setItem(K+'st',JSON.stringify(st))}catch(e){}};
function build(){const now=Date.now();q=C.map((c,i)=>i).filter(i=>!st[i]||st[i]<=now);for(let i=q.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[q[i],q[j]]=[q[j],q[i]]}}
function next(){if(!q.length)build();cur=q.shift();show=false;draw()}
function draw(){const f=document.getElementById('fq');if(cur===undefined){f.textContent='All cards done for today. Come back tomorrow.';return}
 f.textContent=show?C[cur][1]:C[cur][0];f.classList.toggle('a',show);document.getElementById('flip').textContent=show?'Show question':'Show answer';
 const now=Date.now(),due=C.filter((c,i)=>!st[i]||st[i]<=now).length;document.getElementById('fst').textContent=due+' cards due today of '+C.length+'. "I knew it" brings a card back later (1, 2, 4, 8 days).'}
const lvl=i=>(st['l'+i]||0);
document.getElementById('flip').onclick=()=>{show=!show;draw()};document.getElementById('fq').onclick=()=>{show=!show;draw()};
document.getElementById('ok').onclick=()=>{if(cur===undefined)return;const l=lvl(cur)+1;st['l'+cur]=l;st[cur]=Date.now()+[1,2,4,8,15][Math.min(l-1,4)]*864e5;save();next()};
document.getElementById('no').onclick=()=>{if(cur===undefined)return;st['l'+cur]=0;st[cur]=0;q.push(cur);save();next()};
build();next();
</script></body></html>'''
nav=''.join('<a href="#%s">%s</a>'%(t[0],t[1].split(' · ')[0]) for t in TOP)+'<a href="#gen">18</a><a href="#voc">19 Words</a>'
tops=''.join(card(t) for t in TOP)+gen+voc
out=PAGE.replace('@@NAV@@',nav).replace('@@LOOP@@',loop).replace('@@TOPS@@',tops).replace('@@CARDS@@',json.dumps(CARDS,ensure_ascii=False))
os.makedirs(os.path.join(D,'Merken'),exist_ok=True)
open(os.path.join(D,'Merken','index.html'),'w',encoding='utf-8').write(out)
print('ok',len(CARDS),len(out))
