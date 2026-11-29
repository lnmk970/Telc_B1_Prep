# -*- coding: utf-8 -*-
"""telc-format section for Schreiben-Vorlagen. Concepts from the telc B1 training book (rewritten, original examples)."""

GLANCE = [
 ('Aufgabe', 'Task', 'Sie bekommen eine private oder halbformelle E-Mail und vier Leitpunkte. Sie schreiben die Antwort.', 'You get a private or semi-formal e-mail and four bullet points (Leitpunkte). You write the reply.'),
 ('Zeit', 'Time', '30 Minuten', '30 minutes. The last part of the written exam, after Lesen, Sprachbausteine and Hören.'),
 ('Punkte', 'Points', 'max. 45 Punkte (15 % der Gesamtnote)', 'Three criteria, each A = 5, B = 3, C = 1, D = 0. The sum is multiplied by 3. Example: A + A + B = 13 × 3 = 39 points; B + C + C = 5 × 3 = 15 points.'),
 ('Nicht verlangt', 'Not required', 'Absender, Empfänger, Datum, Betreffzeile', 'The exam does not ask for letter parts such as sender, date or subject line. You do need a greeting and a closing, each in its own line. A short subject line does no harm.'),
 ('Länge', 'Length', 'keine feste Wortzahl', 'No official word count. Our guideline: 90–120 words, enough for 1–3 sentences per Leitpunkt plus greeting, opening and closing.'),
]

CRIT = [
 ('I Aufgabenbewältigung', 'Task fulfilment',
  [('4 Leitpunkte = A (5)', '3 = B (3) · 2 = C (1) · 0–1 = D (0)'),
   ('Ein Leitpunkt zählt,', 'wenn er sinnvoll, verständlich und passend zur Aufgabe bearbeitet ist. Ein kurzer Satz reicht.'),
   ('Zwei Leitpunkte in einem Satz', 'sind erlaubt. Hat ein Leitpunkt zwei Teile (z. B. „wann und wo“), reicht eine Antwort.'),
   ('Thema verfehlt', 'Wrong topic = D in all three criteria. Wrong situation (e.g. you invite although you should accept) = D only here.')],
  'Did you answer all four points, in the right role? One short, clear sentence per point is enough.'),
 ('II Kommunikative Gestaltung', 'Communication and style',
  [('Register', 'Du or Sie must match the e-mail and stay the same all the way through.'),
   ('Verbindungen', 'Connect the points (weil, deshalb, außerdem, aber …). Points standing next to each other without links stop you from getting an A.'),
   ('Satzanfänge', 'If most sentences start with „Ich“ or „Wir“, you do not get an A. Start with time, place, a connector or the other person.'),
   ('E-Mail-Merkmale', 'Greeting at the start and closing at the end, each in its own line. Missing = no A.')],
  'Does it read like a real e-mail with a varied vocabulary and linked sentences?'),
 ('III Formale Richtigkeit', 'Accuracy',
  [('Verständlichkeit zuerst', 'Understanding comes first. Ending and gender mistakes cost less than mistakes in verb agreement.'),
   ('Rechtschreibung', 'Nouns with a capital letter, ß/ss, commas before dass/weil.'),
   ('Einfache Strukturen', 'Many mistakes in simple structures (verb position, haben/sein, cases) lead to C.')],
  'Is the grammar good enough that nothing has to be guessed?'),
]

PLAN = [
 ('0–5 Min.', 'E-Mail lesen', 'Read the e-mail twice. Who writes? Why? Underline every question and request. These are your Leitpunkte.'),
 ('5–8 Min.', 'Stichpunkte und Reihenfolge', 'For each Leitpunkt write 2–3 keywords: answer + reason or detail. Choose a logical order, it does not have to follow the sheet.'),
 ('8–25 Min.', 'Schreiben', 'Greeting → thanks/opening → four points with links → closing wish → sign-off. Vary the sentence starts.'),
 ('25–30 Min.', 'Prüfen', 'Check: all four points? Verb position (weil: verb at the end)? Capital letters? du/Sie the same everywhere?'),
]

# ---- Register table: (register, en, Anrede, Gruss)
REGISTER = [
 ('formell', 'formal', 'Sehr geehrte Damen und Herren, · Sehr geehrte Frau Berger, · Sehr geehrter Herr Weber,', 'Mit freundlichen Grüßen'),
 ('halbformell', 'semi-formal', 'Guten Tag, Frau Berger, · Liebe Frau Berger, · Hallo Herr Weber, (Sie-Form)', 'Mit besten Grüßen · Freundliche Grüße · Beste Grüße'),
 ('informell', 'informal', 'Hallo Anna, · Liebe Anna, · Lieber Jonas, · Hi Anna,', 'Viele Grüße · Liebe Grüße · Herzliche Grüße · Alles Liebe · Bis bald!'),
]
REGISTER_RULE = ('Antworten Sie im Register der E-Mail, die Sie bekommen haben. Duzt die Person Sie? Dann duzen Sie zurück. Siezt sie Sie? Dann siezen Sie.',
                 'Answer in the register of the e-mail you received. If the writer uses du, answer with du. If she uses Sie, answer with Sie. Never mix.')

# ---- Connectors
CONN = [
 ('Grund', 'reason', [('{{weil}} … (Verb am Ende)', 'because'), ('{{denn}} … (normale Wortstellung)', 'because'), ('{{deshalb / deswegen / darum}} + Verb an Position 2', 'therefore'), ('{{da}} … (Verb am Ende)', 'since')]),
 ('Gegensatz', 'contrast', [('{{aber}} / {{jedoch}}', 'but / however'), ('{{trotzdem}} + Verb an Position 2', 'nevertheless'), ('{{obwohl}} … (Verb am Ende)', 'although'), ('{{sondern}} (nach „nicht“)', 'but rather')]),
 ('Ergänzung', 'adding', [('{{außerdem}} / {{zusätzlich}} / {{auch}}', 'besides / in addition'), ('{{übrigens}}', 'by the way'), ('{{nicht nur …, sondern auch …}}', 'not only … but also')]),
 ('Reihenfolge', 'sequence', [('{{zuerst}} → {{dann}} → {{danach}} → {{schließlich}}', 'first → then → after that → finally'), ('{{bevor}} / {{nachdem}} / {{während}}', 'before / after / while')]),
 ('Bedingung und Zweck', 'condition, purpose', [('{{wenn}} / {{falls}} … (Verb am Ende)', 'if'), ('{{damit}} … / {{um … zu}} + Infinitiv', 'so that / in order to')]),
 ('Überleitung', 'transition phrases', [('{{Zu deiner Frage:}} …', 'To your question: …'), ('{{Was … betrifft,}} …', 'As for …'), ('{{Noch etwas:}} …', 'One more thing: …'), ('{{Zum Schluss möchte ich noch sagen,}} …', 'Finally I would like to say …')]),
]

VARY = [
 ('Ich kann helfen. Ich habe Zeit. Ich kenne jemanden. Ich bringe Salat mit.', 'Four sentences, all start with Ich, no links. That blocks the A in criterion II.'),
 ('{{Natürlich helfe ich gern,}} denn am Samstag habe ich frei. {{Wegen des Transporters}} musst du dir keine Sorgen machen: Ein Kollege kann uns einen leihen. {{Zur Feier}} bringe ich einen Salat mit.', 'Same content: varied starts (Natürlich / Wegen / Zur Feier), a reason (denn), a colon, no Ich at the start.'),
]

ERRORS = [
 ('Niemand kann mir nicht helfen.', 'Niemand kann mir helfen.', 'No double negation: niemand / nichts / kein already negate.'),
 ('Eigentlich habe mich verletzt.', 'Ich habe mich verletzt.', 'Never leave out the subject. Reflexive verbs need the pronoun mich / dich / sich.'),
 ('Gestern ich gehe zum Arzt.', 'Gestern bin ich zum Arzt gegangen.', 'Position 1 is „Gestern“, so the verb comes second. Past events: Perfekt (ist … gegangen).'),
 ('Ich möchte eine traditionelles Gericht kochen.', 'Ich möchte ein traditionelles Gericht kochen.', 'das Gericht is neuter, so ein + traditionelles.'),
 ('Wenn der Ball kam, bin ich gefallen.', 'Als der Ball kam, bin ich gefallen.', 'A single event in the past: als, not wenn.'),
 ('Weil ich bin müde, bleibe ich zu Hause.', 'Weil ich müde bin, bleibe ich zu Hause.', 'After weil the verb goes to the end of the clause.'),
 ('Du konnst am Samstag kommen.', 'Du kannst am Samstag kommen.', 'Check irregular modal verbs: ich kann, du kannst, er kann.'),
]

# ---- Four model tasks in telc format
TASKS = [
 dict(id='tm1', t='Umzug und Feier', te='Moving day and party', reg='informell (du)',
  mail='Hallo [Name],\nich habe endlich eine neue Wohnung gefunden und ziehe am 15. März um! Leider habe ich nicht genug Helfer. Hast du am Samstag Zeit? Wir müssen auch ein schweres Sofa tragen. Kennst du jemanden mit einem Transporter? Danach möchte ich mit allen Pizza essen und ein bisschen feiern. Was kannst du mitbringen? Und was gibt es bei dir Neues? Schreib mir bald!\nViele Grüße\nJan',
  lp=['ob Sie beim Umzug helfen können', 'wer einen Transporter hat', 'was Sie zur Feier mitbringen', 'was es bei Ihnen Neues gibt'],
  notes=['Samstag frei → gern helfen', 'Kollege Murat → Transporter, frage ihn morgen', 'Salat + Getränke', 'neue Stelle seit Montag'],
  order='1 Glückwunsch → 2 Hilfe → 3 Transporter → 4 Feier → 5 Neuigkeit → Schluss',
  de='Hallo Jan,\n\nherzlichen Glückwunsch zur neuen Wohnung! Das ist wirklich eine tolle Nachricht. {{Natürlich helfe ich dir gern}} beim Umzug, denn am 15. März habe ich zum Glück frei. {{Wegen des Transporters}} musst du dir keine Sorgen machen: Mein Kollege Murat hat einen und kann dir bestimmt helfen. Ich frage ihn gleich morgen. {{Außerdem}} bringe ich zur Feier einen Salat und ein paar Getränke mit, damit du nicht alles allein kaufen musst. {{Bei mir gibt es auch Neuigkeiten:}} Seit Montag habe ich eine neue Stelle. Das erzähle ich dir aber lieber persönlich. {{Schreib mir bitte kurz,}} um wie viel Uhr wir anfangen.\n\nBis bald und liebe Grüße\nManoj',
  en='Hello Jan, congratulations on the new flat! That is really great news. Of course I will gladly help you with the move, because on 15 March I am free, luckily. You do not have to worry about the van: my colleague Murat has one and can surely help you. I will ask him tomorrow. I will also bring a salad and a few drinks to the party so that you do not have to buy everything yourself. I have news too: since Monday I have a new job. But I would rather tell you in person. Please write me briefly what time we start. See you soon and love, Manoj',
  why='All four points answered, each with a reason or detail. Starts vary (Natürlich, Wegen, Außerdem, Bei mir). Linked with denn, damit, aber. Closing wish and question at the end.'),
 dict(id='tm2', t='Kursausflug', te='Course trip', reg='halbformell (Sie)',
  mail='Liebe Kursteilnehmende,\nam Ende des Kurses möchten wir gemeinsam einen Ausflug nach Köln machen. Er findet am Samstag, dem 14. Juni, statt. Bitte schreiben Sie mir, ob Sie mitkommen möchten. Wir können mit dem Zug oder in Fahrgemeinschaften fahren – was ist Ihnen lieber? Für das Programm haben wir noch keine Idee: Was würden Sie gern besichtigen? Mittags wollen wir zusammen essen. Haben Sie besondere Wünsche?\nMit freundlichen Grüßen\nClaudia Berger',
  lp=['ob Sie mitkommen', 'wie Sie anreisen möchten', 'was Sie besichtigen möchten', 'welche Wünsche Sie beim Essen haben'],
  notes=['gern mitkommen, Köln kennenlernen', 'Zug – kein Auto, schnell', 'Dom, Schokoladenmuseum', 'am liebsten vegetarisch'],
  order='1 Dank + Zusage → 2 Anreise → 3 Programm → 4 Essen → Treffpunkt erfragen',
  de='Guten Tag Frau Berger,\n\nvielen Dank für Ihre Einladung. {{Ich komme sehr gern mit,}} denn ich möchte Köln schon lange kennenlernen. {{Was die Anreise betrifft,}} fahre ich lieber mit dem Zug, weil ich kein Auto habe und der Zug schnell und bequem ist. {{Wenn möglich,}} würde ich gern den Dom und danach das Schokoladenmuseum besichtigen. {{Beim Mittagessen habe ich keine besonderen Wünsche,}} aber ich esse am liebsten vegetarisch. Ein Restaurant mit vegetarischen Gerichten wäre deshalb ideal. {{Bitte teilen Sie mir mit,}} wann und wo wir uns am Bahnhof treffen.\n\nMit besten Grüßen\nManoj Lakkoju',
  en='Good day Ms Berger, thank you for your invitation. I will gladly come along because I have wanted to get to know Cologne for a long time. As for the journey, I prefer to take the train because I do not have a car and the train is quick and comfortable. If possible I would like to visit the cathedral and then the chocolate museum. For lunch I have no special wishes, but I prefer vegetarian food. A restaurant with vegetarian dishes would therefore be ideal. Please tell me when and where we meet at the station. Best regards, Manoj Lakkoju',
  why='Sie-form throughout, because the course leader uses Sie. Semi-formal greeting and closing. Polite forms: würde gern, wäre ideal, Bitte teilen Sie mir mit.'),
 dict(id='tm3', t='Deutsch lernen', te='Learning German', reg='informell (du)',
  mail='Liebe(r) …,\nwie geht es dir? Ich möchte endlich besser Deutsch sprechen, weil ich im Herbst einen neuen Job suchen will. Du lernst ja auch schon länger Deutsch. Wie machst du das? Kannst du mir eine App oder ein Buch empfehlen? Ich habe gehört, dass es hier ein Sprachcafé gibt. Gehen wir mal zusammen hin? Und was gibt es bei dir Neues? Melde dich bald!\nLiebe Grüße\nSara',
  lp=['wie Sie Deutsch lernen', 'welche App oder welches Buch Sie empfehlen', 'ob Sie zum Sprachcafé mitgehen', 'was es bei Ihnen Neues gibt'],
  notes=['seit 1 Jahr, täglich 30 Min., Kurs', 'App mit kurzen Übungen + Audio', 'Donnerstagabend frei', 'telc-Prüfung im Februar'],
  order='1 Wie geht’s → 2 Lernen + Tipp → 3 App → 4 Sprachcafé → 5 Neuigkeit',
  de='Liebe Sara,\n\nvielen Dank für deine Mail! Mir geht es gut, und ich finde es toll, dass du Deutsch lernen willst. {{Ich lerne seit über einem Jahr}} jeden Tag eine halbe Stunde und besuche außerdem einen Kurs. {{Mein Tipp:}} Sprich so oft wie möglich, auch wenn du Fehler machst. {{Als Hilfe kann ich dir}} eine App mit kurzen Übungen und Audio empfehlen, denn so lernst du auch die Aussprache. {{Die Idee mit dem Sprachcafé finde ich super!}} Am Donnerstagabend habe ich Zeit. Wollen wir dann zusammen hingehen? {{Bei mir gibt es übrigens Neuigkeiten:}} Im Februar mache ich die telc-Prüfung B1 und lerne dafür im Moment sehr viel.\n\nSchreib mir bitte, ob der Donnerstag für dich passt.\nLiebe Grüße\nManoj',
  en='Dear Sara, thanks for your mail! I am fine and I think it is great that you want to learn German. I have been learning for over a year, half an hour every day, and I also attend a course. My tip: speak as often as possible, even if you make mistakes. For help I can recommend an app with short exercises and audio, because that way you learn pronunciation too. I think the idea of the language café is great! On Thursday evening I have time. Shall we go together? By the way, I have news: in February I take the telc B1 exam and am studying a lot for it at the moment. Please write me whether Thursday suits you. Love, Manoj',
  why='Good advice section (Mein Tipp, empfehlen), an invitation answered with a concrete day, and a real piece of news. Connectors: denn, auch wenn, außerdem.'),
 dict(id='tm4', t='Geschenk für eine Kollegin', te='Gift for a colleague', reg='halbformell, Kollegen duzen sich (du)',
  mail='Hallo [Name],\nLisa hat nächste Woche Geburtstag und wir wollen ihr gemeinsam etwas schenken. Machst du mit? Jeder gibt etwa zehn Euro. Hast du eine Idee, was wir kaufen können? Lisa mag Pflanzen und Kaffee. Und wann können wir ihr das Geschenk geben? Ich dachte an Mittwoch in der Mittagspause.\nViele Grüße\nTim',
  lp=['ob Sie mitmachen', 'was Sie zu dem Betrag sagen', 'welche Geschenkidee Sie haben', 'wann Sie Zeit haben'],
  notes=['gern mitmachen', '10 € okay, Geld morgen im Büro', 'Pflanze + Kaffee, ich kaufe Pflanze', 'Mittwoch Mittagspause passt'],
  order='1 Dank + Zusage → 2 Betrag → 3 Idee → 4 Termin',
  de='Hallo Tim,\n\ndanke für deine Nachricht! {{Ich mache natürlich gern mit.}} Zehn Euro finde ich völlig in Ordnung, ich gebe dir das Geld morgen früh im Büro. {{Zur Geschenkidee:}} Wie wäre es mit einer schönen Pflanze und einer Packung guten Kaffee? Das passt gut, weil Lisa beides mag. Die Pflanze kaufe ich gern, wenn du den Kaffee besorgst. {{Am Mittwoch in der Mittagspause passt es mir gut.}} Dann können wir ihr alles zusammen überreichen.\n\nBis dann und viele Grüße\nManoj',
  en='Hello Tim, thanks for your message! Of course I will join in. Ten euros is completely fine, I will give you the money in the office tomorrow morning. About the gift idea: how about a nice plant and a pack of good coffee? That fits well because Lisa likes both. I am happy to buy the plant if you get the coffee. Wednesday at lunch break suits me well. Then we can hand everything over to her together. See you then and best wishes, Manoj',
  why='Short but complete. Each point is answered in 1–2 sentences. Wie wäre es mit … is a polite suggestion. wenn links the two jobs.'),
]
