# -*- coding: utf-8 -*-
"""telc-format content for the Sprechen page. Concepts from the telc B1 training book, rewritten with original examples."""

EXAM_ROWS = [
 ('Ablauf', 'Format', 'Paarprüfung, insgesamt ca. 15 Minuten. Zwei Prüfende: eine/r führt das Gespräch, eine/r bewertet.', 'You take the exam together with another candidate, about 15 minutes. Two examiners: one leads, one scores. A single candidate is possible; then an examiner plays the partner.'),
 ('Vorbereitung', 'Preparation', '20 Minuten, alle drei Aufgabenblätter, Notizen auf gestempeltem Papier.', 'You get all three task sheets and 20 minutes. Notes go on the stamped paper only (not on the task sheet). You may take your notes into the room, but you must not read from them.'),
 ('Teil 1', 'Part 1', 'Einander kennenlernen · ca. 3 Min. · 15 Punkte', 'Getting to know each other. Always the same seven topics.'),
 ('Teil 2', 'Part 2', 'Über ein Thema sprechen · ca. 6 Min. · 30 Punkte', 'Each of you reads a different opinion on the same topic. You report it in your own words, then you discuss with your own opinion and experience.'),
 ('Teil 3', 'Part 3', 'Gemeinsam etwas planen · ca. 6 Min. · 30 Punkte', 'You plan an event together, bring in your own ideas, react to your partner and decide who does what.'),
 ('Bestehen', 'Passing', '45 von 75 Punkten (60 %) in der mündlichen Prüfung', 'You also need 135 of 225 in the written part. Grades from the total of 300: 270–300 very good, 240–269.5 good, 210–239.5 satisfactory, 180–209.5 sufficient.'),
]

CRIT4 = [
 ('1 Ausdrucksfähigkeit', 'Expression', 'Wortschatz, passende Ausdrucksweise, Sprechabsicht', 'Vocabulary, fitting wording, getting your message across.'),
 ('2 Aufgabenbewältigung', 'Task handling', 'Gesprächsbeteiligung, Strategien (nachfragen, umschreiben), Flüssigkeit', 'Taking part, using strategies (asking back, describing a word you forgot), fluency.'),
 ('3 Formale Richtigkeit', 'Accuracy', 'Satzbau und Endungen', 'Sentence structure and endings. Mistakes are fine if they do not stop understanding.'),
 ('4 Aussprache und Intonation', 'Pronunciation', 'Verständlichkeit, Satzmelodie', 'Being understood, sentence melody.'),
]
CRIT4_NOTE = ('Teil 1: Kriterium 1–3 je A = 4 / B = 3 / C = 1 / D = 0, Aussprache A = 3 / B = 2 / C = 1 / D = 0 (zusammen max. 15). Teil 2 und 3: Kriterium 1–3 je A = 8 / B = 6 / C = 2 / D = 0, Aussprache A = 6 / B = 4 / C = 2 / D = 0 (zusammen max. 30).',
              'Each criterion is graded A to D. Part 1 maximum 15, parts 2 and 3 maximum 30 each, together 75. Pronunciation counts a little less than the other three. Two examiners grade you independently.')

PREP = [
 ('ca. 2 Min.', 'Teil 1', 'Only repeat your keywords. You prepared this at home.'),
 ('ca. 10 Min.', 'Teil 2', 'Read your opinion. Mark keywords. Write 6–8 keywords (not sentences), rephrase them with synonyms or opposites, add two arguments and one example of your own.'),
 ('ca. 6 Min.', 'Teil 3', 'Read the situation. For each bullet write one idea. Think of one counter-idea and one place and time.'),
 ('ca. 2 Min.', 'Puffer', 'Look through your notes once. Breathe.'),
]

# ---------------- TEIL 1
SEVEN = [
 ('1', 'Name', 'Name', 'Vorname Nachname · Spitzname?', 'Wie heißt du? · Wie schreibt man das?', 'Wie ist Ihr Name? · Wie schreibt man das?', 'Ich heiße … {{Meine Freunde nennen mich}} …', 'My name is … my friends call me …'),
 ('2', 'Herkunft', 'Home', 'Land · Stadt/Region · ein Satz dazu', 'Woher kommst du? · Wie ist es dort?', 'Woher kommen Sie? · Wie ist es dort?', 'Ich komme aus …, aus der Region … {{Dort ist es}} [[Adjektiv]], {{besonders im}} [[Jahreszeit]].', 'I come from …, from the region … It is … there, especially in …'),
 ('3', 'Wohnen', 'Living', 'Wohnung/Haus · Stadt · seit wann · mit wem', 'Wo wohnst du? · Wohnst du allein oder mit anderen?', 'Wo wohnen Sie? · Gefällt es Ihnen dort?', 'Ich wohne in … {{seit}} [[Zeit]] {{in einer Wohnung mit}} [[Zimmeranzahl]]. {{Mir gefällt, dass}} [[…]].', 'I live in … for … in a flat with … rooms. I like that …'),
 ('4', 'Familie', 'Family', 'verheiratet? · Kinder? · Geschwister? · Eltern wo?', 'Hast du Geschwister? · Bist du verheiratet?', 'Haben Sie Kinder? · Sind Sie verheiratet?', 'Ich bin [[verheiratet / ledig]]. {{Meine Eltern leben in}} [[Ort]]. {{Ich habe}} [[Zahl]] {{Bruder / Schwester.}}', 'I am married / single. My parents live in … I have … brother(s)/sister(s).'),
 ('5', 'Deutsch', 'Learning German', 'wo? · seit wann? · wie oft? · warum?', 'Wo hast du Deutsch gelernt? · Seit wann lernst du Deutsch?', 'Wie lange lernen Sie schon Deutsch? · Wo lernen Sie?', '{{Ich lerne seit}} [[Zeit]] {{Deutsch,}} {{und zwar in}} [[Kurs / App / Alltag]]. {{Ich brauche Deutsch für}} [[Beruf / Alltag]].', 'I have been learning German for … in … I need German for …'),
 ('6', 'Beruf/Studium', 'Job / studies', 'Beruf · Firma · Aufgaben · was gefällt', 'Was machst du beruflich? · Was gefällt dir daran?', 'Was machen Sie beruflich? · Was machen Sie dabei genau?', '{{Ich arbeite als}} [[Beruf]] {{bei}} [[Firma]]. {{Dort kümmere ich mich um}} [[Aufgabe]]. {{Besonders gern mag ich}} [[…]].', 'I work as … at … There I take care of … I especially like …'),
 ('7', 'Sprachen', 'Languages', 'Muttersprache · weitere · wie lange · warum', 'Welche Sprachen sprichst du? · Warum hast du … gelernt?', 'Welche Sprachen sprechen Sie? · Wie lange lernen Sie schon …?', '{{Meine Muttersprache ist}} [[Sprache]]. {{Außerdem spreche ich}} [[Sprache]], {{weil}} [[Grund, Verb am Ende]].', 'My mother tongue is … I also speak …, because …'),
]
SHORT_LONG = [
 ('Ich komme aus Indien.', 'Ich komme aus Indien, aus dem Süden. Dort ist es das ganze Jahr warm, und das Essen ist sehr scharf. Seit sieben Jahren lebe ich in Deutschland.', 'Short answer: the conversation dies. Add place, a detail, a link to the next topic.'),
 ('Ich arbeite bei einer Firma.', 'Ich arbeite als Softwareentwickler bei einer Firma in Aachen. Ich kümmere mich um die Technik hinter der Sprachsteuerung im Auto. Das gefällt mir, weil ich jeden Tag etwas Neues lerne.', 'Job + task + reason with weil.'),
 ('Ja, ich habe einen Bruder.', 'Ja, ich habe einen Bruder. Er ist jünger als ich und wohnt noch in Indien. Wir telefonieren fast jede Woche.', 'A yes/no question deserves more than yes. Say who, where, how often.'),
]
REACT = [
 ('Gespräch beginnen', 'Starting', [('{{Guten Tag! Schön, Sie kennenzulernen.}} / {{Hallo! Ich bin}} [[Name]].', 'Good day, nice to meet you. / Hi, I am …'), ('{{Sollen wir uns duzen oder siezen?}}', 'Shall we use du or Sie?')]),
 ('Interesse zeigen', 'Showing interest', [('{{Ach, wirklich?}} · {{Das ist ja interessant!}} · {{Oh, spannend!}}', 'Oh really? That is interesting! Exciting!'), ('{{Bei mir ist das ähnlich.}} · {{Ich auch!}}', 'With me it is similar. Me too!')]),
 ('Nachfragen und Hilfe', 'Asking back', [('{{Wie bitte?}} · {{Können Sie / Kannst du das bitte wiederholen?}}', 'Pardon? Could you repeat that?'), ('{{Was bedeutet das Wort}} „…“{{?}} · {{Wie meinen Sie / meinst du das?}}', 'What does the word … mean? What do you mean?'), ('{{Könnten Sie bitte etwas langsamer sprechen?}}', 'Could you speak a bit slower?'), ('{{Wie sagt man …?}} · {{Das ist ein Ding, mit dem man …}}', 'How do you say …? It is a thing you use to … (describing a word you forgot)')]),
 ('Thema weiterführen', 'Moving on', [('{{Und was machst du genau bei der Arbeit / im Studium?}}', 'And what exactly do you do at work / in your studies?'), ('{{Du hast gesagt, dass du gern reist. Wohin am liebsten?}}', 'You said you like to travel. Where to, most of all?'), ('{{Wo genau ist das?}} · {{Und wie war das bei dir?}}', 'Where exactly is that? And how was that for you?')]),
 ('Gespräch beenden', 'Ending', [('{{Es war schön, mit dir zu sprechen.}}', 'It was nice talking to you.')]),
]
T1_RULES = [
 'Clear at the start: du or Sie. Keep it for all three parts.',
 'Ask W-questions (wo, wie, was, warum, seit wann) rather than yes/no questions: they get longer answers.',
 'Answer every question with at least two sentences. Never only „Ja“ or „Nein“.',
 'Ask a question for every topic of the list, and react to what your partner says.',
 'Not on the list but allowed: free time, travel, food. The examiner may add a topic.',
 'Better to avoid: topics that start arguments or are too private (politics, religion, money, personal problems).',
 'Time yourself: Teil 1 is only about 3 minutes, about 90 seconds of speaking each.',
]

# ---------------- TEIL 2
T2_STEPS = [
 ('1 Lesen', 'Read', 'Read your opinion text. Know which side the person is on. Mark keywords (nouns, verbs, adjectives).'),
 ('2 Notizen', 'Notes', 'Write keywords, not sentences. Rephrase while you write: use synonyms or opposites, so you do not repeat the text word for word.'),
 ('3 Berichten', 'Report', 'Tell your partner what you read: topic, who thinks what, the reasons. Use indirect speech (sie sagt, dass …).'),
 ('4 Austauschen', 'Discuss', 'Listen to your partner’s report. React (agree, disagree). Give your opinion with a reason and an example from your life. Ask a question back.'),
]
NOTE_REPHRASE = [
 ('Zimmer klein – Miete günstig', 'The room is small, rent is cheap. Keywords only, no sentence.'),
 ('günstig ↔ nicht teuer · sich leisten können ↔ zu wenig Geld haben', 'Use a synonym or an opposite so you speak freely.'),
 ('viel arbeiten ↔ wenig Freizeit · Stau ↔ lange Fahrzeit', 'Rephrase concrete things in your own words.'),
 ('Beispiel von mir: …', 'Always one own example, it can even be invented.'),
]
T2_TEMPLATE = dict(t='Vorlage: Meinung wiedergeben und diskutieren', te='Template: report an opinion and discuss', lines=[
 ('{{In meinem Text geht es um}} [[Thema]]. [[Name]] {{ist der Meinung, dass}} [[Hauptaussage, Verb am Ende]].', 'My text is about … X thinks that …'),
 ('{{Als Grund nennt er / sie,}} {{dass}} [[Grund 1, Verb am Ende]]. {{Außerdem sagt er / sie,}} {{dass}} [[Grund 2]].', 'As a reason he/she names that … Also he/she says that …'),
 ('{{Er / Sie findet, dass}} [[Wunsch oder Forderung]]. {{Und was steht in deinem Text?}}', 'He/she finds that … And what is in your text?'),
 ('{{Das ist interessant. In meinem Text sieht}} [[Name]] {{das anders / ähnlich:}} [[…]].', 'That is interesting. In my text X sees it differently / similarly.'),
 ('{{Ich stimme}} [[Name]] {{zu / nicht zu, denn}} [[Grund]]. {{Zum Beispiel}} [[eigenes Beispiel]].', 'I (dis)agree with X because … For example …'),
 ('{{Meiner Meinung nach}} [[…]]. {{Wie siehst du das?}} / {{Hast du das auch schon erlebt?}}', 'In my opinion … How do you see it? / Have you experienced that too?'),
])
T2_BANKS = [
 ('Eigene Meinung sagen', 'Giving your opinion', [('{{Ich bin der Meinung, dass}} …', 'I am of the opinion that …'), ('{{Ich finde, dass}} … · {{Meiner Meinung nach}} …', 'I think that … In my opinion …'), ('{{Ich bin dafür / dagegen, dass}} …', 'I am for / against …'), ('{{Ich bin überzeugt davon, dass}} …', 'I am convinced that …')]),
 ('Zustimmen', 'Agreeing', [('{{Da gebe ich dir recht.}}', 'I agree with you there.'), ('{{Das sehe ich auch so.}} · {{Ich stimme dir zu.}}', 'I see it that way too. I agree.'), ('{{Das stimmt.}} · {{Genau!}}', 'That is true. Exactly!')]),
 ('Widersprechen', 'Disagreeing politely', [('{{Da muss ich dir widersprechen.}}', 'I have to disagree there.'), ('{{Das sehe ich anders.}} · {{Ich bin nicht dieser Meinung.}}', 'I see it differently. I am not of that opinion.'), ('{{Das stimmt zwar, aber}} …', 'That is true, but …'), ('{{Einerseits}} …, {{andererseits}} …', 'On the one hand …, on the other hand …')]),
 ('Beispiele und Erfahrungen', 'Examples and experience', [('{{Zum Beispiel}} … · {{Bei mir war das so:}} …', 'For example … With me it was like this: …'), ('{{Ich kenne jemanden, der}} …', 'I know someone who …'), ('{{In meiner Familie / In meinem Heimatland}} …', 'In my family / in my home country …')]),
 ('Pro und Kontra nennen', 'Pro and contra', [('{{Ein Vorteil ist, dass}} … · {{Ein Nachteil ist, dass}} …', 'An advantage is that … A disadvantage is that …'), ('{{Dafür spricht, dass}} … · {{Dagegen spricht, dass}} …', 'In favour: … Against: …')]),
 ('Den Partner einbeziehen', 'Involving your partner', [('{{Wie siehst du das?}} · {{Was denkst du darüber?}}', 'How do you see it? What do you think?'), ('{{Hast du das auch schon erlebt?}}', 'Have you experienced that too?'), ('{{Was würdest du tun?}}', 'What would you do?')]),
]
PROCON = [
 ('Homeoffice', 'Working from home', 'Fahrzeit sparen · ruhig arbeiten · flexibel', 'einsam · Kinder stören · Arbeit und Freizeit mischen sich'),
 ('Auto oder Fahrrad', 'Car or bicycle', 'gesund · kostenlos · kein Stau · kein Parkplatz nötig', 'Regen und Kälte · weit weg · Einkäufe und Kinder schwer zu transportieren'),
 ('Online-Kurs oder Kurs vor Ort', 'Online or in person', 'günstiger · keine Fahrt · Videos wiederholen', 'weniger sprechen · schwerer konzentrieren · weniger Kontakt'),
 ('Haustiere in der Stadt', 'Pets in the city', 'nicht allein · Bewegung · gut für Kinder', 'kleine Wohnung · Kosten · Urlaub schwierig'),
 ('Online einkaufen', 'Shopping online', 'bequem · Preise vergleichen · immer offen', 'Rücksendung · Verpackungsmüll · nichts anprobieren'),
 ('Fernsehen und Streaming', 'TV and streaming', 'entspannen · lernen (Doku) · gemeinsam schauen', 'zu viel Zeit · wenig Bewegung · Werbung'),
]
T2_TASKS = [
 dict(id='n1', t='Homeoffice', te='Working from home',
  a='Katrin: „Seit zwei Jahren arbeite ich drei Tage pro Woche zu Hause. Ich spare jeden Tag eine Stunde Fahrzeit und kann mir die Arbeit besser einteilen. Außerdem bin ich zu Hause ruhiger und mache weniger Fehler. Nur manchmal fehlen mir die Kollegen. Ich finde, jede Firma sollte Homeoffice anbieten.“',
  b='Ralf: „Ich arbeite lieber im Büro. Zu Hause lenken mich die Kinder und der Haushalt ab, und abends kann ich nicht abschalten. Im Büro kann ich Kollegen schnell etwas fragen, und wir lernen viel voneinander. Homeoffice ist nur für wenige Berufe gut.“',
  notes='Katrin: Homeoffice 3 Tage · Fahrzeit sparen · ruhiger, weniger Fehler · manchmal einsam · alle Firmen sollen anbieten',
  ra=('{{In meinem Text geht es um}} das Homeoffice. Katrin arbeitet seit zwei Jahren an drei Tagen pro Woche von zu Hause. {{Sie sagt, dass}} sie dadurch jeden Tag eine Stunde Fahrzeit spart. Außerdem kann sie zu Hause ruhiger arbeiten und macht weniger Fehler. {{Als Nachteil nennt sie,}} dass ihr manchmal die Kollegen fehlen. {{Sie ist der Meinung, dass}} alle Firmen Homeoffice anbieten sollten. {{Und was steht in deinem Text?}}',
      'My text is about working from home. Katrin has worked at home three days a week for two years. She says she saves an hour of travelling every day. She can also work more quietly and makes fewer mistakes. As a disadvantage she mentions that she sometimes misses her colleagues. She thinks all companies should offer home office. And what is in your text?'),
  rb=('{{Mein Text handelt auch vom Homeoffice, aber}} Ralf sieht das ganz anders. {{Er sagt, dass}} er lieber im Büro arbeitet, weil ihn zu Hause die Kinder und der Haushalt ablenken. Abends kann er nicht abschalten. Im Büro kann er Kollegen schnell etwas fragen, und man lernt voneinander. {{Seiner Meinung nach}} ist Homeoffice nur für wenige Berufe geeignet.',
      'My text is also about home office, but Ralf sees it quite differently. He says that he prefers working in the office because at home the children and the housework distract him. In the evening he cannot switch off. In the office he can quickly ask colleagues and people learn from each other. In his opinion home office suits only a few jobs.'),
  dlg=[('A', '{{Ralf hat gute Argumente.}} Aber ich arbeite selbst zwei Tage pro Woche zu Hause und finde das sehr praktisch. {{Wie ist das bei dir?}}', 'Ralf has good arguments. But I myself work two days a week at home and find it very practical. How is it for you?'),
       ('B', 'Bei mir war es anders. Während der Pandemie hatte ich nur Homeoffice und habe mich oft allein gefühlt. Außerdem hat mein Sohn ständig gestört.', 'It was different for me. During the pandemic I had only home office and often felt alone. And my son kept disturbing me.'),
       ('A', '{{Das kann ich verstehen.}} Aber Katrin sagt ja, dass man weniger Fehler macht. {{Ich bin der Meinung, dass}} man zu Hause konzentrierter arbeitet, wenn man ein eigenes Zimmer hat.', 'I can understand that. But Katrin says you make fewer mistakes. I am of the opinion that you work more concentrated at home if you have your own room.'),
       ('B', '{{Da muss ich dir widersprechen.}} Nicht jeder hat ein eigenes Zimmer. {{Ich denke, ein Mix wäre am besten:}} zwei Tage Homeoffice und drei Tage im Büro.', 'I have to disagree there. Not everybody has their own room. I think a mix would be best: two days of home office and three days in the office.'),
       ('A', '{{Das sehe ich auch so!}} So hat man Ruhe und trifft trotzdem die Kollegen. {{Hast du schon mal mit deinem Chef darüber gesprochen?}}', 'I see it that way too! That way you have peace and still meet your colleagues. Have you ever spoken to your boss about it?'),
       ('B', 'Noch nicht, aber das mache ich nächste Woche. Danke für den Tipp!', 'Not yet, but I will do it next week. Thanks for the tip!')]),
 dict(id='n2', t='Fahrrad statt Auto in der Stadt', te='Bicycle instead of car in the city',
  a='Mehmet: „Ich fahre jeden Tag mit dem Fahrrad zur Arbeit, auch im Winter. Das ist gesund, kostenlos, und ich stehe nie im Stau. In der Stadt gibt es auch kaum Parkplätze. Die Stadt sollte mehr Radwege bauen und die Autos aus dem Zentrum nehmen.“',
  b='Susanne: „Ich brauche mein Auto. Ich wohne am Stadtrand und arbeite im Schichtdienst, oft bis spät abends. Dann fahren kaum Busse, und mit dem Fahrrad ist es im Dunkeln gefährlich. Außerdem muss ich meine Kinder zur Schule bringen. Autos aus der Stadt zu verbieten, finde ich unfair.“',
  notes='Mehmet: Rad täglich, auch Winter · gesund, gratis, kein Stau, keine Parkplätze · mehr Radwege, Autos raus',
  ra=('{{In meinem Text geht es um}} Fahrrad und Auto in der Stadt. Mehmet fährt jeden Tag mit dem Rad zur Arbeit, sogar im Winter. {{Er sagt, dass}} das gesund und kostenlos ist und dass er nie im Stau steht. {{Außerdem erklärt er,}} dass es in der Stadt kaum Parkplätze gibt. {{Er findet, dass}} die Stadt mehr Radwege bauen und die Autos aus dem Zentrum nehmen sollte. {{Wie sieht das in deinem Text aus?}}',
      'My text is about bicycle and car in the city. Mehmet cycles to work every day, even in winter. He says it is healthy and free and that he never sits in traffic. He also explains that there are hardly any parking spaces in the city. He thinks the city should build more cycle paths and take cars out of the centre. What does it look like in your text?'),
  rb=('{{In meinem Text}} sagt Susanne das Gegenteil. {{Sie meint, dass}} sie ihr Auto braucht, weil sie am Stadtrand wohnt und im Schichtdienst arbeitet. Abends fahren kaum Busse, und im Dunkeln ist das Rad gefährlich. {{Dazu kommt,}} dass sie ihre Kinder zur Schule bringen muss. {{Sie findet es unfair,}} Autos aus der Stadt zu verbieten.',
      'In my text Susanne says the opposite. She means that she needs her car because she lives on the edge of town and works shifts. In the evening hardly any buses run, and in the dark the bicycle is dangerous. In addition she has to take her children to school. She finds it unfair to ban cars from the city.'),
  dlg=[('B', '{{Mehmet hat recht, dass}} Radfahren gesund ist. {{Aber}} nicht jeder kann so fahren. {{Hast du auch ein Auto?}}', 'Mehmet is right that cycling is healthy. But not everybody can ride like that. Do you have a car too?'),
       ('A', 'Nein, ich habe keins. Ich fahre mit dem Rad oder mit dem Bus. {{Ich finde, dass}} die Stadt mehr für Radfahrer tun sollte, zum Beispiel sichere Radwege.', 'No, I do not have one. I go by bike or bus. I think the city should do more for cyclists, for example safe cycle paths.'),
       ('B', '{{Da stimme ich dir zu.}} Sichere Radwege wären auch für Susanne gut. {{Aber}} bei Regen oder Kälte fahre ich nicht gern. {{Wie machst du das im Winter?}}', 'I agree with you there. Safe cycle paths would be good for Susanne too. But I do not like riding in rain or cold. How do you manage in winter?'),
       ('A', 'Ich ziehe warme Kleidung an. {{Meiner Meinung nach}} gibt es kein schlechtes Wetter, nur falsche Kleidung. {{Einerseits}} ist es anstrengend, {{andererseits}} spare ich viel Geld.', 'I put on warm clothes. In my opinion there is no bad weather, only the wrong clothes. On the one hand it is tiring, on the other hand I save a lot of money.'),
       ('B', '{{Das stimmt zwar, aber}} mit Kindern ist das schwierig. {{Ich denke, ein Kompromiss wäre gut:}} Radwege bauen, aber Autos nicht ganz verbieten.', 'That is true, but with children it is difficult. I think a compromise would be good: build cycle paths but do not ban cars completely.'),
       ('A', '{{Einverstanden,}} das wäre ein guter Weg für alle.', 'Agreed, that would be a good way for everyone.')]),
 dict(id='n3', t='Deutsch lernen: online oder im Kurs', te='Learning German: online or in a class',
  a='Lena: „Ich lerne Deutsch in einem Online-Kurs. Ich spare Fahrzeit und kann abends nach der Arbeit zu Hause teilnehmen. Der Kurs ist auch günstiger. Die Lehrerin schickt viele Übungen, und ich kann die Videos wiederholen. Für mich ist das perfekt.“',
  b='Omar: „Ich besuche einen Kurs vor Ort. Online ist es schwer, konzentriert zu bleiben, und man spricht viel weniger. Im Kursraum lerne ich Leute kennen, und wir üben zusammen, zum Beispiel Gespräche beim Einkaufen. Ohne Kontakt zu anderen lerne ich nicht gut sprechen.“',
  notes='Lena: Online-Kurs · keine Fahrt, abends · günstiger · viele Übungen, Videos wiederholen · perfekt für sie',
  ra=('{{In meinem Text geht es um}} das Deutschlernen. Lena besucht einen Online-Kurs. {{Sie erzählt, dass}} sie dadurch Fahrzeit spart und abends nach der Arbeit lernen kann. {{Außerdem sagt sie,}} dass der Kurs billiger ist. Sie bekommt viele Übungen und kann die Videos noch einmal ansehen. {{Für sie}} ist der Online-Kurs perfekt. {{Und wie lernt die Person in deinem Text?}}',
      'My text is about learning German. Lena takes an online course. She tells that she saves travel time and can study in the evening after work. She also says the course is cheaper. She gets many exercises and can watch the videos again. For her the online course is perfect. And how does the person in your text learn?'),
  rb=('{{In meinem Text}} lernt Omar in einem Kurs vor Ort. {{Er sagt, dass}} es online schwer ist, konzentriert zu bleiben, und dass man weniger spricht. Im Kursraum lernt er Leute kennen, und sie üben zusammen Gespräche, zum Beispiel beim Einkaufen. {{Seiner Erfahrung nach}} lernt er ohne Kontakt zu anderen nicht gut sprechen.',
      'In my text Omar learns in a course on site. He says that online it is hard to stay concentrated and that you speak less. In the classroom he meets people and they practise conversations together, for example when shopping. In his experience he does not learn to speak well without contact with others.'),
  dlg=[('A', '{{Beide Möglichkeiten haben Vorteile.}} Ich lerne selbst in einem Kurs vor Ort. {{Warum hast du dich dafür entschieden?}}', 'Both options have advantages. I myself learn in a course on site. Why did you decide for that?'),
       ('B', 'Ich wollte unbedingt sprechen üben. Im Kurs sitzen wir in Gruppen, und die Lehrerin korrigiert sofort. {{Ich bin überzeugt davon, dass}} man Sprechen nur mit Menschen lernt.', 'I really wanted to practise speaking. In the course we sit in groups and the teacher corrects right away. I am convinced that you only learn speaking with people.'),
       ('A', '{{Da gebe ich dir recht.}} {{Allerdings}} ist ein Online-Kurs günstiger, und ich kenne Leute, die nach der Arbeit keine Kraft für eine lange Fahrt haben.', 'I agree with you there. However an online course is cheaper and I know people who have no energy for a long trip after work.'),
       ('B', '{{Das stimmt.}} {{Ein Vorteil ist, dass}} man Videos wiederholen kann. {{Ich denke, man kann beides kombinieren:}} online Wortschatz üben und im Kurs sprechen.', 'That is true. An advantage is that you can repeat videos. I think you can combine both: practise vocabulary online and speak in the course.'),
       ('A', '{{Das ist eine gute Idee!}} {{Hast du schon mal eine App ausprobiert?}}', 'That is a good idea! Have you ever tried an app?'),
       ('B', 'Ja, für Vokabeln. Das hilft mir jeden Tag zehn Minuten.', 'Yes, for vocabulary. It helps me ten minutes every day.')]),
]

# ---------------- TEIL 3
T3_FLOW = [
 ('1', 'Situation klären', 'Clarify', 'Was wird geplant? Für wen? Welche Punkte stehen auf dem Blatt?'),
 ('2', 'Vorschlag machen', 'Suggest', 'Zu jedem Stichpunkt einen Vorschlag. Dann fragen: Was hältst du davon?'),
 ('3', 'Reagieren', 'React', 'Zustimmen und weiterführen, oder Gegenvorschlag machen. Immer auf den Partner eingehen.'),
 ('4', 'Aufgaben verteilen', 'Divide tasks', 'Wer kauft ein? Wer fragt nach der Erlaubnis? Wer schreibt den anderen?'),
 ('5', 'Termin und Ort', 'Time and place', 'Wann? Wo treffen wir uns? Um wie viel Uhr?'),
 ('6', 'Abschluss', 'Closing', 'Kurz zusammenfassen: Dann machen wir es so: …'),
]
T3_NEW_BANKS = [
 ('Gegenvorschlag machen', 'Counter-suggestion', [('{{Vielleicht wäre es besser, wenn wir}} …', 'Maybe it would be better if we …'), ('{{Wir könnten doch lieber}} …', 'We could rather …'), ('{{Ich denke, wir sollten lieber}} …', 'I think we should rather …'), ('{{Das klingt schon ganz gut, aber}} … {{Wie wäre es stattdessen mit}} …?', 'That sounds quite good, but … How about … instead?')]),
 ('Termin und Treffpunkt vereinbaren', 'Time and place', [('{{Wann hast du Zeit?}} · {{Wann passt es dir?}}', 'When do you have time? When does it suit you?'), ('{{Können wir uns am}} [[Tag]] {{um}} [[Uhrzeit]] {{treffen?}}', 'Can we meet on … at …?'), ('{{Das passt mir gut.}} · {{Das geht bei mir.}}', 'That suits me. That works for me.'), ('{{Da habe ich leider einen Termin.}} {{Ich habe erst ab}} [[Uhrzeit]] {{Zeit.}}', 'Unfortunately I have an appointment then. I only have time from …'), ('{{Wo treffen wir uns?}} · {{Am besten vor dem Eingang / am Bahnhof.}}', 'Where do we meet? Best in front of the entrance / at the station.')]),
 ('Bei Nervosität: einfache Wendungen', 'When nervous: simple phrases', [('{{Ich schlage vor, dass wir}} …', 'I suggest that we …'), ('{{Gute Idee!}} · {{Einverstanden.}}', 'Good idea! Agreed.'), ('{{Was meinst du?}}', 'What do you think?')]),
]
T3_TERMIN = [
 [('A', '{{Können wir uns morgen Mittag treffen?}}', 'Can we meet tomorrow at noon?'), ('B', '{{Da habe ich leider einen Termin.}} {{Ich habe erst ab 17 Uhr Zeit.}} {{Passt dir das?}}', 'Unfortunately I have an appointment then. I only have time from 5 pm. Does that suit you?'), ('A', 'Das ist mir ein bisschen spät. {{Wie wäre es mit}} Samstagvormittag?', 'That is a bit late for me. How about Saturday morning?'), ('B', '{{Ja, das passt mir gut.}} {{Wo treffen wir uns?}}', 'Yes, that suits me. Where do we meet?')],
 [('A', 'Das Konzert beginnt um 18.30 Uhr. {{Schaffst du das?}}', 'The concert starts at 6.30 pm. Will you make it?'), ('B', '{{Ja, ich fahre gleich nach der Arbeit hin.}} {{Dann bin ich pünktlich.}}', 'Yes, I will go straight after work. Then I will be on time.'), ('A', '{{Dann treffen wir uns um 18 Uhr vor dem Eingang.}}', 'Then we meet at 6 pm in front of the entrance.'), ('B', '{{Einverstanden.}} {{Bis dann!}}', 'Agreed. See you then!')],
]
