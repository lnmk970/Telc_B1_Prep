# -*- coding: utf-8 -*-
"""Teil 3: skeleton cards for the remaining situations + universal phrases.
S(title de, en, [4 bullets de], plan de, plan en, ideas)"""

def S(de, en, pts, plan_de, plan_en):
    return (de, en, pts, plan_de, plan_en)

T3S = [
 S('Lesenacht für Kinder', 'Reading night for children', ['Welche Bücher?', 'Wo und wann?', 'Essen und Trinken', 'Wer passt auf?'], 'Freitag 18 Uhr, Bibliothek. Manoj: Bücher. Partner: Snacks.', 'Friday 6 pm, library. Manoj: books. Partner: snacks.'),
 S('Schwimmausflug zum Badesee mit Kindern', 'Swimming trip to a lake with children', ['Wann und wohin?', 'Anreise', 'Essen und Trinken', 'Sicherheit'], 'Sonntag 10 Uhr, Badesee. Manoj: Fahrt. Partner: Picknick.', 'Sunday 10 am, lake. Manoj: transport. Partner: picnic.'),
 S('50. Geburtstag eines Kollegen', 'A colleague\'s 50th birthday', ['Geschenk', 'Wo feiern?', 'Wer kommt?', 'Essen und Musik'], 'Freitag 18 Uhr im Büro. Manoj: Geschenk. Partner: Torte.', 'Friday 6 pm in the office. Manoj: gift. Partner: cake.'),
 S('Im Sommer einen Sprachkurs besuchen', 'Attending a language course in summer', ['Welcher Kurs?', 'Wann und wo?', 'Kosten', 'Unterkunft'], 'Juli, vier Wochen. Manoj: Anmeldung. Partner: Wohnung.', 'July, four weeks. Manoj: registration. Partner: flat.'),
 S('Ausflug in den Zoo', 'Trip to the zoo', ['Wann gehen?', 'Anreise', 'Tickets', 'Essen'], 'Samstag 10 Uhr, Zoo. Manoj: Tickets. Partner: Picknick.', 'Saturday 10 am, zoo. Manoj: tickets. Partner: picnic.'),
 S('Kindergarten verschönern', 'Beautifying a kindergarten', ['Was machen?', 'Material', 'Wer hilft?', 'Wann?'], 'Samstag 9 Uhr. Manoj: Farben. Partner: Eltern fragen.', 'Saturday 9 am. Manoj: paint. Partner: ask parents.'),
 S('Gruppenreise nach Berlin retten', 'Saving a group trip to Berlin', ['Was ist schiefgelaufen?', 'Neue Lösung', 'Kosten', 'Informieren'], 'Neuer Zug um 14 Uhr. Manoj: Tickets. Partner: Gruppe informieren.', 'New train at 2 pm. Manoj: tickets. Partner: inform group.'),
 S('Ferienspiele im Viertel', 'Holiday activities in the neighbourhood', ['Welche Spiele?', 'Ort', 'Material', 'Betreuer'], 'Woche 1, 14–17 Uhr. Manoj: Material. Partner: Plakate.', 'Week 1, 2–5 pm. Manoj: material. Partner: posters.'),
 S('Ein Musikinstrument lernen', 'Learning a musical instrument', ['Welches Instrument?', 'Unterricht', 'Kosten', 'Üben'], 'Dienstag 18 Uhr. Manoj: Kurs. Partner: Instrument.', 'Tuesday 6 pm. Manoj: course. Partner: instrument.'),
 S('Abschiedstreffen nach dem Urlaub', 'Farewell meeting after holiday', ['Wo?', 'Wann?', 'Essen', 'Fotos'], 'Sonntag 16 Uhr, Park. Manoj: Fotos. Partner: Kuchen.', 'Sunday 4 pm, park. Manoj: photos. Partner: cake.'),
 S('Einer Nachbarin beim Pflanzen helfen', 'Helping a neighbour plant on the balcony', ['Welche Pflanzen?', 'Einkauf', 'Wann?', 'Danach'], 'Samstag 11 Uhr. Manoj: Erde. Partner: Blumen.', 'Saturday 11 am. Manoj: soil. Partner: flowers.'),
 S('Reise nach einem Gewinn planen', 'Planning a trip after winning a prize', ['Wohin?', 'Wie lange?', 'Hotel', 'Programm'], 'Drei Tage, Wien. Manoj: Zug. Partner: Hotel.', 'Three days, Vienna. Manoj: train. Partner: hotel.'),
 S('Firmen-Olympiade', 'Company Olympics', ['Welche Spiele?', 'Teams', 'Preise', 'Ort'], 'Freitag 14 Uhr. Manoj: Teams. Partner: Preise.', 'Friday 2 pm. Manoj: teams. Partner: prizes.'),
 S('Straßenfest mit den Nachbarn', 'Street party with neighbours', ['Wo?', 'Essen und Trinken', 'Musik', 'Genehmigung und Aufräumen'], 'Samstag 14 Uhr. Manoj: Musik. Partner: Tische.', 'Saturday 2 pm. Manoj: music. Partner: tables.'),
 S('Gesundes Frühstück in der Schule', 'Healthy breakfast at school', ['Was gibt es?', 'Einkauf', 'Wer kocht?', 'Eltern informieren'], 'Dienstag 8 Uhr. Manoj: Einkauf. Partner: Eltern.', 'Tuesday 8 am. Manoj: shopping. Partner: parents.'),
 S('Umweltprojekt mit Kindern', 'Environmental project with children', ['Welche Aktion?', 'Material', 'Ort', 'Zeit'], 'Samstag 10 Uhr, Park. Manoj: Müllsäcke. Partner: Einladung.', 'Saturday 10 am, park. Manoj: bin bags. Partner: invitation.'),
 S('Infostand beim Stadtfest', 'Information stand at the city festival', ['Thema', 'Material', 'Wer steht wann?', 'Aktionen'], 'Samstag 11–17 Uhr. Manoj: Poster. Partner: Flyer.', 'Saturday 11 am–5 pm. Manoj: posters. Partner: flyers.'),
 S('Reise ans Meer mit dem Sprachkurs', 'Trip to the sea with the language course', ['Wohin?', 'Anreise', 'Kosten', 'Programm'], 'Samstag 7 Uhr, Bus. Manoj: Tickets. Partner: Programm.', 'Saturday 7 am, bus. Manoj: tickets. Partner: programme.'),
 S('Vortrag über Fremdsprachenlernen', 'Talk about learning foreign languages', ['Thema', 'Wer spricht?', 'Raum', 'Einladung'], 'Mittwoch 18 Uhr. Manoj: Folien. Partner: Raum.', 'Wednesday 6 pm. Manoj: slides. Partner: room.'),
 S('Spielemesse im Kulturzentrum', 'Games fair at the cultural centre', ['Welche Spiele?', 'Aufbau', 'Werbung', 'Aufgaben'], 'Samstag 12 Uhr. Manoj: Aufbau. Partner: Werbung.', 'Saturday 12 pm. Manoj: setup. Partner: advertising.'),
 S('Deutschland-Abend mit dem Kurs', 'Germany evening with the course', ['Programm', 'Essen', 'Musik', 'Einladung'], 'Freitag 19 Uhr. Manoj: Musik. Partner: Essen.', 'Friday 7 pm. Manoj: music. Partner: food.'),
 S('Abschlussfest für den Sprachkurs', 'Farewell party for the language course', ['Wo?', 'Essen', 'Programm', 'Dankeschön für die Lehrerin'], 'Freitag 18 Uhr. Manoj: Geschenk. Partner: Essen.', 'Friday 6 pm. Manoj: gift. Partner: food.'),
 S('Kursraum gestalten', 'Decorating the classroom', ['Ideen', 'Material', 'Wer macht was?', 'Wann?'], 'Montag nach dem Unterricht. Manoj: Poster. Partner: Pflanzen.', 'Monday after class. Manoj: posters. Partner: plants.'),
 S('Austauschprogramm mit deutschen Schülern', 'Exchange programme with German pupils', ['Programm', 'Unterkunft', 'Ausflüge', 'Kosten'], 'Eine Woche im Mai. Manoj: Ausflug. Partner: Unterkunft.', 'One week in May. Manoj: excursion. Partner: accommodation.'),
 S('Spendenaktion für arme Familien', 'Fundraiser for poor families', ['Welche Aktion?', 'Wo?', 'Werbung', 'Geld sammeln'], 'Samstag, Fußgängerzone. Manoj: Plakat. Partner: Kuchen.', 'Saturday, pedestrian zone. Manoj: poster. Partner: cakes.'),
 S('Klassenreise ins Ausland', 'Class trip abroad', ['Ziel', 'Anreise', 'Unterkunft', 'Kosten'], 'Drei Tage, Zürich. Manoj: Zug. Partner: Hostel.', 'Three days, Zurich. Manoj: train. Partner: hostel.'),
 S('Zusammen kochen', 'Cooking together', ['Rezept', 'Einkauf', 'Wer kocht was?', 'Wann?'], 'Samstag 18 Uhr bei mir. Manoj: Einkauf. Partner: Nachtisch.', 'Saturday 6 pm at my place. Manoj: shopping. Partner: dessert.'),
 S('Einer Freundin mit neuem Baby helfen', 'Helping a friend with a new baby', ['Was braucht sie?', 'Besuch', 'Essen', 'Geschenk'], 'Sonntag 15 Uhr. Manoj: Einkauf. Partner: Essen.', 'Sunday 3 pm. Manoj: shopping. Partner: food.'),
 S('Freund im Krankenhaus besuchen', 'Visiting a friend in hospital', ['Besuchszeit', 'Geschenk', 'Anreise', 'Wer geht mit?'], 'Mittwoch 17 Uhr. Manoj: Blumen. Partner: Fahrt.', 'Wednesday 5 pm. Manoj: flowers. Partner: ride.'),
 S('Blutspende-Veranstaltung', 'Blood donation event', ['Ort', 'Werbung', 'Helfer', 'Verpflegung'], 'Dienstag 9–15 Uhr. Manoj: Plakat. Partner: Snacks.', 'Tuesday 9 am–3 pm. Manoj: poster. Partner: snacks.'),
 S('Stadtführung für deutsche Studenten', 'City tour for German students', ['Welche Orte?', 'Wer führt?', 'Zeit', 'Essen'], 'Samstag 11 Uhr. Manoj: Route. Partner: Café.', 'Saturday 11 am. Manoj: route. Partner: café.'),
 S('Wohnzimmer gemeinsam renovieren', 'Renovating the living room together', ['Farben', 'Material', 'Wer macht was?', 'Wann?'], 'Wochenende. Manoj: Farben. Partner: Werkzeug.', 'Weekend. Manoj: paint. Partner: tools.'),
 S('Gesundheitstag', 'Health day', ['Programm', 'Essen', 'Sport', 'Werbung'], 'Mittwoch 10 Uhr. Manoj: Sport. Partner: Obst.', 'Wednesday 10 am. Manoj: sport. Partner: fruit.'),
 S('Gemeinsames Abendessen in der Familie', 'Family dinner', ['Wann?', 'Menü', 'Einkauf', 'Wer kommt?'], 'Sonntag 18 Uhr. Manoj: Kochen. Partner: Einkauf.', 'Sunday 6 pm. Manoj: cooking. Partner: shopping.'),
 S('Hochzeitsfeier für Freunde', 'Wedding for friends', ['Ort', 'Geschenk', 'Essen', 'Programm'], 'Samstag 14 Uhr. Manoj: Geschenk. Partner: Musik.', 'Saturday 2 pm. Manoj: gift. Partner: music.'),
 S('90. Geburtstag der Großmutter im Garten', 'Grandmother\'s 90th birthday in the garden', ['Gäste', 'Essen', 'Dekoration', 'Überraschung'], 'Sonntag 14 Uhr. Manoj: Fotos. Partner: Torte.', 'Sunday 2 pm. Manoj: photos. Partner: cake.'),
 S('Computerkurs: Fotos bearbeiten', 'Computer course: photo editing', ['Kurs', 'Termin', 'Kosten', 'Laptop'], 'Montag 18 Uhr. Manoj: Anmeldung. Partner: Laptop.', 'Monday 6 pm. Manoj: registration. Partner: laptop.'),
 S('Präsentation über die Heimatstadt', 'Presentation about the home town', ['Was zeigen?', 'Bilder', 'Essen aus der Heimat', 'Zeit'], 'Donnerstag im Kurs. Manoj: Folien. Partner: Essen.', 'Thursday in class. Manoj: slides. Partner: food.'),
 S('Tanzkurs', 'Dance course', ['Welcher Tanz?', 'Zeit', 'Kosten', 'Kleidung'], 'Freitag 19 Uhr. Manoj: Anmeldung. Partner: Schuhe.', 'Friday 7 pm. Manoj: registration. Partner: shoes.'),
 S('Firmenfeier im kleinen Unternehmen', 'Company party in a small firm', ['Ort', 'Essen', 'Programm', 'Kosten'], 'Freitag 17 Uhr. Manoj: Essen. Partner: Musik.', 'Friday 5 pm. Manoj: food. Partner: music.'),
 S('Begrüßungsabend für eine Freundin', 'Welcome evening for a friend', ['Wo?', 'Wer kommt?', 'Essen', 'Geschenk'], 'Samstag 19 Uhr. Manoj: Essen. Partner: Einladung.', 'Saturday 7 pm. Manoj: food. Partner: invitation.'),
 S('Kaffee und Kuchen für die Kursgruppe', 'Coffee and cake for the course group', ['Wann?', 'Was backen?', 'Wo?', 'Wer bringt was?'], 'Mittwoch nach dem Kurs. Manoj: Kaffee. Partner: Kuchen.', 'Wednesday after class. Manoj: coffee. Partner: cake.'),
 S('Nachbarin beim Familientreffen helfen', 'Helping a neighbour with a family gathering', ['Wie viele Gäste?', 'Essen', 'Tische', 'Aufräumen'], 'Sonntag 12 Uhr. Manoj: Tische. Partner: Essen.', 'Sunday 12 pm. Manoj: tables. Partner: food.'),
 S('Fernsehabend für gemeinsame Freunde', 'TV evening for friends', ['Welcher Film?', 'Wo?', 'Snacks', 'Zeit'], 'Freitag 20 Uhr. Manoj: Film. Partner: Snacks.', 'Friday 8 pm. Manoj: film. Partner: snacks.'),
 S('Menschen in schweren Zeiten helfen', 'Helping people in hard times', ['Wem helfen?', 'Wie helfen?', 'Wann?', 'Material'], 'Samstag 10 Uhr. Manoj: Kleidung sammeln. Partner: Transport.', 'Saturday 10 am. Manoj: collect clothes. Partner: transport.'),
]

T3_STEPS = [
 ('1. Vorschlagen', 'Propose', 'Start with a greeting + the situation + a first idea.', ['{{Hallo! Wir wollen ja … Hast du eine Idee, wie/wo/wann …?}}', '{{Ich habe eine Idee: Wie wäre es mit …?}}', '{{Ich schlage vor, dass wir …}}', '{{Wir könnten … machen.}}']),
 ('2. Reagieren', 'React', 'Never just say “nein”. Say “yes, but” and give a better idea.', ['{{Das ist eine gute Idee.}}', '{{Einverstanden.}} / {{Das passt (gut).}}', '{{Ja, aber ich denke, dass …}}', '{{Das finde ich nicht so gut, weil … Wie wäre es stattdessen mit …?}}']),
 ('3. Aufgaben teilen', 'Share tasks', 'Each point of the card needs an answer. Share who does what.', ['{{Ich kann … und du …}}', '{{Ich kümmere mich um …, wenn du … übernimmst.}}', '{{Kannst du … besorgen/organisieren?}}', '{{Passt das für dich?}} / {{Ist das okay für dich?}}']),
 ('4. Nachfragen', 'Ask the partner', 'Show you listen: ask about the partner\'s opinion at least twice.', ['{{Was meinst du?}}', '{{Wie siehst du das?}}', '{{Und wie ist das bei dir?}}', '{{Hast du noch eine Idee?}}']),
 ('5. Abschluss', 'Closing', 'Repeat the plan: When? Where? Who does what?', ['{{Also, wir treffen uns am … um … Uhr in/bei …}}', '{{Dann ist alles klar:}} …', '{{Zusammengefasst:}} …', '{{Gut, dann machen wir es so. Bis dann!}}']),
]

T3_TIME = [
 ('Zeit', 'Time', ['{{Wie wäre es um … Uhr?}}', '{{Passt es dir am … ?}}', '{{Ich habe am … leider keine Zeit.}}', '{{Dann treffen wir uns um …}}']),
 ('Ort', 'Place', ['{{Wo treffen wir uns?}}', '{{Am besten am Bahnhof / vor dem Eingang.}}', '{{Ich kenne ein gutes Café in der Nähe.}}']),
 ('Geld und Kosten', 'Money and costs', ['{{Was kostet das?}}', '{{Das ist ein bisschen teuer.}}', '{{Wir teilen die Kosten.}}', '{{Ich lege das Geld vor.}}']),
 ('Ablehnen, höflich', 'Politely decline', ['{{Das ist leider nicht möglich, weil …}}', '{{Ich würde lieber … machen.}}', '{{Das passt mir nicht so gut. Geht auch …?}}']),
 ('Verständnis zeigen', 'Show understanding', ['{{Das kann ich gut verstehen.}}', '{{Du hast recht.}}', '{{Da hast du einen Punkt.}}']),
 ('Nachfragen, wenn man nicht versteht', 'Asking when you do not understand', ['{{Kannst du das bitte wiederholen?}}', '{{Wie meinst du das?}}', '{{Entschuldigung, ich habe das nicht verstanden.}}']),
]

T3_TIPS = [
 'Both candidates get the same card. You have about 6 minutes together. Stay in the plan, do not tell a story.',
 'Cover every point on the card (usually 3 to 4). Mention each one at least once.',
 'Talk to your partner, not to the examiner: use "du".',
 'Do not accept the first idea silently and do not argue. Answer "yes + small change" and ask "Was meinst du?".',
 'Finish with a clear summary: when, where, who does what.',
 'If you do not know a word, describe it: "das Ding, mit dem man …" and move on.',
]
