# Gutachten 1: Mathematikdidaktik (Sek I)

Gutachter: Professor für Mathematikdidaktik, Schwerpunkt Grundvorstellungen, Darstellungswechsel, Spiralcurriculum.
Gegenstand: Reiter „Grundkonzepte“ in mathe-werkzeuge.html, Version 21.12.2026, Nr. 41.
Grundlage: Quelltext der zehn Konzepte und Ansicht mit Playwright am Desktop (1400×900) und auf dem Handy (390×844). Bei allen zehn Konzepten habe ich alle Schritte geöffnet und alle Sprungknöpfe geprüft. Ich habe einen Sprung samt Rückweg ausprobiert und nachgesehen, ob die Themenseiten zurück auf die Konzepte verweisen. Screenshots liegen in /tmp/didaktik/.

# 1 Gesamturteil

Der Reiter ist didaktisch gut gedacht. Er bildet das Spiralprinzip so ab, wie man es sich in einer Lehrkräftefortbildung wünschen würde: ein Kernsatz, ein Leitbild, dann dieselbe Idee in wachsender Abstraktion von der Grundschularithmetik bis zur Algebra. Besonders stark sind das Rechteckmodell, das durchgehend von 3 · 4 bis (a + b)² und bis zur Termdivision trägt, der Streifen mit Verfeinern und Vergröbern statt bloßer Rechenregeln und die Waage mit dem relationalen Gleichheitszeichen schon in Klasse 1. Gut ist auch die Herleitung von 2⁰ und 2⁻¹ durch fortgesetztes Halbieren (Permanenzprinzip). Alle 56 Sprungziele sind gültig, und Fehler im Skript gab es keine.

Die Schwächen liegen an drei Stellen. Erstens sind die Konzepte stark arithmetisch-algebraisch, die Leitideen Funktion, Geometrie und Daten fehlen fast ganz. Zweitens werden einige Darstellungen so umgedeutet, dass daraus Fehlvorstellungen entstehen können, ohne dass die App das anspricht. Drittens ist der Reiter nur in eine Richtung in die App eingebunden: Die Konzepte springen zu den Themen, aber kein Thema führt zu seinem Konzept zurück.

# 2 Auswahl, Art und Reihenfolge der 10 Konzepte

2.1 Unterschiedliche Arten von Konzepten. Die Liste mischt Darstellungsmittel (Zahlenstrahl, Rechteck, Streifen, Waage, Koordinatensystem) mit Denk- und Handlungsweisen (Zerlegen, Bündeln, Umkehren) und mit einer Rechenart (Potenzieren). Dagegen ist nichts einzuwenden, aber es sollte sichtbar sein. Vorschlag: Die Seitenleiste in zwei Gruppen teilen, „Bilder, mit denen ich denke“ (Zahlenstrahl, Rechteck mal, Rechteck geteilt, Streifen, Waage, Koordinatensystem) und „Wege, wie ich denke“ (Zerlegen, Bündeln, Umkehren, Potenzieren). Dann sehen die Lernenden, dass sie ein Bild mit einer Denkweise verbinden. Das ist der eigentliche Kern von Darstellungswechsel.

2.2 Reihenfolge in der Seitenleiste. In der Seitenleiste (KORD) steht „Teilen am Rechteck“ an Platz 1, und ein Klick auf den Reiter öffnet genau dieses Konzept. Im Quelltext stehen die übrigen Konzepte aber in der Reihenfolge, in der man sie lernt, und dort beginnt die Liste mit Zerlegen (ORDER). Teilen am Rechteck setzt Malnehmen am Rechteck (Platz 6) und Zerlegen voraus und reicht mit „Terme teilen“ bis zur Division durch (x + q), also bis in die Oberstufe. Als Einstieg ist es das schwierigste der zehn Konzepte. Vorschlag für die Reihenfolge: Zerlegen, Bündeln, Zahlenstrahl, Malnehmen am Rechteck, Teilen am Rechteck, Umkehraufgabe, Anteil am Streifen, Waage, Koordinatensystem und Vektor, Potenzieren. Die beiden Rechteck-Konzepte gehören direkt nebeneinander, weil das eine die Umkehrung des anderen ist.

2.3 Fehlende rote Fäden. Gemessen an den Leitideen des Kernlehrplans fehlen:
- Zuordnung und Veränderung (funktionaler Zusammenhang). Das ist die größte Lücke. Ein Faden könnte gehen von „je mehr, desto mehr“ (Klasse 5) über Tabelle, Graph und Term bei proportionalen Zuordnungen, Dreisatz und lineare Funktionen bis zu quadratisch und exponentiell. Im Moment springt „Steigung einer Geraden“ (kks, Klasse 8) zu „Lineare Gleichungssysteme“, weil die App kein Thema zu linearen Funktionen hat. Das sollte man an dieser Stelle offen sagen und als Lücke der App insgesamt festhalten.
- Verhältnis und Proportionalität (Doppelzahlenstrahl, Verhältnistabelle). Daran hängen Prozent, Maßstab, Steigung, Ähnlichkeit, Strahlensätze und Sinus und Kosinus als Seitenverhältnisse. Ohne diesen Faden bleibt der Prozent-Schritt in „Anteil am Streifen“ schwach (siehe 3.7).
- Geometrie: Messen (eine Einheit auslegen: Länge, Fläche, Volumen) und Abbilden (spiegeln, verschieben, drehen, vergrößern). Messen steckt nur nebenbei in Bündeln (m², dm²) und in Potenzieren (Würfel). Verschieben kommt in kks vor, aber nur als Vektor.
- Daten und Zufall: Vom Laplace-Anteil (kan, Schritt 7) ginge ein Faden zu relativer Häufigkeit und Häufigkeitsinterpretation. Dieser Faden fehlt.

Ich empfehle nicht, alle Lücken mit neuen Konzepten zu schließen. Wichtig ist ein elftes Konzept „Zuordnung und Veränderung“, eventuell mit dem Doppelzahlenstrahl als Leitbild, sodass Proportionalität mit abgedeckt ist. Die Geometrie-Lücke reicht als bewusste Grenze in einem Einleitungssatz des Reiters.

# 3 Die Konzepte im Einzelnen

3.1 Teilen am Rechteck (krd)
- Stark: Die Breite wird Stück für Stück so breit wie möglich gelegt. Das ist echte halbschriftliche Division und keine verkürzte schriftliche Division. Das Ausklammern macht die Höhe zum größten gemeinsamen Faktor und schlägt damit eine Brücke zu ggT. Probe und Überschlag sind gut.
- Grundvorstellungen: Die beiden Grundvorstellungen der Division, Aufteilen (wie oft passt 12 hinein) und Verteilen (auf 12 Reihen verteilen), werden nirgends genannt. Das Rechteck kann beide zeigen. Vorschlag: im Schritt „Aufgabe“ einen Satz ergänzen, „Wie viele 12er-Spalten passen hinein? Oder: Ich verteile 156 auf 12 Reihen.“
- Der Modus „Terme teilen“ (Polynomdivision) gehört in NRW nicht zum Kernlehrplan der Sek I. Er sollte als „Ausblick“ gekennzeichnet sein. Im Wo-kommt-das-vor-Kasten steht „Klasse 9/10: qgl, qum“ ohne diesen Hinweis.
- Der Wo-Kasten führt für Klasse 6 auch „Durch Brüche teilen“ auf. Gerade dort trägt das Rechteck kaum, dort braucht man das Aufteilen („Wie oft passt 1/4 in 3?“). Entweder einen eigenen Schritt dafür bauen oder den Sprung streichen.

3.2 Zerlegen (kze)
- Die Abfolge 10 zerlegen, über die 10, Stellenwerte, Malnehmen, Primfaktoren, Terme ist schlüssig.
- Der Faden endet in Klasse 7. Vorschlag für einen Schritt in Klasse 8/9: „Faktorisieren mit binomischen Formeln: x² + 6x + 9 = (x + 3)²“ (Sprung bin, qer). Vorschlag für einen Geometrie-Schritt in Klasse 5/6: „Flächen zerlegen und ergänzen“ (Sprung fla). Das ist eine zentrale Strategie für zusammengesetzte Flächen, Parallelogramm, Dreieck und Trapez.

3.3 Bündeln und Entbündeln (kbu)
- Muss: Im Schritt „Klasse 5 · Kommazahlen“ ist das Ganze plötzlich die Hunderterplatte, und die Stangen sind Zehntel. In den Schritten für Klasse 1 bis 3 war die Stange noch der Zehner. Diese Umdeutung ist eine bekannte Quelle für Fehler („0,1 ist eine Stange, also 10“). Sie muss ausdrücklich gesagt werden: „Jetzt ist die Platte das Ganze, 1 Einer. Eine Stange ist 1 Zehntel davon.“ Dasselbe gilt für den Schritt „Teilen mit Rest“.
- Die Reihenfolge der Klassen ist 5, 6, 5/6. Der Schritt „Größen umrechnen“ sollte vor „Teilen mit Rest“ stehen.
- Vorschlag für einen Schritt „Zeit: 60 statt 10“ (Sprung zeit). Die Gegenüberstellung mit einer nicht dezimalen Bündelung schärft den Begriff. Im selben Schritt ließe sich zeigen, dass bei Längen mit 10, bei Flächen mit 100 und bei Volumen mit 1000 gebündelt wird. Das verbindet den Faden mit Potenzieren.

3.4 Zahlenstrahl (kzs)
- Gut sind Verfeinern (Zehntel), Brüche und das Einschließen von Wurzeln.
- Bei den negativen Zahlen wird nur −3 + 5 gezeigt. Am Zahlenstrahl ist aber die Subtraktion einer negativen Zahl der eigentliche Prüfstein. Vorschlag für einen Schritt: „3 − (−2): Minus heißt umdrehen. Statt 2 nach links gehe ich 2 nach rechts.“
- Brüche und Dezimalzahlen sollten in einem Schritt an einer Doppelskala nebeneinanderstehen (oben 1/4, 1/2, 3/4, unten 0,25, 0,5, 0,75). Das ist der Darstellungswechsel, den der Streifen allein nicht leistet. Dabei Querverweis auf kan.

3.5 Umkehraufgabe (kum)
- Muss: Der Schritt „Klasse 9 · Quadrat und Wurzel“ (7² = 49, √49 = 7) springt zu „Quadratische Gleichungen“. Dort hat x² = 49 zwei Lösungen. Ohne einen Satz wie „Rückwärts gibt es hier zwei Zahlen: 7 und −7. Die Wurzel nennt nur die positive.“ wird die Fehlvorstellung gefestigt, die man in Klasse 9 abbauen will.
- Sollte: Ein Schritt „Prozent rückwärts“ in Klasse 7. Nach +20 % kommt man nicht mit −20 % zurück. Das ist die häufigste Fehlvorstellung beim vermehrten Grundwert und passt genau in diesen Faden (Sprung pdr).
- Kann: Logarithmus als Umkehrung des Potenzierens als Ausblick für Klasse 10 (Sprung exw), passend zum Faden Potenzieren.

3.6 Malnehmen am Rechteck (krm)
- Gut ist der durchgehende Bogen vom Punktefeld bis zur binomischen Formel.
- Sollte: Uneinheitliche Sprache. Der Kernsatz sagt „Breite mal Höhe“, aber im Punktefeld sind 3 · 4 „3 Reihen mit je 4“. Die erste Zahl ist dort die Höhe. Auch Teilen am Rechteck arbeitet mit „Fläche : Höhe = Breite“. Vorschlag: überall „Höhe mal Breite“, dann stimmen Bild, Malnehmen und Teilen überein.
- Sollte: Beim Schritt „Klasse 6 · Brüche“ fehlt die zweite Grundvorstellung, „2/3 von 3/4“. Dazu ein Satz: „Malnehmen mit einem Bruch kleiner als 1 macht kleiner.“ Diese Fehlvorstellung („Mal macht immer größer“) ist der Hauptgrund, warum es in Klasse 6 überhaupt einen Grundvorstellungswechsel gibt.
- Der letzte Schritt „Klasse 3 bis 10 · Rückwärts: Teilen“ steht nach Klasse 8 und bricht damit die Reihenfolge nach Klassen. Er wäre besser als Querverweis unter dem Kernsatz aufgehoben.
- Kann: Schritt „Klasse 6: Quader, Volumen = Fläche mal Höhe“ als Übergang zu den Kubikzahlen in kpo.

3.7 Anteil am Streifen (kan)
- Verfeinern und Vergröbern als Grundvorstellung von Erweitern und Kürzen ist vorbildlich.
- Sollte: Der Schritt „Klasse 7 · Prozent“ zeigt einen Streifen mit 4 Teilen und „75 %“, aber weder 200 € noch 150 €. Damit geht der eigentliche Gewinn des Prozentstreifens verloren: oben die Prozentskala (0 bis 100 %), unten die Größenskala (0 bis 200 €). Mit Doppelskala wird der Streifen zum Werkzeug für Grundwert, Prozentwert und Prozentsatz.
- Es fehlen die Grundvorstellungen „Anteil einer Größe“ (3/4 von 12 €) und „Bruch als Ergebnis einer Division“ (3 : 4 = 3/4, Querverweis auf krd) sowie Brüche größer als 1 (5/4 braucht zwei Streifen). Mindestens die Division sollte als Schritt für Klasse 6 dazukommen.
- Der Schritt Wahrscheinlichkeit zeigt nur das Laplace-Modell. Als Anschluss für später: „Bei 100 Würfen etwa 75-mal“, die Häufigkeitsinterpretation.

3.8 Waage (kwa)
- Das relationale Gleichheitszeichen in Klasse 1 ist genau richtig.
- Sollte: In „Die Box“ und „Mehrere Boxen“ sieht man nur die Anfangswaage. Gerade die Handlung („auf beiden Seiten 3 wegnehmen“) bleibt unsichtbar. Vorschlag: zwei Waagen nebeneinander, vorher und nachher, die weggenommenen Gewichte durchgestrichen.
- Sollte: Die Grenzen des Modells benennen. Negative Zahlen und x − y lassen sich auf der Waage nicht legen. Im Schritt „Zwei Waagen“ steht die zweite Gleichung x − y = 2 nur als Überschrift über der ersten Waage. Ein ehrlicher Satz dazu: „Hier hilft die Waage nicht mehr, wir rechnen mit den Termen weiter.“
- In der Reihenfolge steht Klasse 8 (Zwei Waagen) vor Klasse 7 bis 9 (Gleichwertige Terme). Besser umgekehrt.
- Kann: Ungleichung als Waage, die sich neigt.

3.9 Koordinatensystem und Vektor (kks)
- Muss: Der Schritt „Ab Klasse 10 · Vektoren im Raum“ ist sachlich verfrüht. In G9 NRW gehören Vektoren in die Oberstufe (Q-Phase). Außerdem passt das Bild nicht zum Text: Es zeigt ein ebenes Koordinatensystem mit der Beschriftung (2|3|1), ohne z-Achse. Vorschlag: als „Ausblick Oberstufe“ kennzeichnen und eine Schrägbild-Darstellung mit drei Achsen zeigen, oder den Schritt streichen. Der Sprung zum Satz des Pythagoras passt hier nicht.
- Sollte: Für Punkt und Pfeil wird dieselbe Schreibweise verwendet, A(4|3) und „der Pfeil (3|1)“. Das fördert die Verwechslung von Ort und Verschiebung. Vorschlag: Pfeile immer mit Pfeilzeichen schreiben, etwa „Pfeil →(3|1)“, oder ab Klasse 9 in Spaltenschreibweise. Dazu eine feste Farbe, die nur für Pfeile gilt.
- Sollte: Falsche Sprungziele. „Verschieben mit einem Pfeil“ springt zu „Negative Zahlen“, „Pfeile hintereinander“ zu „Lineare Gleichungssysteme“, „Vom Zahlenstrahl zum Gitter“ zu „Darstellungsformen: Umfragen und Diagramme“. Diese Ziele haben mit dem Schritt wenig zu tun. Lieber keinen Knopf als einen irreführenden. Im Wo-Kasten steht deshalb auch „Lineare Gleichungssysteme“ zweimal.

3.10 Potenzieren (kpo)
- Gut sind „2³ ist nicht 2 · 3“, Kubikzahlen in Schichten, Potenzgesetze durch Abzählen der Faktoren und die negative Hochzahl, die klein macht und nicht negativ.
- Muss: Im Schritt „Klasse 5/6 · Zehnerpotenzen“ steht über dem Bild „10² · 10¹ · 10⁰“. Das liest sich als Produkt (= 1000), gemeint ist aber eine Aufzählung. Besser: „10² = 100, 10¹ = 10, 10⁰ = 1“ oder „Platte, Stange, Würfel“.
- Die wissenschaftliche Schreibweise 4,5 · 10⁶ in Klasse 5/6 ist früh. Ich würde sie als eigenen Schritt in Klasse 8 setzen, dann auch mit kleinen Zahlen (3 · 10⁻³). Erst dann sind negative Hochzahlen bekannt.
- Kann: Querverweise auf Zerlegen (Primfaktoren) und Umkehraufgabe (Wurzel), weil die Schritte dort dieselbe Idee zeigen.

# 4 Abfolge über die Klassen

4.1 Klassenangaben passen nicht zum eigenen Lernpfad. Die Schritte nennen andere Klassen als die Gruppen des Lernpfads. Anteil steht im Konzept bei Klasse 5, im Lernpfad unter 6.1. Kommazahlen stehen bei Klasse 5, im Lernpfad unter 6.2 und 6.3. Prozent steht bei Klasse 7, im Lernpfad unter 6.7. Negative Zahlen stehen bei 6/7, im Lernpfad unter 6.4 „Muster und Figuren“, wobei die Gruppe selbst merkwürdig ist. Lehrkräfte und Lernende verlieren so die Orientierung. Vorschlag: die Klassenangaben aus der Gruppe des ersten Sprungziels ableiten oder abgleichen. Abweichungen nur dort, wo das Konzept bewusst früher anbahnt, und dann als „Vorbereitung“ benennen.

4.2 Das Gewicht der Sek I. Bei Zerlegen, Bündeln, Umkehraufgabe und Waage liegen drei bis vier von sechs bis acht Schritten in der Grundschule. Für den Einsatz im Gemeinsamen Lernen ist das richtig. Für den Gymnasialunterricht der Klassen 7 bis 10 werden die Fäden aber dünn. Die Ergänzungen in Abschnitt 3 (Faktorisieren, Prozent rückwärts, Subtraktion negativer Zahlen, Vorher-nachher-Waage) setzen genau dort an.

4.3 Reihenfolge beim Anzeigen. Mit „Alle Schritte zeigen“ steht der neueste Schritt oben. Im Konzept liest man den roten Faden deshalb von Klasse 10 rückwärts bis Klasse 1, und Klasse 1 steht ganz unten. Für Erklär-Themen ist diese Stapelung sinnvoll, für einen Spiralfaden nicht. Vorschlag: im Konzept-Reiter in Klassenreihenfolge von oben nach unten anzeigen. Die Zusammenfassung „Der rote Faden“ kann dann zuerst kommen, als Inhaltsverzeichnis mit Sprungmarken zu den Schritten.

# 5 Einbindung in die App

5.1 Der Rückweg fehlt. Sprünge von Konzept zu Thema funktionieren: Der Modus wechselt zu „Erklären“, und die Leiste „Zurück zu: Konzept …“ erscheint. Umgekehrt nennt keine Themenseite ihr Grundkonzept. Geprüft habe ich mul, bin, aeq, anv, pot, neg, tv, pfz und stell. Gerade dort entsteht aber der Bedarf, etwa wenn binomische Formeln nicht verstanden werden. Muss: Auf jeder Themenseite, die als Sprungziel vorkommt, ein Knopf „Grundkonzept: Malnehmen am Rechteck“. Die Daten dafür gibt es schon in den go-Listen, die Rückverweise lassen sich daraus automatisch erzeugen.

5.2 Beim Sprung am Desktop liegt die Zurück-Leiste teils unter der Kopfzeile, man sieht nur einen blassen Rest von „Zur…“ (Screenshot m_jump_1400.png). Diesen Punkt überlasse ich dem Layout-Gutachten. Didaktisch zählt, dass der Rückweg sichtbar bleibt.

5.3 Kein Zugang zum Ganzen. Beim Klick auf den Reiter öffnet sich direkt das erste Konzept. Es fehlt eine Übersicht, eine „Landkarte der roten Fäden“: zehn Zeilen (Konzepte) und Spalten nach Klassenstufe, jede Zelle ein Knopf zum Schritt. Für Lehrkräfte wäre das das wichtigste Planungswerkzeug, für Lernende in Klasse 8, die Lücken in Klasse 5 haben, der beste Einstieg. Diese Übersicht würde zugleich die Querbezüge zwischen den Konzepten sichtbar machen.

5.4 Die Konzepte sind kaum vernetzt. Knöpfe von Konzept zu Konzept gibt es nur zu Teilen am Rechteck. Dabei kommen dieselben Ideen in mehreren Konzepten vor: Wurzel (kzs, kum, kpo), Primfaktoren (kze, kpo), Zerlegen beim Malnehmen (kze, krm), Brüche (kzs, kan, krm). Vorschlag: unter jedem Kernsatz eine Zeile „Verwandte Konzepte“.

5.5 Lernende tun wenig selbst. Nur Teilen am Rechteck hat Eingaben, Zufallsaufgaben, Quiz und Fragen vor dem nächsten Schritt. Die anderen neun Konzepte sind zum Zuschauen. Gerade an den Übergängen der Grundvorstellungen (Mal macht kleiner, Minus minus, Hochzahl 0) braucht es eine Vorhersage vor dem Aufdecken. Der Mechanismus dafür (Predict mit Fragen) ist im Code schon vorhanden. Sollte: pro Konzept mindestens die zwei oder drei Übergangsschritte mit einer Frage versehen, deren Antwort erst nach der Auswahl erscheint.

# 6 Priorisierte Liste

Muss
1. kum, Quadrat und Wurzel: die zweite Lösung −7 ansprechen (Sprung zu den quadratischen Gleichungen).
2. kbu, Kommazahlen und Teilen mit Rest: die Umdeutung „Platte = 1 Einer, Stange = 1 Zehntel“ ausdrücklich sagen.
3. kpo, Zehnerpotenzen: die Bildbeschriftung „10² · 10¹ · 10⁰“ durch eine Aufzählung ersetzen.
4. kks, Vektoren im Raum: als Ausblick Oberstufe kennzeichnen und das Bild mit z-Achse versehen, oder den Schritt streichen.
5. Rückverweise von den Themenseiten auf ihre Grundkonzepte.
6. Reihenfolge in der Seitenleiste: Teilen am Rechteck direkt hinter Malnehmen am Rechteck, Einstieg mit Zerlegen.

Sollte
7. Einheitlich „Höhe mal Breite“ in krm, krd und im Punktefeld.
8. kan, Prozent mit Doppelskala (% und €), dazu ein Schritt „Bruch als Division“.
9. krm, Brüche: die Vorstellung „von“ ergänzen und „Mal macht nicht immer größer“.
10. kwa: Vorher-nachher-Waage für die Umformung, Grenzen des Modells nennen.
11. kks: Pfeile anders schreiben als Punkte, falsche Sprungziele entfernen (neg, lgs, dst).
12. Klassenangaben mit den Gruppen des Lernpfads abgleichen, Reihenfolge der Klassen innerhalb jedes Konzepts (kbu, kwa, krm) richten.
13. Im Konzept-Reiter die Schritte in Klassenreihenfolge von oben nach unten zeigen.
14. Ein elftes Konzept „Zuordnung und Veränderung“, eventuell mit Doppelzahlenstrahl, sodass Proportionalität abgedeckt ist.
15. Vorhersagefragen an den Übergängen der Grundvorstellungen in allen Konzepten.
16. kzs: Subtraktion negativer Zahlen und Doppelskala Bruch und Dezimalzahl. kum: Prozent rückwärts.
17. krd: Aufteilen und Verteilen benennen, „Terme teilen“ als Ausblick kennzeichnen.

Kann
18. Übersichtsseite „Landkarte der roten Fäden“ als Startseite des Reiters.
19. Konzepte in zwei Gruppen ordnen, Darstellungen und Denkweisen. Zeile „Verwandte Konzepte“.
20. Weitere Schritte: kze Flächen zerlegen und Faktorisieren, kbu Zeit (60) und Einheiten 10, 100, 1000, krm Quader, kum Logarithmus, kwa Ungleichung, kpo wissenschaftliche Schreibweise erst in Klasse 8.
21. Im Einleitungssatz des Reiters sagen, dass Geometrie und Daten bewusst nur am Rand vorkommen.
