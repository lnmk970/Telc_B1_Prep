# -*- coding: utf-8 -*-
"""Second set of additions so that every example e-mail has more than 130 words.
id: [(paragraph_index, de_addition, en_addition), ...]  appended to the end of that paragraph (after extras.X).
{{...}} = reusable phrase (phrases that appear in the templates above are highlighted automatically)."""
X2 = {
# ---------------- formal (Sie) ----------------
'f-besuch': [
 (0, ' {{Außerdem möchte ich erwähnen, dass}} mir die Gespräche mit Ihrer Familie damals sehr geholfen haben, mein Deutsch zu verbessern.', ' I also want to mention that the conversations with your family helped me a lot to improve my German back then.'),
 (3, ' {{Könnten Sie mir bitte mitteilen,}} ob ich etwas für das Abendessen mitbringen soll, zum Beispiel einen Nachtisch?', ' Could you please tell me whether I should bring something for dinner, for example a dessert?')],
'f-hochzeit': [
 (0, ' Ich wünsche Ihnen beiden einen wunderschönen Tag und viel Glück für die gemeinsame Zukunft.', ' I wish you both a wonderful day and a lot of luck for your future together.'),
 (2, ' {{Außerdem möchte ich gerne wissen,}} ob es ein Programm gibt, damit ich vielleicht eine kleine Rede oder ein Lied vorbereiten kann.', ' I would also like to know whether there is a programme, so that I can perhaps prepare a short speech or a song.'),
 (3, ' Ich werde ein Zimmer im Hotel neben dem Standesamt reservieren, damit ich nach der Feier nicht weit gehen muss.', ' I will book a room in the hotel next to the registry office so that I do not have to go far after the party.')],
'f-job': [
 (0, ' Sie haben damals bei dem Gespräch mit der Firma ein gutes Wort für mich eingelegt, und das werde ich nie vergessen.', ' At that time you put in a good word for me in the conversation with the company, and I will never forget that.'),
 (1, ' {{Darüber hinaus}} habe ich schon an einer Schulung für das neue Computerprogramm teilgenommen.', ' In addition I have already taken part in a training course for the new computer programme.'),
 (2, ' Mein Chef hat mir außerdem gesagt, dass ich nach der Probezeit an größeren Projekten mitarbeiten darf.', ' My boss also told me that after the probation period I may work on larger projects.')],
'f-umzug': [
 (0, ' {{Leider muss ich Ihnen mitteilen, dass}} ich die Wohnung nicht länger behalten kann, obwohl sie mir sehr gut gefallen hat.', ' Unfortunately I must tell you that I cannot keep the flat any longer although I liked it very much.'),
 (2, ' Ich werde die Wohnung gründlich putzen und alle Schlüssel bei der Übergabe an Sie zurückgeben.', ' I will clean the flat thoroughly and return all keys to you at the handover.'),
 (3, ' {{Bitte geben Sie mir bis zum}} 20. Juni Bescheid, ob der Termin passt. {{Ich hoffe auf eine baldige Antwort.}}', ' Please let me know by 20 June whether the date suits you. I hope for a prompt reply.')],
'f-deutschlernen': [
 (0, ' {{Außerdem möchte ich erwähnen, dass}} ich schon seit einem Jahr Deutsch lerne, aber bisher nur mit einem Buch und mit Videos.', ' I also want to mention that I have been learning German for a year, but so far only with a book and with videos.'),
 (1, ' Besonders das Schreiben fällt mir schwer, und ich würde gern mehr mit Muttersprachlern üben.', ' Writing in particular is difficult for me, and I would like to practise more with native speakers.'),
 (3, ' {{Ich hoffe auf eine baldige Antwort.}}', ' I hope for a prompt reply.')],
'f-rat': [
 (0, ' Mir ging es vor einem Jahr genauso, deshalb weiß ich, wie anstrengend so eine Zeit sein kann.', ' The same happened to me a year ago, so I know how exhausting such a time can be.'),
 (2, ' Vielleicht können Sie auch am Wochenende ein paar Stunden nichts für die Arbeit tun und Ihr Handy ausschalten.', ' Maybe you can also do nothing for work for a few hours at the weekend and switch off your phone.'),
 (3, ' Wir können auch in der Mittagspause zusammen essen gehen. Das wird Ihnen guttun!', ' We can also go for lunch together during the break. That will do you good!')],
'f-hotel': [
 (0, ' Wir reisen mit dem Zug an und kommen voraussichtlich am 5. August gegen 15 Uhr bei Ihnen an.', ' We are travelling by train and expect to arrive at your hotel on 5 August at about 3 pm.'),
 (1, ' {{Außerdem möchte ich gerne wissen,}} ob das Zimmer eine Klimaanlage hat, da wir im Sommer nur schlecht bei Hitze schlafen.', ' I would also like to know whether the room has air conditioning, because we sleep badly in the heat in summer.'),
 (3, ' {{Bitte bestätigen Sie mir}} die Reservierung schriftlich. {{Ich hoffe auf eine baldige Antwort.}}', ' Please confirm the booking to me in writing. I hope for a prompt reply.')],
'f-urlaub': [
 (0, ' Die Insel gefällt uns viel besser, als wir gedacht haben, und wir haben ein kleines Hotel direkt am Meer gefunden.', ' We like the island much more than we expected and we found a small hotel right by the sea.'),
 (1, ' Am Wochenende wollen wir noch eine Bootstour zu den Nachbarinseln machen, wenn das Wetter so schön bleibt.', ' At the weekend we still want to take a boat trip to the neighbouring islands if the weather stays so nice.'),
 (3, ' Dann erzähle ich Ihnen gern bei einer Tasse Kaffee von unserer Reise.', ' Then I will gladly tell you about our trip over a cup of coffee.')],
'f-krank': [
 (0, ' {{Der Grund dafür ist, dass}} ich seit gestern Abend Fieber habe und mich sehr schwach fühle.', ' The reason is that I have had a fever since last night and feel very weak.'),
 (1, ' Der Arzt hat mir gesagt, dass ich viel schlafen und im Bett bleiben soll.', ' The doctor told me that I should sleep a lot and stay in bed.'),
 (3, ' {{Vielen Dank für Ihr Verständnis.}} Ich melde mich am Freitagabend noch einmal bei Ihnen, damit wir die Planung für nächste Woche besprechen können.', ' Thank you for your understanding. I will contact you again on Friday evening so that we can discuss the planning for next week.')],
'f-laerm': [
 (0, ' {{Außerdem möchte ich erwähnen, dass}} ich mich mit Ihnen immer gut verstanden habe und das auch gern so behalten möchte.', ' I also want to mention that I have always got on well with you and would like to keep it that way.'),
 (1, ' An manchen Tagen höre ich die Bässe sogar durch die Decke, und dann kann ich auch nicht in Ruhe lesen oder fernsehen.', ' On some days I can even hear the bass through the ceiling and then I cannot read or watch TV in peace either.'),
 (3, ' {{Ich hoffe auf eine baldige Antwort.}}', ' I hope for a prompt reply.')],
'f-wohnung': [
 (0, ' {{Mit großem Interesse habe ich Ihre Anzeige gelesen.}} Besonders der Balkon und die ruhige Lage gefallen mir sehr gut.', ' I read your advertisement with great interest. I especially like the balcony and the quiet location.'),
 (2, ' {{Außerdem möchte ich gerne wissen,}} ab wann die Wohnung frei ist und ob Sie einen Nachweis über mein Einkommen brauchen.', ' I would also like to know from when the flat is available and whether you need proof of my income.'),
 (3, ' Gern schicke ich Ihnen vorab meine Unterlagen per E-Mail.', ' I am happy to send you my documents by e-mail beforehand.')],
'f-einladung': [
 (0, ' Wir arbeiten seit zwei Jahren zusammen, und ich würde mich freuen, Sie auch einmal außerhalb der Firma besser kennenzulernen.', ' We have worked together for two years and I would be happy to get to know you better outside the company.'),
 (1, ' Wenn Sie mit dem Bus kommen, nehmen Sie die Linie 5 bis zur Haltestelle Bahnhofstraße. Von dort sind es nur zwei Minuten zu Fuß.', ' If you come by bus, take line 5 to the stop Bahnhofstraße. From there it is only a two-minute walk.'),
 (3, ' {{Ich freue mich auf Ihre Antwort.}}', ' I look forward to your reply.')],
'f-entschuldigung': [
 (0, ' {{Aus diesem Grund}} möchte ich mich in aller Form bei Ihnen entschuldigen.', ' For this reason I would like to apologise to you formally.'),
 (1, ' Ich habe versucht, Sie von der Bahnhofshalle aus anzurufen, aber die Nummer war besetzt, und ich konnte niemanden erreichen.', ' I tried to call you from the station hall but the line was busy and I could not reach anyone.'),
 (3, ' Ich bringe alle Unterlagen vollständig mit, damit der Termin dann schnell geht. {{Ich freue mich auf Ihre Antwort.}}', ' I will bring all the documents with me so that the appointment goes quickly. I look forward to your reply.')],
'f-dank': [
 (0, ' Es war für mich keine Selbstverständlichkeit, dass Sie mir Ihre Zeit geschenkt haben, und das hat mich sehr gefreut.', ' It was not a matter of course for me that you gave me your time, and that made me very happy.'),
 (1, ' {{Darüber hinaus}} haben Sie mir noch Kaffee und Kuchen gebracht, als ich völlig erschöpft war.', ' In addition you brought me coffee and cake when I was completely exhausted.'),
 (2, ' Sobald ich alle Kisten ausgepackt habe, möchte ich Ihnen die Wohnung gern zeigen.', ' As soon as I have unpacked all the boxes I would like to show you the flat.')],
'f-bestellung': [
 (0, ' Die Bestellnummer lautet 48213, und ich habe den Betrag von 89 Euro schon bezahlt.', ' The order number is 48213 and I have already paid the amount of 89 euros.'),
 (1, ' {{Das ist sehr ärgerlich, weil}} ich das Regal für meine Bücher brauche und schon alles dafür vorbereitet hatte.', ' That is very annoying because I need the shelf for my books and had already prepared everything for it.'),
 (2, ' {{Falls das nicht möglich ist,}} möchte ich den Kaufpreis vollständig zurückbekommen.', ' If that is not possible I would like to get the full purchase price back.')],
'f-lieferung': [
 (0, ' Ich habe die Bestätigung per E-Mail bekommen und kann sie Ihnen gern weiterleiten.', ' I received the confirmation by e-mail and can gladly forward it to you.'),
 (1, ' {{Das ist ein Problem für mich, weil}} ich im Moment kein anderes Verkehrsmittel habe und jeden Tag zwei Stunden mit dem Bus fahren muss.', ' That is a problem for me because I do not have any other means of transport at the moment and have to take the bus for two hours every day.'),
 (2, ' {{Außerdem möchte ich gerne wissen,}} ob die Lieferung trotz der Verspätung noch kostenlos ist.', ' I would also like to know whether the delivery is still free despite the delay.')],
'f-hotelbeschw': [
 (0, ' Das Zimmer hatte ich über Ihre Internetseite gebucht, und die Bilder dort haben ganz anders ausgesehen.', ' I had booked the room via your website and the pictures there looked very different.'),
 (2, ' Der Mann am Empfang war zwar freundlich, aber er konnte mir nicht helfen und hat nur gesagt, dass er den Chef informiert.', ' The man at the reception was friendly but he could not help me and only said that he would inform the manager.'),
 (3, ' {{Ich möchte Sie bitten,}} die Beschwerde an die zuständige Person weiterzugeben.', ' I would like to ask you to pass the complaint on to the person in charge.')],
'f-restaurantbeschw': [
 (0, ' Ich war schon einige Male bei Ihnen und war bisher immer zufrieden, deshalb hat mich dieser Abend besonders enttäuscht.', ' I have been to your restaurant several times and was always satisfied so far, which is why this evening disappointed me particularly.'),
 (1, ' Meine Freunde haben außerdem eine Suppe bestellt, die kalt und viel zu salzig war.', ' My friends had also ordered a soup that was cold and much too salty.'),
 (3, ' {{Der Grund dafür ist, dass}} wir für diesen Abend viel Geld bezahlt haben und eine bessere Leistung erwartet haben.', ' The reason is that we paid a lot of money for this evening and expected better service.')],
'f-rechnung': [
 (0, ' Die Kundennummer lautet 4471-203, und die Rechnungsnummer steht oben rechts auf dem Brief.', ' The customer number is 4471-203 and the invoice number is at the top right of the letter.'),
 (2, ' {{Falls das nicht möglich ist,}} möchte ich mit einem Mitarbeiter persönlich sprechen, damit wir den Zählerstand gemeinsam überprüfen können.', ' If that is not possible I would like to speak to an employee in person so that we can check the meter reading together.'),
 (3, ' {{Ich hoffe auf eine baldige Antwort.}}', ' I hope for a prompt reply.')],
'f-restaurant': [
 (0, ' Wir sind eine Gruppe von Kollegen und Freunden, und wir waren schon einmal bei Ihnen. Das Essen hat uns damals sehr gut geschmeckt.', ' We are a group of colleagues and friends and we have been to your restaurant before. We liked the food very much back then.'),
 (1, ' Es wäre schön, wenn wir um 19 Uhr schon alle sitzen könnten, weil das Essen um 19:30 Uhr anfangen soll.', ' It would be nice if we were all seated at 7 pm because the meal is supposed to start at 7:30 pm.'),
 (2, ' Außerdem möchten wir einen kleinen Geburtstagskuchen mitbringen. Ist das bei Ihnen erlaubt?', ' We would also like to bring a small birthday cake. Is that allowed at your restaurant?')],
'f-anmeldung': [
 (0, ' Meine Frau und ich wohnen seit einem Jahr in Aachen und suchen ein Hobby, bei dem wir neue Leute kennenlernen können.', ' My wife and I have lived in Aachen for a year and are looking for a hobby where we can meet new people.'),
 (1, ' {{Außerdem möchte ich erwähnen, dass}} wir beide gern abends Sport machen und sehr pünktlich sind.', ' I also want to mention that we both like doing sports in the evening and are very punctual.'),
 (3, ' {{Bitte bestätigen Sie mir}} den Beginn des Kurses schriftlich.', ' Please confirm the start of the course to me in writing.')],
'f-buergeramt': [
 (0, ' Die Wohnung gehört meinem Vermieter, Herrn Schneider, und ich habe einen unbefristeten Mietvertrag.', ' The flat belongs to my landlord, Mr Schneider, and I have a permanent tenancy agreement.'),
 (1, ' {{Außerdem möchte ich gerne wissen,}} ob ich auch eine Kopie von meinem Arbeitsvertrag mitbringen muss.', ' I would also like to know whether I also have to bring a copy of my employment contract.'),
 (3, ' {{Ich hoffe auf eine baldige Antwort.}}', ' I hope for a prompt reply.')],
'f-reisebuero': [
 (0, ' Wir reisen sehr gern mit dem Zug und möchten auf dem Weg nach Prag in Dresden einen Tag Pause machen.', ' We like travelling by train very much and would like to take a day’s break in Dresden on the way to Prague.'),
 (1, ' Wir mögen alte Gebäude und Museen, deshalb wäre ein Hotel mit Blick auf die Altstadt ideal.', ' We like old buildings and museums, so a hotel with a view of the old town would be ideal.'),
 (3, ' {{Bitte schicken Sie mir}} das Angebot per E-Mail, und nennen Sie mir bitte auch die Stornobedingungen.', ' Please send me the offer by e-mail and please also tell me the cancellation terms.')],
'f-arzt': [
 (0, ' Ich bin seit einem Jahr Patient bei Ihnen, und die Untersuchung ist wichtig für meine Behandlung.', ' I have been a patient with you for a year and the examination is important for my treatment.'),
 (1, ' Ich muss für meine Firma nach München fahren und bin den ganzen Tag nicht erreichbar.', ' I have to go to Munich for my company and cannot be reached all day.'),
 (2, ' Wenn Sie einen Termin am Vormittag haben, könnte ich auch nach der Arbeit anrufen und Ihnen Bescheid sagen.', ' If you have an appointment in the morning I could also call after work and let you know.')],
'f-schule': [
 (0, ' Die Eltern sind im Moment auf einer Dienstreise im Ausland und haben mich gebeten, Ihnen zu schreiben.', ' The parents are currently on a business trip abroad and asked me to write to you.'),
 (1, ' Wir hoffen, dass sie am Montag wieder gesund ist und am Unterricht teilnehmen kann.', ' We hope that she will be well again on Monday and can take part in lessons.'),
 (2, ' {{Darüber hinaus}} möchte ich fragen, ob in dieser Woche eine Klassenarbeit geplant ist, damit Lea sie nachholen kann.', ' In addition I would like to ask whether a test is planned this week so that Lea can make it up.')],
'f-weiterbildung': [
 (0, ' Durch den Kurs möchte ich meine Chancen im Beruf verbessern und in einigen Jahren in der Datenanalyse arbeiten.', ' Through the course I want to improve my chances in my career and to work in data analysis in a few years.'),
 (1, ' {{Außerdem möchte ich gerne wissen,}} ob es Videos zum Nachschauen gibt, falls ich einen Termin nicht live sehen kann.', ' I would also like to know whether there are videos to watch later in case I cannot see a session live.'),
 (3, ' {{Ich hoffe auf eine baldige Antwort.}}', ' I hope for a prompt reply.')],
'f-nachbarin': [
 (0, ' Wir kennen uns noch nicht lange, aber ich habe das Gefühl, dass ich mich auf Sie verlassen kann.', ' We have not known each other for long but I have the feeling that I can rely on you.'),
 (1, ' Die Pflanzen im Wohnzimmer brauchen etwa einen Liter Wasser, die auf dem Balkon etwas mehr.', ' The plants in the living room need about a litre of water, the ones on the balcony a little more.'),
 (3, ' Wenn Sie in dieser Zeit selbst verreisen, sagen Sie mir bitte rechtzeitig Bescheid, dann frage ich jemand anderen.', ' If you are travelling yourself during that time, please let me know in good time, and I will ask someone else.')],
'f-verspaetung': [
 (0, ' Ich habe schon bei der Bahn angerufen, aber man konnte mir nicht sagen, wann der Zug wieder fährt.', ' I already called the railway company but they could not tell me when the train would run again.'),
 (1, ' {{Aus diesem Grund}} habe ich mich entschlossen, den Zug um 9:42 Uhr zu nehmen, der als Nächster abfährt.', ' For this reason I have decided to take the 9:42 train, which leaves next.'),
 (3, ' {{Vielen Dank für Ihr Verständnis.}}', ' Thank you for your understanding.')],
'f-pruefung': [
 (0, ' Die Prüfung ist für mich sehr wichtig, weil ich das Zertifikat für meine Arbeit in Deutschland brauche.', ' The exam is very important to me because I need the certificate for my job in Germany.'),
 (1, ' Beim Schreiben kann ich die Zeit nicht gut einteilen und habe oft zu wenig Zeit für den Schluss.', ' When writing I cannot manage my time well and often have too little time for the ending.'),
 (3, ' Ihre Tipps haben mir schon im Kurs sehr geholfen. {{Vielen Dank im Voraus für Ihre Hilfe.}}', ' Your tips have already helped me a lot in class. Thank you in advance for your help.')],

# ---------------- informal (du) ----------------
'i-besuch': [
 (0, ' Ich denke oft an unser letztes Wochenende in Hamburg und an den tollen Abend am Hafen.', ' I often think of our last weekend in Hamburg and the great evening at the harbour.'),
 (1, ' {{Außerdem}} kann ich dir etwas aus Aachen mitbringen, zum Beispiel Printen, die du bestimmt noch nicht kennst.', ' Also I can bring you something from Aachen, for example Printen, which you surely do not know yet.')],
'i-hochzeit': [
 (0, ' Ich freue mich so für euch, und ich bin sicher, dass es ein wunderschönes Fest wird.', ' I am so happy for you and I am sure it will be a beautiful party.'),
 (2, ' {{Ich möchte dich noch fragen,}} ob ich bei der Vorbereitung helfen kann. Ich könnte zum Beispiel Fotos machen oder beim Aufbau helfen.', ' I still wanted to ask you whether I can help with the preparation. I could for example take photos or help with setting up.')],
'i-job': [
 (0, ' Ich bin so froh, denn die Suche war ziemlich lang, und ich war schon ein bisschen mutlos.', ' I am so happy because the search was quite long and I had already become a bit discouraged.'),
 (1, ' {{Übrigens,}} ich fange schon am 1. April an und habe also nur noch drei Wochen Zeit, um alles zu organisieren.', ' By the way, I start on 1 April already, so I have only three weeks left to organise everything.'),
 (3, ' Danach können wir noch ein bisschen durch die Stadt gehen und Fotos machen.', ' Afterwards we can walk through the city a bit and take photos.')],
'i-umzug': [
 (0, ' {{Das liegt daran, dass}} mein Vermieter die Miete im Sommer erhöht, und das kann ich mir nicht mehr leisten.', ' That is because my landlord is raising the rent in summer and I cannot afford that any more.'),
 (1, ' Am Freitagabend packe ich schon die meisten Kisten, aber ich schaffe die großen Möbel nicht allein.', ' On Friday evening I will already pack most of the boxes but I cannot manage the big furniture alone.'),
 (3, ' {{Ich melde mich, sobald}} ich weiß, ob der Transporter wirklich frei ist.', ' I will get in touch as soon as I know whether the van is really free.')],
'i-deutschlernen': [
 (0, ' Ich habe selbst vor zwei Jahren angefangen und weiß, wie viele Fragen man am Anfang hat.', ' I started myself two years ago and I know how many questions you have at the beginning.'),
 (1, ' {{Außerdem}} kannst du in der Pause mit den anderen im Kurs sprechen. So findest du auch schnell neue Freunde.', ' You can also talk to the others in the course during the break. That way you also find new friends quickly.'),
 (3, ' {{Ich habe Lust auf}} einen gemeinsamen Spaziergang, dabei sprechen wir nur Deutsch. Was hältst du davon?', ' I feel like going for a walk together where we only speak German. What do you think?')],
'i-rat': [
 (0, ' Dein Chef hat dich in letzter Zeit oft kritisiert, und das ist wirklich nicht fair, denn du arbeitest viel.', ' Your boss has criticised you often lately and that is really not fair because you work a lot.'),
 (1, ' Wenn das nicht hilft, kannst du auch mit jemandem aus der Personalabteilung reden. Dort sind meistens sehr nette Leute.', ' If that does not help you can also talk to someone from the HR department. The people there are usually very nice.'),
 (3, ' {{Ich habe eine Idee:}} Wir fahren am Sonntag zusammen mit dem Rad an den See. Das tut dir bestimmt gut.', ' I have an idea: on Sunday we cycle to the lake together. That will surely do you good.')],
'i-hotel': [
 (0, ' Ich war noch nie in Hamburg, und ich freue mich schon sehr darauf, die Stadt endlich zu sehen.', ' I have never been to Hamburg and I am already looking forward to finally seeing the city.'),
 (1, ' {{Außerdem}} sollte das Frühstück dabei sein, weil ich morgens nicht lange suchen möchte.', ' Also breakfast should be included because I do not want to search long in the morning.'),
 (3, ' {{Schreib mir bitte kurz, ob}} du am Mittwoch oder am Donnerstag Zeit hast. {{Ich freue mich auf deine Antwort!}}', ' Please write to me briefly whether you have time on Wednesday or Thursday. I look forward to your reply!')],
'i-urlaub': [
 (0, ' Das Hotel liegt direkt am Strand, und ich kann vom Balkon aus das Meer sehen. Es ist wirklich ein Traum!', ' The hotel is right on the beach and I can see the sea from the balcony. It is really a dream!'),
 (1, ' Heute Nachmittag will ich noch eine Wanderung an der Küste machen, wenn es nicht zu heiß wird.', ' This afternoon I still want to go hiking along the coast if it does not get too hot.'),
 (3, ' {{Ich freue mich, wenn wir uns bald sehen!}}', ' I am looking forward to seeing you soon!')],
'i-krank': [
 (0, ' Ich hoffe, du bist mir nicht böse, aber ich kann wirklich nicht aufstehen, ohne dass mir schwindelig wird.', ' I hope you are not angry with me, but I really cannot get up without feeling dizzy.'),
 (1, ' {{Der Grund ist, dass}} ich mich bei meiner Kollegin angesteckt habe, die letzte Woche schon so stark erkältet war.', ' The reason is that I caught it from my colleague, who already had such a bad cold last week.'),
 (2, ' Ich wollte mit dir den neuen Film sehen und mich mit dir über so vieles unterhalten.', ' I wanted to see the new film with you and talk to you about so many things.'),
 (3, ' {{Ich melde mich, sobald}} es mir wieder besser geht. Dann können wir in Ruhe einen Termin machen.', ' I will get in touch as soon as I feel better again. Then we can calmly arrange a date.')],
'i-laerm': [
 (0, ' Wir verstehen uns eigentlich sehr gut, deshalb möchte ich nicht, dass daraus ein Streit wird.', ' We actually get on very well so I do not want this to turn into an argument.'),
 (1, ' {{Außerdem}} habe ich am nächsten Tag oft eine wichtige Besprechung, und dann bin ich müde und kann mich schlecht konzentrieren.', ' Also I often have an important meeting the next day, and then I am tired and cannot concentrate well.'),
 (2, ' Vielleicht kannst du am Wochenende lauter hören, dann bin ich oft bei meiner Familie und höre es nicht.', ' Maybe you can listen louder at the weekend, because then I am often with my family and do not hear it.'),
 (3, ' {{Ich schlage vor, dass wir}} zusammen eine Regel für die Wohnung machen, die für beide fair ist.', ' I suggest that we make a rule for the flat together that is fair for both of us.')],
'i-wg': [
 (0, ' Ich suche schon seit einem Monat ein Zimmer, weil ich im Sommer eine neue Stelle in Aachen anfange.', ' I have been looking for a room for a month because I am starting a new job in Aachen in summer.'),
 (1, ' In meiner Freizeit koche ich gern und mache Sport, und ich bringe gern Kuchen mit, wenn jemand Geburtstag hat.', ' In my free time I like cooking and doing sports, and I gladly bring a cake when it is someone’s birthday.'),
 (2, ' {{Ich wollte dich fragen, ob du}} mir sagen kannst, ab wann das Zimmer frei ist, und ob es schon möbliert ist.', ' I wanted to ask you whether you can tell me from when the room is free and whether it is already furnished.')],
'i-restaurant': [
 (0, ' Er hat in letzter Zeit viel gearbeitet, und ich finde, dass er einen schönen Abend wirklich verdient hat.', ' He has worked a lot lately and I think he really deserves a nice evening.'),
 (1, ' Wir können danach noch ein Eis essen oder in eine Bar gehen, wenn alle noch Lust haben.', ' Afterwards we can still have an ice cream or go to a bar if everybody still feels like it.'),
 (2, ' {{Wollen wir}} auch ein gemeinsames Geschenk kaufen? Dann sind es für jeden nur etwa 10 Euro.', ' Shall we also buy a joint present? Then it is only about 10 euros for everybody.'),
 (3, ' {{Ich freue mich auf deine Antwort!}}', ' I look forward to your reply!')],
'i-nachbar': [
 (0, ' Die Konferenz ist wichtig für meine Arbeit, und ich kann sie leider nicht verschieben.', ' The conference is important for my work and unfortunately I cannot postpone it.'),
 (1, ' Das Paket ist eine Bestellung von meiner Mutter, und es soll Anfang der Woche kommen. Du musst nur kurz die Tür öffnen.', ' The parcel is an order from my mother and it should come at the beginning of the week. You only have to open the door briefly.'),
 (2, ' Wenn du am Wochenende nicht da bist, kann ich den Schlüssel auch schon am Freitagabend vorbeibringen.', ' If you are not there at the weekend, I can also drop off the key on Friday evening.'),
 (3, ' {{Als kleines Dankeschön}} bringe ich dir auch etwas aus Berlin mit. {{Schreib mir bitte kurz, ob}} das für dich in Ordnung ist.', ' As a little thank-you I will also bring you something from Berlin. Please write to me briefly whether that is okay for you.')],
'i-verspaetung': [
 (0, ' Ich habe schon bei der Bahn nachgesehen, aber es gibt im Moment leider keine andere Verbindung.', ' I have already checked with the railway but unfortunately there is no other connection at the moment.'),
 (1, ' Wenn du schon im Café bist, kannst du ruhig etwas bestellen, ich möchte nicht, dass du hungrig auf mich wartest.', ' If you are already in the café you can quietly order something; I do not want you to wait for me hungry.'),
 (3, ' {{Ich melde mich, sobald}} ich im Zug sitze, und schicke dir meine Ankunftszeit.', ' I will get in touch as soon as I am on the train and send you my arrival time.')],
'i-pruefung': [
 (0, ' Ich will das Zertifikat unbedingt schaffen, weil ich es für meine Bewerbung brauche.', ' I absolutely want to pass the certificate because I need it for my application.'),
 (1, ' {{Außerdem}} habe ich bei Hörtexten manchmal Probleme, weil die Sprecher sehr schnell sprechen und ich nicht alles verstehe.', ' Also I sometimes have problems with listening texts because the speakers talk very fast and I do not understand everything.'),
 (2, ' Am Wochenende schreibe ich zusätzlich einen Probetext und lasse ihn von meiner Frau korrigieren.', ' At the weekend I also write a practice text and let my wife correct it.')],
'i-tipps': [
 (0, ' Aachen ist nicht groß, aber es gibt viele schöne Ecken, die man gut zu Fuß erreichen kann.', ' Aachen is not big but there are many nice corners that you can easily reach on foot.'),
 (1, ' {{Übrigens,}} am Samstag ist Markt auf dem Marktplatz. Dort kannst du frisches Obst und kleine Geschenke kaufen.', ' By the way, on Saturday there is a market on the market square. You can buy fresh fruit and small gifts there.'),
 (2, ' Wenn du noch etwas Besonderes suchst, gibt es dort auch eine kleine Schokoladenfabrik mit Führung.', ' If you are still looking for something special, there is also a small chocolate factory with a tour there.'),
 (3, ' {{Ich freue mich, wenn wir uns bald sehen!}}', ' I am looking forward to seeing you soon!')],
'i-kino': [
 (0, ' Wir haben uns schon lange nicht mehr gesehen, und ich habe dir viel zu erzählen.', ' We have not seen each other for a long time and I have a lot to tell you.'),
 (1, ' Wenn du lieber am Freitag gehen möchtest, ist das auch kein Problem für mich, denn dann habe ich schon um 18 Uhr Feierabend.', ' If you would rather go on Friday that is also no problem for me because then I finish work at 6 pm.'),
 (3, ' Danach können wir noch in die Kneipe nebenan gehen und über den Film reden. {{Schreib mir bitte kurz, ob}} dir das passt.', ' Afterwards we can still go to the pub next door and talk about the film. Please write to me briefly whether that suits you.')],
'i-wohnungneu': [
 (0, ' Wir haben die Wohnung vor drei Tagen gesehen und sofort den Vertrag unterschrieben, weil sie so gut zu uns passt.', ' We saw the flat three days ago and signed the contract immediately because it suits us so well.'),
 (1, ' Der Balkon geht nach Süden, und im Sommer können wir dort abends zusammen essen. Das war uns ganz wichtig.', ' The balcony faces south and in summer we can eat there together in the evenings. That was very important to us.'),
 (2, ' {{Ich wollte dich fragen, ob du}} vielleicht Lust hast, uns beim Aussuchen zu helfen. Du hast so einen guten Geschmack!', ' I wanted to ask you whether you might feel like helping us choose. You have such good taste!')],
}

# ---- third pass: short e-mails brought safely above 130 words (body text only) and a few more template phrases
X3 = {
'f-besuch': [(1, ' Am Abreisetag fahre ich nach dem Frühstück zurück, damit ich nicht zu spät nach Hause komme.', ' On the day of departure I will travel back after breakfast so that I do not get home too late.')],
'f-job': [(2, ' {{Besonders gut gefällt mir}} die Zusammenarbeit im Team.', ' What I especially like is the cooperation in the team.'),
          (3, ' {{Ich freue mich sehr auf}} ein Wiedersehen mit Ihnen.', ' I am really looking forward to seeing you again.')],
'f-deutschlernen': [(2, ' {{Wenn Sie möchten,}} kann ich auch zu einem Beratungsgespräch in Ihr Büro kommen.', ' If you like, I can also come to your office for a consultation.')],
'f-hotel': [(1, ' Wir bleiben gern in einem ruhigen Zimmer, am besten nicht direkt an der Straße.', ' We would like a quiet room, preferably not directly on the street.'),
            (3, ' {{Vielen Dank für Ihre Hilfe.}}', ' Thank you for your help.')],
'f-urlaub': [(3, ' {{Ich freue mich sehr auf}} ein Wiedersehen.', ' I am really looking forward to seeing you again.')],
'f-krank': [(1, ' Ich bleibe zu Hause und werde mich ausruhen, damit ich schnell wieder gesund werde.', ' I am staying at home and will rest so that I get well quickly.')],
'f-laerm': [(1, ' Auch am Wochenende ist es manchmal schwierig, weil ich dann gern ausschlafen möchte.', ' At the weekend it is also sometimes difficult because I like to sleep in then.')],
'f-einladung': [(2, ' {{Wenn Sie möchten,}} können Sie auch jemanden mitbringen.', ' If you like you can also bring someone.'),
                (3, ' {{Ich würde mich sehr freuen, wenn}} Sie kommen könnten.', ' I would be very happy if you could come.')],
'f-entschuldigung': [(2, ' Ich weiß, dass Ihre Zeit wertvoll ist, und möchte sie nicht noch einmal verschwenden.', ' I know that your time is valuable and do not want to waste it again.')],
'f-dank': [(2, ' {{Ich würde mich sehr freuen, wenn}} Sie bald einmal bei mir vorbeikommen.', ' I would be very happy if you came by soon.'),
           (3, ' {{Vielen Dank für Ihre Hilfe.}}', ' Thank you for your help.')],
'f-rechnung': [(3, ' {{Bitte schreiben Sie mir, ob}} Sie weitere Unterlagen von mir brauchen.', ' Please write to me whether you need further documents from me.')],
'f-buergeramt': [(2, ' Falls es in der nächsten Woche einen freien Termin gibt, bin ich sehr flexibel und kann auch kurzfristig kommen.', ' If there is a free appointment next week I am very flexible and can also come at short notice.')],
'f-arzt': [(3, ' {{Bitte teilen Sie mir mit,}} welche Unterlagen ich zum neuen Termin mitbringen soll.', ' Please let me know which documents I should bring to the new appointment.')],
'f-schule': [(0, ' Ich kümmere mich heute um sie, weil ihre Eltern bis zum Abend arbeiten.', ' I am looking after her today because her parents work until the evening.'),
             (2, ' {{Wenn Sie möchten,}} kann ich auch ein Foto von den Aufgaben schicken.', ' If you like I can also send a photo of the tasks.'),
             (3, ' {{Vielen Dank für Ihre Hilfe.}}', ' Thank you for your help.')],
'f-weiterbildung': [(0, ' Ich lerne gern am Abend, weil ich tagsüber voll arbeite.', ' I like learning in the evening because I work full time during the day.'),
                    (2, ' {{Bitte teilen Sie mir mit,}} ob es eine Probestunde gibt.', ' Please let me know whether there is a trial lesson.')],
'f-verspaetung': [(1, ' Ich habe alle Unterlagen für das Gespräch dabei und bin gut vorbereitet.', ' I have all the documents for the meeting with me and am well prepared.'),
                  (3, ' {{Ich hoffe auf Ihr Verständnis.}}', ' I hope for your understanding.')],
'i-besuch': [(2, ' Ich bringe dafür meinen eigenen Schlafsack mit, damit du dir keine Mühe machen musst.', ' I will bring my own sleeping bag so that you do not have to go to any trouble.'),
             (3, ' {{Weißt du vielleicht,}} ob es im Mai ein Fest im Hafen gibt?', ' Do you perhaps know whether there is a festival at the harbour in May?')],
'i-hochzeit': [(1, ' Ich habe mir extra frei genommen, damit ich nicht früher gehen muss.', ' I took time off specially so that I do not have to leave early.'),
               (3, ' {{Danke schon mal!}}', ' Thanks in advance!')],
'i-job': [(2, ' {{Besonders gut gefällt mir}} das Team, es ist sehr jung und lustig.', ' What I especially like is the team; it is very young and funny.')],
'i-umzug': [(2, ' {{Wärst du so nett,}} mir auch ein paar Kartons mitzubringen?', ' Would you be so kind as to bring me a few boxes as well?')],
'i-urlaub': [(0, ' Die Leute hier sind sehr freundlich, und alle sprechen ein bisschen Englisch.', ' The people here are very friendly and everybody speaks a bit of English.')],
'i-wg': [(2, ' {{Weißt du vielleicht,}} ob man im Haus Wäsche trocknen kann?', ' Do you perhaps know whether you can dry laundry in the house?'),
         (3, ' {{Schreib mir einfach, ob}} das für euch passt!', ' Just write to me whether that suits you!')],
'i-restaurant': [(1, ' Wir können uns vorher noch kurz an der Bushaltestelle treffen und zusammen hingehen.', ' We can meet briefly at the bus stop beforehand and go there together.')],
'i-verspaetung': [(1, ' Du musst nicht auf mich warten, wenn dir die Zeit zu lang wird.', ' You do not have to wait for me if the time gets too long for you.'),
                  (3, ' {{Danke für dein Verständnis!}}', ' Thanks for your understanding!')],
'i-pruefung': [(0, ' Meine Lehrerin sagt, dass ich gute Chancen habe, wenn ich weiter regelmäßig übe.', ' My teacher says that I have good chances if I keep practising regularly.'),
               (3, ' {{Ich wollte dich fragen, ob du}} auch einmal Zeit für ein kurzes Telefonat hast. {{Danke schon mal!}}', ' I wanted to ask whether you also have time for a short phone call some time. Thanks in advance!')],
'i-kino': [(2, ' {{Weißt du vielleicht,}} ob der Film in der Originalsprache läuft?', ' Do you perhaps know whether the film is shown in the original language?'),
           (3, ' {{Schreib mir bitte bald!}}', ' Please write to me soon!')],
}
