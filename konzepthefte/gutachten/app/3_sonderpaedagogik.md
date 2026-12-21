# Gutachten 3: Sonderpädagogik und Gemeinsames Lernen

Gutachter: Sonderpädagoge mit den Förderschwerpunkten Lernen, Sprache sowie emotionale und soziale Entwicklung, tätig im Gemeinsamen Lernen an einem Gymnasium in NRW, mit Erfahrung in Nachteilsausgleich und Rechenschwäche.
Gegenstand: Reiter „Grundkonzepte“ in mathe-werkzeuge.html, Version 21.12.2026, Nr. 41.
Grundlage: Ansicht mit Playwright am Desktop (1400×900) und auf dem Handy (390×844, Handyansicht automatisch an). Ich habe alle Schritte der zehn Konzepte durchgeschaltet und für jeden Schritt den Text abgefragt, den die App an die Sprachausgabe gibt (Funktion Sprache.current). Außerdem habe ich die Tastaturbedienung mit der Tab-Taste geprüft, Fokus, Kontraste und Zielgrößen gemessen, die Beschriftungen der Bilder für Screenreader ausgelesen und geprüft, welche Fachwörter im Wörterbuch der App stehen. Skripte, Screenshots und die Vorlesetexte (speech.json) liegen in /tmp/sonderpaed/.
Gutachten 1 und 2 habe ich gelesen. Ihre Punkte wiederhole ich nicht, auf sie verweise ich nur, wo meine Sicht etwas hinzufügt.

# 1 Gesamturteil

Für das Gemeinsame Lernen ist der Reiter ein Gewinn. Alle Lernenden arbeiten an derselben Sache, jede und jeder auf der eigenen Stufe. Wer in Klasse 7 die Waage für Gleichungen braucht, findet dort auch das Gleichheitszeichen aus Klasse 1, und zwar mit demselben Bild. So etwas sucht man im Gemeinsamen Lernen sonst oft vergeblich. Die Sätze sind kurz: Im Mittel haben sie je nach Konzept 5,6 bis 10 Wörter, der längste hat 20. Die Bündelungsbilder zeigen die Einer in Fünferreihen, und beim Ergänzen am Zahlenstrahl wird mit großen Sprüngen gerechnet statt in Einzelschritten. Der Knopf „Nächster Schritt“ ist groß und eindeutig, und der Tastaturfokus ist überall gut sichtbar (gelber Rahmen, 3 px). Jedes Bild hat eine Beschriftung für Screenreader.

Es gibt aber drei Schwachstellen, die gerade die Kinder treffen, für die das Gemeinsame Lernen gedacht ist. Erstens liest die Vorlesefunktion in allen zehn Konzepten sachlich falsche Rechnungen vor. Für Kinder mit Lese-Rechtschreib-Schwäche oder einem Nachteilsausgleich „Vorlesen“ ist das ein Muss-Fehler. Zweitens werden die Fachwörter nur in „Teilen am Rechteck“ erklärt, obwohl die App ein Wörterbuch mit 163 Einträgen hat. Drittens zeigen einige Bilder Mengen ohne Struktur, sodass schwache Rechnerinnen und Rechner abzählen müssen.

# 2 Vorlesefunktion (geprüft am Text, den die App an die Sprachausgabe übergibt)

Für viele Lernende mit Förderbedarf ist das Vorlesen der wichtigste Zugang, und häufig ist es als Nachteilsausgleich gewährt. Deshalb habe ich für jeden Schritt den Text ausgelesen, den die App an die Sprachausgabe gibt. Den Klang der Stimme selbst habe ich nicht geprüft.

2.1 Muss: Der Punkt in der Schrittüberschrift wird als „mal“ gelesen. Bei allen Schritten der neun Konzepte von Zerlegen bis Potenzieren hört man „Klasse 1 mal Die 10 zerlegen“ oder „Klasse 9 mal Quadrat und Wurzel“. Ursache: Die Überschrift lautet „Klasse 1 · Die 10 zerlegen“, und spoken() macht aus jedem „·“ ein „mal“. Vorschlag: In der Überschrift einen Gedankenstrich oder Doppelpunkt setzen oder den Trenner vor dem Vorlesen durch einen Punkt ersetzen.

2.2 Muss: Ein Doppelpunkt nach einer Zahl wird als „geteilt durch“ gelesen. Bei folgenden Stellen entstehen falsche Rechnungen:
- kbu, Plus über den Zehner: „38 plus 5 geteilt durch 8 plus 5 gleich 13 Einer“
- kbu, Minus unter den Zehner: „42 minus 7 geteilt durch 2 Einer reichen nicht“
- kzs, Ergänzen mit Sprüngen: „38 plus? gleich 50 geteilt durch 38 plus 2 gleich 40“
- krm, Punktefeld: „3 mal 4 geteilt durch 3 Reihen mit je 4 Punkten“
- kwa, Mehrere Boxen: „Beide Seiten minus 2 geteilt durch 3x gleich 12“
- Nach Brüchen: kan Anteil („3 Viertel geteilt durch Der Streifen hat 4 gleiche Teile“), kan Vergröbern, kan Plus und Minus, krm Brüche („2 Drittel mal 3 Viertel geteilt durch Das Rechteck hat …“)
Ein Kind, das mitliest und mithört, bekommt also zwei verschiedene Aufgaben. Ein Kind, das nur hört, bekommt eine falsche. Vorschlag: In spoken() nur dann „geteilt durch“ sprechen, wenn auf den Doppelpunkt mit Leerzeichen direkt eine Zahl folgt und davor eine Zahl ohne Leerzeichen steht. Sicherer ist es, in den Konzepttexten den erklärenden Doppelpunkt zu vermeiden: „38 + 5. Erst rechne ich 8 + 5 = 13 Einer.“ Kurze Sätze ohne Doppelpunkt sind ohnehin leichter zu lesen.

2.3 Sollte: Hochzahlen außer ² bis ⁶ werden nicht umgewandelt. „10¹“, „10⁰“, „10ⁿ“, „2¹⁰“, „2¹“, „2⁰“, „2⁻¹“ und „½“ gehen unverändert an die Stimme (kpo, Zehnerpotenzen, Immer wieder verdoppeln, Hochzahl 0). Gerade in diesen Schritten ist die Hochzahl der Inhalt. Vorschlag: ⁰, ¹, ⁷ bis ⁹, ⁻ und ⁿ in spoken() ergänzen, Hochzahlen mit mehreren Ziffern als Ganzes lesen („hoch zehn“), „½“ als „ein Halb“.

2.4 Sollte: Klassenangaben wie „Klasse 1/2“, „Klasse 3/4“ oder „Klasse 5/6“ gehen als Schrägstrich-Zahl an die Stimme. spoken() behandelt den Schrägstrich nicht. Ob die Stimme daraus „drei Viertel“ macht, hängt von der Stimme ab. Vorschlag: Schon im Text „Klasse 3 und 4“ oder „Klasse 3 bis 4“ schreiben. Das ist auch beim Lesen eindeutiger (siehe 4.1).

2.5 Sollte: Kernsatz und Leitbild werden nie vorgelesen. Der Lautsprecher liest immer den aktuellen Schritt. Den wichtigsten Satz des Konzepts hört man erst im letzten Schritt „Der rote Faden“. Vorschlag: einen kleinen Vorleseknopf am Kernsatz anbringen oder den Kernsatz im ersten Schritt mitlesen.

2.6 Kann: Bei Koordinaten wird aus „|“ ein Komma, „A(4|3)“ klingt dann wie „A vier, drei“. Besser: „Punkt A: x gleich 4, y gleich 3“. Die Bildbeschriftungen für Screenreader (aria-label) sind gut formuliert, werden aber nicht mitgelesen. Bei Schritten, deren Text das Bild nicht beschreibt, könnte man sie anhängen.

Prüfvorschlag: einen kleinen Selbsttest in die App einbauen, der für alle Schritte spoken() aufruft und Muster wie „mal Die“, „geteilt durch [A-Z]“ oder übrig gebliebene Sonderzeichen (¹⁰ⁿ⁻½/|) meldet. Dann bleiben diese Fehler auch bei künftigen Texten aus.

# 3 Sprache und Fachwörter

3.1 Sollte: Fachwörter werden nur in Teilen am Rechteck erklärt. Die App hat ein Wörterbuch mit 163 Einträgen. Angetippt werden können die Wörter aber nur in Karten mit dem Titel „Wortspeicher“, und einen Wortspeicher hat nur krd. In den anderen neun Konzepten ist kein einziges Wort antippbar, obwohl das Wörterbuch Nenner, Zähler, Basis, Exponent, Primfaktor, Variable, Normalparabel, Scheitelpunkt, Kernaufgabe, Malkreuz und andere schon kennt. Vorschlag: Für jedes Konzept einen Wortspeicher nach dem Muster von krd anlegen, mit Nomen, Tätigkeiten, Satzanfängen und Fragen zum Bild. Zusätzlich die Verlinkung auch auf die Schritttexte anwenden. Im Wörterbuch fehlen noch: Übertrag, Distributivgesetz, Punktefeld, Quadrant, Vektor beziehungsweise Verschiebungspfeil, Steigungsdreieck, Hochzahl (als Stichwort, Exponent ist vorhanden), Probe, Achse. Das ergänzt den Vorschlag „Im Buch heißt das“ aus Gutachten 2 (4.4). Dort geht es um die Brücke zum Lehrbuch, hier um das Verstehen des Wortes selbst.

3.2 Sollte: Einige Alltagswörter haben eine andere Bedeutung, und Kinder mit Förderbedarf Sprache stolpern genau daran.
- kan, Wahrscheinlichkeit: „günstig“ heißt im Alltag „billig“. Vorschlag: „3 von 4 Ergebnissen passen zu dem, was ich mir wünsche (günstige Ergebnisse)“.
- kks, „Vier Viertel (Quadranten)“: Zwei Schritte vorher und im Nachbarkonzept sind Viertel Bruchteile. Vorschlag: „Vier Felder (Quadranten)“.
- kan, „Verfeinern“ und „Vergröbern“ sind gute Bilder, aber seltene Wörter. Ein Halbsatz hilft: „verfeinern: kleiner schneiden“, „vergröbern: zusammenlegen“.
- kum, „Unbekanntes“, und kwa, „gleichwertig“, „Unbekannte“: im Wortspeicher erklären.
- kbu, „Stange aufbrechen“: Sehr gut, weil es eine Handlung benennt. Dieses Muster würde ich in den anderen Konzepten nachahmen.

3.3 Kann: Im Text werden Farben als Bedeutung benutzt (Breite blau, Höhe grün, Ergebnis orange), aber nicht genannt. Ein Satz im ersten Schritt, „Die Breite ist immer blau“, macht aus der Farbe eine Hilfe. Ohne diesen Satz ist sie nur Schmuck.

# 4 Zugang für schwache Lernende und Kinder mit Förderbedarf

4.1 Sollte: Klassenangaben sind für ältere Lernende mit Förderbedarf beschämend. Ein Kind in Klasse 8, das am Gymnasium zieldifferent lernt, liest bei seinem Schritt „Klasse 1“ oder „Klasse 2“, vielleicht sogar vor der Klasse an der Tafel. Für Kinder mit Förderbedarf in emotionaler und sozialer Entwicklung kann das der Moment sein, in dem sie aussteigen. Vorschlag: Für Lernende neutrale Stufen anzeigen, etwa „Stufe 1“ bis „Stufe 8“ oder Symbole (Samen, Pflanze, Baum). Dazu einen Lehrkraft-Schalter „Klassen anzeigen“ in den Lernhilfen. Das passt auch zu Gutachten 1 (4.1) und 2 (3): Die Klassenangaben sind ohnehin umstritten und damit für Lernende kein verlässlicher Wegweiser.

4.2 Sollte: Einige Bilder zwingen zum Abzählen (Rechenschwäche).
- kze, „Die 10 zerlegen“ und „Über die 10“, ebenso das Leitbild: 7 beziehungsweise 8 gleiche Würfel stehen in einer Reihe, ohne Fünfergliederung. Wer rechenschwach ist, zählt sie einzeln ab. Vorschlag: Die Würfelreihe wie im Zwanzigerfeld nach 5 gliedern, mit einer kleinen Lücke oder einem Farbton-Wechsel nach dem fünften Würfel. In kbu und im Punktefeld 7 · 6 (krm) macht die App das schon richtig.
- kzs, „Geteilt: rückwärts springen“: 24 : 6 wird als viermaliges Zurückspringen gezeigt. Das ist wiederholtes Abziehen und damit ein zählendes Verfahren. Für rechenschwache Kinder ist es eine Sackgasse, wenn es nicht zur Malaufgabe führt. Vorschlag: einen Satz ergänzen, „Schneller: Ich weiß 4 · 6 = 24. Also 24 : 6 = 4“, mit Querverweis auf Umkehraufgabe Klasse 2.
- kwa, alle Schritte: Die Gewichte sind gleich große Kästchen mit Zahlen. „8“ ist so groß wie „3“, die Box x so groß wie „3“. Die Waage steht immer waagerecht. Damit zeigt das Bild nur die Gleichung als Kästchen und keine Menge. Ein Kind sieht nicht, warum 3 + 4 und 7 gleich schwer sind. Vorschlag: In Klasse 1 und 1/2 und bei „Die Box“ die Zahlen als Würfelstangen mit Fünferstruktur zeichnen (8 = 5 + 3 Würfel), und einmal eine Waage zeigen, die sich neigt, wenn es nicht stimmt. Begriffe entstehen erst im Kontrast. Gutachten 1 nennt die geneigte Waage nur für Ungleichungen (Kann), für schwache Lernende braucht man sie schon in Klasse 1.

4.3 Sollte: Material und Handlung fehlen. Die Konzepte bleiben bei Bild und Symbol. Den Weg von der Handlung über das Bild zum Symbol (enaktiv, ikonisch, symbolisch) gehen viele Kinder mit Förderbedarf nur, wenn sie das Material vorher in der Hand hatten. Vorschlag: pro Konzept eine kurze Zeile „Mit den Händen“, zum Beispiel:
- kbu: Zehnersystem-Material (Dienes), wirklich 10 Würfel gegen eine Stange tauschen
- kze: Steckwürfel, Wendeplättchen, Zwanzigerfeld
- kan: Papierstreifen falten (Verfeinern heißt noch einmal falten)
- kwa: Balkenwaage mit gleichen Gewichten, Box als undurchsichtige Dose
- krm und krd: Kästchenpapier ausschneiden, Rechteck legen
- kpo: Steckwürfel zu 2 · 2 · 2 und 3 · 3 · 3 bauen
- kks: Klebeband-Koordinatenkreuz auf dem Boden, mit Schritten gehen
Für die Lehrkraft im Gemeinsamen Lernen ist das die wichtigste Hilfe bei der Planung. Kann, als Ausbau: Im Konzept Bündeln die Einerwürfel antippbar machen, sodass zehn davon sichtbar zu einer Stange werden. Das ist eine digitale Handlung, wo echtes Material fehlt.

4.4 Sollte: Farbe ist an einigen Stellen das einzige Merkmal.
- krm, Brüche (Kästchenraster 2/3 · 3/4): Die 6 doppelt gefärbten Kästchen, also das Ergebnis, erkennt man nur an der Mischfarbe Orange. Vorschlag: Diese Kästchen zusätzlich schraffieren oder mit einem Punkt markieren.
- kzs, Negative Zahlen: Start (−3, blau) und Ziel (2, orange) haben keine Beschriftung (lab ""). Vorschlag: „Start“ und „Ziel“ oder die Zahlen dazuschreiben. Dasselbe gilt für das Ziel 50 bei „Ergänzen mit Sprüngen“ und für den ursprünglichen Scheitel (0|0) bei „Graphen verschieben“.
- Stellenwertfarben wechseln. In kbu ist in Klasse 1 bis 3 die blaue Stange der Zehner und der orange Würfel der Einer. In Klasse 5 ist die blaue Platte der Einer und die orange Stange das Zehntel. Gutachten 1 (3.3) fordert, die neue Bedeutung auszusprechen. Ich empfehle zusätzlich feste Stellenwertfarben für die ganze App, etwa Einer immer gleiche Farbe, Zehntel eine eigene. Dann trägt die Farbe die Bedeutung, auch wenn sich die Form ändert. Viele Kinder mit Rechenschwäche orientieren sich an der Farbe stärker als an der Form.
- Eine Prüfung mit simulierter Rot-Grün-Schwäche habe ich nicht gemacht. Grün (#5fd06f) und Orange (#ffb347) sind ähnlich hell. Wo beide nebeneinander die Bedeutung tragen (kan, Plus und Minus), sollte man das testen. Die Streifen sind dort aber zusätzlich beschriftet.

4.5 Kann: Das Leitbild verrät die Lösung. In krd zeigt das Leitbild das fertige Rechteck mit der Breite 13. Darunter fragt Schritt 1 „?“ und die Mitrechnen-Frage, wie breit das Stück ist. Vorschlag: Das Leitbild mit einem anderen Beispiel zeigen. In kze und kbu ist das Leitbild außerdem genau das Bild von Schritt 1. Auf dem ersten Bildschirm steht also zweimal dasselbe. Ein anderes Leitbild oder kein Bild in Schritt 1 würde das ändern.

# 5 Bedienbarkeit und Überforderung

5.1 Sollte: Auf einer Seite gibt es zu viele Ausgänge. Mit „Alle Schritte zeigen“ hat ein Konzept 7 bis 10 Bilder und 15 bis 25 Sprungknöpfe in den Schritten. Darunter wiederholt der Kasten „Wo kommt das vor?“ dieselben Ziele (kbu: 13 Knöpfe, kan: 9). Für Kinder mit Förderbedarf Lernen oder mit Aufmerksamkeitsproblemen ist jeder Knopf eine Einladung, die Seite zu verlassen. Vorschlag: einen Schülermodus in den Lernhilfen, der die Sprungknöpfe in den Schritten ausblendet, und den Kasten „Wo kommt das vor?“ als zugeklappte Liste (details) zeigen. Die Lehrkraft schaltet beides bei Bedarf ein.

5.2 Sollte: Die Kurzerklärung ist in den Konzepten willkürlich. Sie soll „Aufgabe, Kernschritt und Ergebnis“ zeigen. Bei der Waage zeigt sie Klasse 1, Klasse 5 bis 7, Klasse 8 und den roten Faden. „Ergänzen“, „Mehrere Boxen“ und „Gleichwertige Terme“ fallen weg (geprüft). Für einen Spiralfaden ergibt diese Auswahl keinen Sinn. Vorschlag: Den Knopf im Konzept-Reiter durch „Nur meine Stufe“ ersetzen. Er zeigt den gewählten Schritt, den davor und den danach. Das deckt sich mit dem Schalter „ab Klasse …“ aus Gutachten 2 (4.1), ist aber für Lernende gedacht: Sie sollen nicht 10 Schritte sehen, sondern 3.

5.3 Sollte: Auf dem Handy ist der Name des Konzepts nicht zu sehen. Die Kopfzeile zeigt „Kon…“ (gemessen: 43 px Breite für „Konzept: Waage“). Wer über das Menü ein anderes Konzept wählt, sieht danach nicht, wo er ist. Vorschlag: Den Vorsatz „Konzept:“ streichen, denn im Reiter Grundkonzepte ist alles ein Konzept. Das spart auch in der Seitenleiste eine Zeile pro Eintrag. Dazu den Namen auf dem Handy über dem Kernsatz wiederholen.

5.4 Kann: Die Sprungknöpfe auf dem Handy sind 36 px hoch, die Steuerknöpfe 46 bis 58 px. 44 px sind für Kinder mit motorischen Schwierigkeiten das übliche Mindestmaß. Die Regel html.phone .kgo{min-height:2.6rem} greift offenbar nicht, weil eine andere Regel stärker ist. Ich würde sie prüfen.

5.5 Kann: Der Schalter „Mitrechnen“ wirkt in neun von zehn Konzepten nicht, weil es dort keine Fragen gibt (Gutachten 1, 5.5). Für Lernende ist das verwirrend: Sie schalten eine Hilfe ein, und nichts passiert. Solange es die Fragen nicht gibt, sollte ein Hinweis erscheinen: „In diesem Konzept gibt es noch keine Mitrechen-Fragen.“

# 6 Barrierefreiheit (Tastatur und Screenreader)

6.1 Sollte: Nach „Nächster Schritt“ geht der Fokus verloren. Wer per Tastatur oder Schalter bedient, Enter auf „Nächster Schritt“ drückt, landet danach auf body (geprüft in kwa). Der Grund: render() baut die Schritte neu auf. Danach muss man etwa 30-mal Tab drücken, bis man wieder am Knopf ist. Vorschlag: Nach render() den Fokus auf den neuen Knopf „Nächster Schritt“ oder auf die Überschrift des neuen Schritts setzen.

6.2 Sollte: Neue Schritte werden nicht angesagt. Der Container #kwaSteps (und alle anderen <key>Steps) hat kein aria-live, und die Schrittüberschriften sind keine Überschriften im Sinne von HTML. Im Panel gibt es kein einziges h2 oder h3. Mit einem Screenreader kann man daher weder von Schritt zu Schritt springen noch hört man, dass etwas Neues erschienen ist. Vorschlag: Die Schrittüberschrift als h3 setzen (Aussehen per CSS beibehalten) und den aktuellen Schritt per aria-live="polite" ansagen lassen, oder nur seinen Titel in einer versteckten Live-Region.

6.3 Sollte: In abgeblendeten früheren Schritten ist der Kontrast zu gering. Frühere Schritte haben opacity 0,64. Die graue Beschriftung „Zum Thema:“ kommt dort auf etwa 3,5 : 1 bei 14,6 px Schriftgröße, nötig sind 4,5 : 1. Auch die Bilder werden blass. Vorschlag: statt der Transparenz nur Rahmen und Hintergrund zurücknehmen und die Schrift unverändert lassen.

6.4 Kann: Eine Bildbeschriftung enthält einen Arbeitsvermerk. In kks, Vektoren im Raum, lautet das aria-label „Vektor mit drei Koordinaten (im Bild ohne z-Achse)“. Ein Screenreader liest das so vor. Das erledigt sich, wenn der Schritt nach Gutachten 1 und 2 umgebaut wird.

6.5 Kann: Die Namen der Seitenleistenknöpfe lauten für Screenreader „Konzept: Zerlegen2“, weil die Nummer mitgelesen wird. Vorschlag: Die Nummer mit aria-hidden versehen.

# 7 Differenzierung, Gemeinsames Lernen und Diagnostik

7.1 Stärke. Mit dem Aufbau in Stufen ist der Reiter ein gemeinsamer Lerngegenstand im Sinne des Gemeinsamen Lernens. Bei der Waage arbeitet die Klasse an Gleichungen mit zwei Boxen, und das Kind mit Förderbedarf Lernen arbeitet am selben Bild beim Ergänzen bis 10. Beide können sich anschließend gegenseitig ihr Bild erklären. Ich würde diesen Gedanken in einem Satz für Lehrkräfte sichtbar machen.

7.2 Sollte: Ein Standort-Check für die Diagnostik. Jede Stufe eines Konzepts ist eine mögliche Hürde, die man diagnostisch einordnen kann. Gerade bei Rechenschwäche und bei der Förderplanung fragt man: Bis zu welcher Stufe ist das Kind sicher? Vorschlag: pro Konzept ein kurzer Check mit einer Aufgabe pro Stufe. Er hört bei der ersten unsicheren Stufe auf und meldet „sicher bis Stufe 3, weiter bei Stufe 4“, mit Knopf direkt zu diesem Schritt. Das Ergebnis sollte man drucken oder notieren können, als Baustein für Förderplan, Lernstandsgespräch und die Begründung eines Nachteilsausgleichs. Teilen am Rechteck hat mit den Zufallsaufgaben und Fragen schon die Technik dafür.

7.3 Kann: Lehrkraft-Vorlage für Gruppen. In der Doppelsteckung (zwei Lehrkräfte in einer Klasse) zeigt die Tafel einen Schritt, und das Kind am Tablet arbeitet am Schritt seiner Stufe. Wenn sich ein Schritt per Link öffnen ließe (#kwa&s=2), könnte die Lehrkraft jedem Kind „seinen“ Einstieg als QR-Code geben. Das hängt mit der Übersicht aus Gutachten 1 (5.3) zusammen.

7.4 Kann: Fortschritt merken. Der Lernpfad speichert Fortschritt, die Konzepte nicht. Ein einfaches „Diesen Schritt habe ich verstanden“ pro Stufe, gespeichert im Gerät, gibt Kindern mit geringem Selbstwirksamkeitserleben ein sichtbares Ergebnis.

# 8 Zu den Gutachten 1 und 2

- Gutachten 2 (4.4) möchte zusätzlich die Lehrbuchbegriffe nennen. Dem stimme ich zu, wenn die einfachen Wörter zuerst kommen und das Fachwort in Klammern folgt. Umgekehrt verlieren Kinder mit Förderbedarf Sprache den Satzanfang.
- Gutachten 1 (5.5) und 2 (4.3) wünschen Vorhersagefragen und andere Beispiele. Für Kinder mit Förderbedarf gilt dabei: Höchstens drei Antworten, keine Zeitbegrenzung, Überspringen erlauben. So macht es krd bereits. Bei jeder Frage sollte man sie sich vorlesen lassen können (siehe Abschnitt 2).
- Gutachten 1 (4.3) möchte die Schritte in Klassenreihenfolge von oben nach unten zeigen. Aus sonderpädagogischer Sicht stimme ich zu. Dass der neue Schritt oben erscheint und alles andere nach unten rutscht, verwirrt Kinder mit Wahrnehmungs- und Aufmerksamkeitsproblemen. Für sie sollte der aktuelle Schritt an fester Stelle bleiben.

# 9 Priorisierte Liste

Muss
1. Vorlesen: Den Trenner „·“ in den Schrittüberschriften nicht als „mal“ lesen (alle Schritte in 9 Konzepten).
2. Vorlesen: Doppelpunkt nach Zahl oder Bruch nicht als „geteilt durch“ lesen (kbu 2 und 3, kzs 2, krm 1 und 5, kwa 4, kan 1, 3 und 4). Am besten die erklärenden Doppelpunkte im Text umformulieren.

Sollte
3. Vorlesen: ⁰ ¹ ⁷ bis ⁹ ⁻ ⁿ, Hochzahlen mit mehreren Ziffern und ½ umwandeln. Klassenangaben ohne Schrägstrich schreiben. Den Kernsatz vorlesbar machen. Einen automatischen Vorlese-Selbsttest einbauen.
4. Wortspeicher mit antippbaren Fachwörtern in allen neun Konzepten. Fehlende Einträge im Wörterbuch ergänzen (Übertrag, Distributivgesetz, Quadrant, Steigungsdreieck, Hochzahl, Probe, Achse, Punktefeld, Verschiebungspfeil).
5. Mehrdeutige Wörter ersetzen oder erklären: „günstig“ (kan), „Vier Viertel“ (kks), „verfeinern“ und „vergröbern“.
6. Neutrale Stufen statt Klassenangaben für Lernende, Klassen per Lehrkraft-Schalter.
7. Fünfergliederung in den Würfelreihen von kze. Bei kzs „Geteilt“ die Malaufgabe als schnelleren Weg zeigen. Waage mit Mengen statt Zahlkästchen, einmal eine geneigte Waage.
8. Farbe nicht als einziges Merkmal: Schraffur im Bruchraster (krm), Beschriftung der Start- und Zielpunkte (kzs), feste Stellenwertfarben in der ganzen App.
9. Pro Konzept eine Zeile „Mit den Händen“ mit Material.
10. Schülermodus ohne Sprungknöpfe in den Schritten, Kasten „Wo kommt das vor?“ zugeklappt.
11. Kurzerklärung im Konzept-Reiter durch „Nur meine Stufe“ ersetzen.
12. Handy: Konzeptname sichtbar machen, „Konzept:“ als Vorsatz streichen.
13. Tastatur und Screenreader: Fokus nach „Nächster Schritt“ setzen, neue Schritte per aria-live ansagen, Schrittüberschriften als h3.
14. Kontrast in abgeblendeten Schritten auf mindestens 4,5 : 1.
15. Standort-Check pro Konzept (eine Aufgabe pro Stufe) mit Ergebnis zum Drucken für Förderplan und Nachteilsausgleich.

Kann
16. Leitbild in krd ohne fertige Lösung, Leitbild in kze und kbu nicht gleich dem Bild von Schritt 1.
17. Sprungknöpfe auf dem Handy mindestens 44 px hoch (Regel html.phone .kgo prüfen).
18. Hinweis, wenn „Mitrechnen“ im Konzept keine Fragen hat.
19. Farbbedeutung einmal aussprechen („Die Breite ist immer blau“).
20. Koordinaten beim Vorlesen als „x gleich …, y gleich …“. Bildbeschriftungen bei Bedarf mitlesen.
21. Arbeitsvermerk aus dem aria-label in kks entfernen, Nummern der Seitenleiste mit aria-hidden versehen.
22. Bündeln interaktiv (zehn Würfel antippen werden zur Stange).
23. Direktlink auf einen Schritt (für QR-Codes im Gemeinsamen Lernen), Fortschritt „verstanden“ pro Stufe.
