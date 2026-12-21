# Gutachten 2: Mathematiklehrer (Gymnasium NRW, Sek I und II)

Gutachter: Mathematiklehrer am Gymnasium in NRW, Vorsitz der Fachkonferenz, Erfahrung mit Kernlehrplan G9, Klassenarbeiten und Unterricht an der digitalen Tafel.
Gegenstand: Reiter „Grundkonzepte“ in mathe-werkzeuge.html, Version 21.12.2026, Nr. 41.
Grundlage: Quelltext aller zehn Konzepte. Ansicht mit Playwright am Desktop (1400×900, alle Schritte offen) und auf dem Handy (390×844). Alle Beispiele habe ich nachgerechnet und alle Bildbeschriftungen mit dem Text verglichen. Für „Teilen am Rechteck“ habe ich die Rechenfunktionen der App direkt aufgerufen: 5188 Divisionen mit ganzen Zahlen, dazu Kommazahlen, Ausklammern (alle m, n von 1 bis 30) und Terme teilen. Screenshots und Prüfskripte liegen in /tmp/mathelehrer/.
Gutachten 1 (Didaktik) habe ich gelesen. Was dort steht, wiederhole ich nicht. Wo ich widerspreche oder ergänze, sage ich das.

# 1 Gesamturteil

Fachlich ist der Reiter sauber gearbeitet. Ich habe kein falsch gerechnetes Beispiel gefunden. Alle Zahlen in Text und Bild stimmen überein, etwa im Malkreuz 13 · 24, im Rechteck 1,3 · 2,4, im Bruchraster 2/3 · 3/4, beim Steigungsdreieck oder bei der verschobenen Parabel. Der Rechenkern von „Teilen am Rechteck“ lieferte in allen 5188 Fällen Quotient und Rest richtig. Für eine Fachkollegin ist das die wichtigste Nachricht: Sie kann die Bilder ohne Nachrechnen zeigen.

Bevor ich den Reiter in der Fachkonferenz empfehlen würde, muss noch Folgendes geändert werden:
- eine fachlich falsche Aussage im Überschlag beim Teilen von Kommazahlen,
- einige ungenaue oder vom Lehrbuch abweichende Fachbegriffe (Teiler statt Divisor, Zahlenstrahl statt Zahlengerade, Hochzahl ohne Exponent),
- Klassenstufen, die nicht zum Kernlehrplan G9 oder zum Lehrplan der Grundschule passen,
- einige Bilder, die an der Tafel zu klein sind.

# 2 Fachliche Prüfung der Konzepte (nur neue Punkte)

2.1 Teilen am Rechteck (krd)
- Muss, fachlich falsch: Der Überschlag im Modus „Kommazahlen teilen“ rundet nur den Dividenden auf eine ganze Zahl. Danach steht immer „Das passt ungefähr“. Geprüft: Bei 0,5 : 2 zeigt die App „ca. 1 : 2 ≈ 0,5. Das passt ungefähr zu 0,25.“ Bei 1,4 : 7 käme „ca. 1 : 7 ≈ 0,1“ heraus, das Ergebnis ist 0,2. Beide Male liegt der Überschlag um den Faktor 2 daneben, und die App sagt trotzdem, dass es passt. Damit lernt man genau das Falsche über Überschläge. Vorschlag: einen Überschlag mit passenden Zahlen machen, die sich leicht teilen lassen (1,4 : 7 ≈ 14 Zehntel : 7 = 2 Zehntel). Wenn das nicht geht, den Überschlag erst ab einem Dividenden von 2 zeigen und den Satz „passt ungefähr“ nur ausgeben, wenn die Abweichung tatsächlich klein ist. Die Zufallsaufgaben treffen das Problem nicht, weil sie immer Dividenden ab 2 erzeugen. Eigene Eingaben treffen es aber.
- Sollte: Das Eingabefeld heißt „Höhe (Teiler)“, der Wortspeicher hat „Teiler“ und „Ergebnis“. In der Sek I ist „Teiler“ für die Teilbarkeitslehre reserviert. Bei 161 : 12 ist 12 gerade kein Teiler von 161. Die übrige App sagt richtig Dividend, Divisor und Quotient (Divisor kommt 13-mal vor). Vorschlag: „Höhe (Divisor)“, „Fläche (Dividend)“, „Breite (Quotient)“, und so auch in den Wortspeicher.
- Sollte: Der Kernsatz „Teilen heißt: Fläche und Höhe sind bekannt, ich suche die Breite“ klingt wie eine Definition, ist aber ein Modell. Besser: „Am Rechteck heißt Teilen: …“.
- Kann: Bei einem Rest fehlt in der Zeile „Halbschriftlich“ die linke Seite („120 : 12 + 36 : 12 = 10 + 3 = 13, Rest 5“). An der Tafel würde ich schreiben: „161 : 12 = 13 Rest 5, denn 161 = 120 + 36 + 5“.
- Kann: Im Modus „Terme teilen“ gibt es gültige Eingaben, für die nur „Bitte kleine positive Zahlen eingeben“ erscheint, etwa (x² + 30x + 209) : (x + 11). Grund ist die Grenze c ≤ 200. Die Meldung sollte die Grenze nennen.

2.2 Zerlegen (kze)
- Sollte: Klasse 7, „Terme zerlegen“: Der Satz „Die Fläche wird in Höhe und Breite zerlegt“ ist schief. Die Summe 6x + 18 wird als Produkt geschrieben. Die Fachwörter, unter denen die Lernenden das im Buch finden, fehlen: „ausklammern“ und „faktorisieren“. Vorschlag: „Ich schreibe die Summe 6x + 18 als Produkt: 6 · (x + 3). Das heißt Ausklammern.“ An dieser Stelle wird zum ersten Mal multiplikativ statt additiv zerlegt. Das sollte ein Satz ansprechen, denn die Schritte für die Klassen 1 bis 3 zerlegen in Summanden.

2.3 Bündeln und Entbündeln (kbu)
- Sollte: Klasse 5, „Kommazahlen“: Die Rechnung 2,3 − 0,5 wird angefangen, aber nicht zu Ende gerechnet. Es fehlt: „Dann habe ich 1 Einer und 13 Zehntel. 13 − 5 = 8 Zehntel. Also 2,3 − 0,5 = 1,8.“ Das Bild (1 Einer zu 10 Zehntel) passt zwar zu 2,3, zeigt aber nur das Tauschen.
- Sollte: Klasse 6, „Teilen mit Rest“: Im selben Schritt stehen „7 : 2 = 3, Rest 1“ und „7 : 2 = 3,5“. Beides mit Gleichheitszeichen, das ist ein Widerspruch. Er wird in Klasse 6 gern bemerkt, und zu Recht: „7 : 2 = 3 R 1“ ist keine Gleichung, sonst wäre auch 10 : 3 = 7 : 2. Vorschlag: „7 : 2: 3 Einer, es bleibt 1 Einer übrig. Ich tausche … Also 7 : 2 = 3,5.“ Der Titel „Teilen mit Rest“ passt außerdem nicht, denn am Ende bleibt kein Rest. Besser: „Den Rest weiter teilen“.
- Kann: Klasse 5/6, „Größen umrechnen“: Im Bild steht nur eine Hunderterplatte mit „1 m² = 100 dm²“. Ein Hinweis im Bild, „1 Kästchen = 1 dm²“, würde zeigen, was hier gebündelt wird.

2.4 Zahlenstrahl (kzs)
- Sollte, Fachbegriff: Im Schritt „Negative Zahlen“ reicht die Darstellung von −5 bis 5. Das ist eine Zahlengerade und kein Zahlenstrahl. Die Lehrwerke in NRW machen genau an dieser Stelle den Wechsel des Begriffs, und Klassenarbeiten fragen danach. Das Wort „Zahlengerade“ kommt in der App nicht vor. Vorschlag: „Der Zahlenstrahl wird nach links verlängert. Jetzt heißt er Zahlengerade.“
- Kann: Der Kernsatz „Weiter rechts heißt größer“ trägt auch bei negativen Zahlen. Ein Satz wie „−5 liegt links von −2, also ist −5 kleiner“ wäre ein Gewinn, weil viele hier Fehler machen.
- Kann: „Wurzeln einschließen“ ist ein einzelner Schritt. Der Name Intervallschachtelung, unter dem das Verfahren im Buch steht, verlangt mindestens eine zweite Stufe (1,41 < √2 < 1,42).

2.5 Umkehraufgabe (kum)
- Sollte: Klasse 3/4, „Probe beim Teilen“: Im Pfeilbild steht „13 R 5“ als Zahl im Kasten, und der Pfeil „· 12, + 5“ wird darauf angewendet. „13 R 5 mal 12“ ist aber kein Term. Vorschlag: zwei Pfeile hintereinander zeichnen, 13 → (· 12) → 156 → (+ 5) → 161 und rückwärts 161 → (− 5) → 156 → (: 12) → 13. Dann sieht man auch, dass die Umkehrung die Reihenfolge der Schritte umdreht. Gerade das ist der fachliche Kern dieses Konzepts.

2.6 Malnehmen am Rechteck (krm)
- Sollte: Die Rechtecke haben kein Einheitsraster. Das Leitbild „3 · 4 = 12“ zeigt ein einfarbiges Rechteck im Seitenverhältnis von etwa 3 : 1, nicht 4 : 3. Dass die Fläche 12 ist, sieht man nur an der Beschriftung. „Malnehmen ist Fläche“ wird aber erst einsichtig, wenn man die 12 Einheitsquadrate zählen kann. Vorschlag: Für Leitbild und Grundschulschritte ein Kästchenraster in richtigen Proportionen zeichnen, wie es das Bruchraster in Klasse 6 und das Quadrat in Potenzieren schon tun. Ab Klasse 3/4 (13 · 24) ist die schematische Darstellung in Ordnung.
- Kann: „Malkreuz“ heißt in der Grundschule die Tabelle mit dem Malkreuz-Schema. Das Bild zeigt das Rechteck- oder Flächenmodell. Ich würde beides nebeneinander zeigen oder den Schritt „Malkreuz am Rechteck“ nennen.
- Kann: Im Schritt Distributivgesetz steht „a · b“, im Schritt binomische Formel „ab“. Ein Satz „ab ist die Kurzform von a · b“ verhindert Rückfragen.
- Zu Gutachten 1, Punkt 3.6 („Höhe mal Breite“ überall): Ich stimme zu, dass Bild und Sprache übereinstimmen müssen. Eine feste Reihenfolge der Faktoren würde ich aber nicht festschreiben. Im Lehrbuch steht A = a · b, „Länge mal Breite“. Besser ist ein Satz unter dem Kernsatz: „Ob Höhe mal Breite oder Breite mal Höhe: Die Fläche ist gleich (Kommutativgesetz).“ Wichtig ist nur, dass innerhalb eines Bildes Text und Beschriftung zusammenpassen.

2.7 Anteil am Streifen (kan)
- Sollte: Klasse 6, „Plus und Minus“: Das Bild zeigt drei getrennte Streifen 1/4, 2/4 und 3/4. Den Schritt, auf den es ankommt, zeigt es nicht: Aus 1/2 werden 2/4. Es fehlt ein Halbe-Streifen über dem 2/4-Streifen. Im Ergebnisstreifen 3/4 sind alle Teile gleich gefärbt, sodass man nicht sieht, dass er aus dem einen Viertel (blau) und den zwei Vierteln (grün) besteht. Vorschlag: Im Ergebnisstreifen die Farben der Summanden übernehmen und einen Halbe-Streifen ergänzen. Der Titel verspricht außerdem Minus, ein Minusbeispiel fehlt.
- Sollte: „Wahrscheinlichkeit“: Der Streifen ist mit „P“ beschriftet. Fachlich gehört zu einer Wahrscheinlichkeit immer ein Ereignis, P(E) oder P(rot). Ein Zufallsexperiment wird nicht genannt. Vorschlag: „Glücksrad mit 4 gleich großen Feldern, 3 davon rot: P(rot) = 3/4.“ Den Begriff Laplace-Experiment, unter dem der Schritt im Buch steht, sollte man nennen.

2.8 Waage (kwa)
- Kann: „Zwei Waagen“ nennt das Gleichungssystem x + y = 10 und x − y = 2, aber nicht die Lösung (x = 6, y = 4). Bei allen anderen Gleichungen im Konzept steht die Lösung. Ich würde sie ergänzen, mit Probe an beiden Gleichungen.
- Kann: Die Fachwörter fehlen. Die „Box“ ist im Buch die Variable, „gleichwertig“ heißt dort „äquivalent“, „auf beiden Seiten wegnehmen“ heißt Äquivalenzumformung. Jeweils ein Klammerzusatz genügt.

2.9 Koordinatensystem und Vektor (kks)
- Muss, Ergänzung zu Gutachten 1 (dort nur zu „Vektoren im Raum“): Nicht nur der Raumschritt liegt außerhalb der Sek I. Vektoren, Vektoraddition und das Wort „Vektor“ gehören im Kernlehrplan G9 insgesamt in die Oberstufe. Der Schritt „Klasse 7/8 · Pfeile hintereinander (Vektoren addieren)“ und der Kernsatz („Das ist ein Vektor“) geben eine Klassenstufe an, die es im Lehrplan so nicht gibt. In der Sek I kommen Verschiebungen vor (Abbildungen, Klasse 5/6) und das Steigungsdreieck (Klasse 8). Vorschlag: in der Sek I von „Verschiebungspfeil“ sprechen, das Addieren von Pfeilen als „Ausblick“ kennzeichnen und „Vektor“ erst dort einführen.
- Sollte: Der Kernsatz sagt „erst nach rechts (x), dann nach oben (y)“. Für B(−3|2) stimmt das nicht, dort geht es nach links. Genauer wäre: „Die erste Zahl (x-Koordinate) sagt, wie weit nach rechts oder links, die zweite (y-Koordinate), wie weit nach oben oder unten.“ Die Wörter x-Koordinate, y-Koordinate und Ursprung fehlen im ganzen Konzept.
- Sollte: Klasse 8, „Steigung“: „Das Steigungsdreieck ist der Pfeil (1|2)“ ist fachlich ungenau. Das Dreieck hat die Katheten 1 und 2. Vorschlag: „Im Steigungsdreieck gehe ich 1 nach rechts und 2 nach oben. Steigung m = 2 : 1 = 2.“ Das m nennen, weil es in y = mx + n so heißt.
- Sollte: Klasse 9/10, „Graphen verschieben“: Die Normalparabel ist nicht gezeichnet, nur die verschobene. Damit sieht man gerade die Verschiebung nicht. Vorschlag: y = x² gestrichelt dazuzeichnen. Schreibweise: S(0|0) wird zu S′(2|1), und die Form y = (x − 2)² + 1 als Scheitelpunktform benennen. Dieses Wort benutzt die übrige App 57-mal.
- Kann: Im Bild überdecken sich Beschriftungen, etwa „y“ und „5“ an der y-Achse oder „(2|1)“ und die x-Achse. Das gehört zum Layout-Gutachten.

2.10 Potenzieren (kpo)
- Sollte, Ergänzung zu Gutachten 1: Hochzahl 0 kommt vor, bevor sie erklärt wird. In Klasse 5/6 steht schon „10⁰ = 1 ein Würfel“, in Klasse 7/8 neben dem Baum „2⁰ = 1“. Hergeleitet wird 2⁰ = 1 aber erst im Schritt für Klasse 9. Für Klasse 5 würde ich 10⁰ weglassen, also „Platte 100 = 10², Stange 10 = 10¹, Würfel 1“. Im Baum würde ich mit 2¹ = 2 beginnen oder „Start: 1“ schreiben.
- Sollte: Potenzgesetze: Der Satz „Die Basis bleibt, die Hochzahlen werden addiert“ ohne die Bedingung „bei gleicher Basis“ führt in Klassenarbeiten zu 2³ · 3² = 6⁵. Vorschlag: „Bei gleicher Basis werden die Hochzahlen addiert. 2³ · 3² kann ich so nicht zusammenfassen.“
- Sollte, Fachbegriff: Der Reiter spricht nur von „Hochzahl“. Im Buch steht ab Klasse 8/9 „Exponent“, die übrige App benutzt das Wort 26-mal. Vorschlag: einmal im ersten Schritt „Hochzahl (Exponent)“ und ab den Potenzgesetzen „Exponent“.
- Kann: Bei der negativen Hochzahl fehlt die Regel, die man in der Klassenarbeit anwendet: 2⁻ⁿ = 1/2ⁿ, also 2⁻² = 1/4. Im Text steht „½“ als Sonderzeichen, sonst setzt die App Brüche mit Bruchstrich. Beides vereinheitlichen.

# 3 Klassenstufen

Abgleich mit dem Kernlehrplan G9 (2019) und dem Lehrplan der Grundschule NRW, ergänzend zu Gutachten 1, Abschnitt 4.1. Wo die Verteilung in der Schule über den schulinternen Lehrplan läuft, gebe ich die übliche Lage in den G9-Lehrwerken an. Sie sollte vor dem Einsatz mit dem eigenen schulinternen Lehrplan verglichen werden.

| Konzept, Schritt | App | Befund | Vorschlag |
|---|---|---|---|
| kum Probe beim Teilen (161 : 12), krd Wo-Kasten „Klasse 3/4“ mit 156 : 12 | 3/4 | In der Grundschule wird nur durch einstellige Zahlen geteilt, die schriftliche Division ist dort nicht verbindlich. Zweistellige Divisoren kommen am Gymnasium in Klasse 5. | „Klasse 5“ oder ein Grundschulbeispiel mit einstelligem Divisor (z. B. 84 : 6) |
| kzs Geteilt: rückwärts springen | 3 | Bei kum steht Teilen in Klasse 2 (Einmaleins). Das ist ein Widerspruch innerhalb des Reiters. | „Klasse 2“ |
| kzs Zahlen finden (bis 100) | 1/2 | Der Zahlenraum bis 100 gehört in Klasse 2. | „Klasse 2“ oder das Bild in Klasse 1 bis 20 |
| kks Pfeile hintereinander, Kernsatz Vektor | 7/8 | nicht im Kernlehrplan Sek I | „Ausblick“ |
| kan Wahrscheinlichkeit (Laplace) | 8 bis 10 | in den G9-Lehrwerken meist Klasse 7 oder 8, mehrstufige Experimente später | „Klasse 7/8“ |
| kpo Immer wieder verdoppeln, Sprung exw | 7/8 | Exponentielles Wachstum steht in Klasse 10. | „Vorbereitung auf Klasse 10“ |
| kpo Potenzgesetze | 8/9 | meist Klasse 9/10, mit Zehnerpotenzen und wissenschaftlicher Schreibweise | „Klasse 9/10“ |
| kpo Zehnerpotenzen mit 10⁰ | 5/6 | Hochzahl 0 erst ab Klasse 9 | siehe 2.10 |

# 4 Brauchbarkeit im Unterricht an der Tafel

4.1 Bedienung. Die Bedienung im Klassenraum ist gut gelöst. Rechts gibt es einen großen grünen Knopf „Nächster Schritt“, dazu Vorlesen, Kurzerklärung und Neustart. Ein Konzept mit 6 bis 9 Schritten und dem Rundgang dauert in Klasse 7 bis 10 etwa 8 bis 12 Minuten, wenn man es vollständig zeigt. Für den Stundeneinstieg ist das zu lang, für einen Rückblick zu Beginn einer neuen Reihe passt es. Was fehlt, ist der direkte Einstieg bei der eigenen Klassenstufe. In Klasse 9 will ich nicht sechs Grundschulschritte weiterklicken müssen, bevor „Quadrat und Wurzel“ kommt. Vorschlag: Die Zeilen im Rundgang „Der rote Faden“ anklickbar machen. Das ergänzt Gutachten 1, Punkt 4.3 und 5.3. Zusätzlich ein Schalter „ab Klasse …“, der die früheren Schritte zusammenklappt.

4.2 Bildgrößen an der Tafel. Am Desktop (1400 px Breite) gemessen sind die Koordinatenbilder in kks nur 183 bis 310 px breit, mit Achsenzahlen in kleiner Schrift. Das Punktefeld 3 · 4 in krm ist 149 × 110 px groß, das 7 · 6-Feld 198 × 208 px. Zahlenstrahl, Rechteck und Streifen haben dagegen 540 bis 640 px. Auf einer 75-Zoll-Tafel sind die kleinen Bilder ab der dritten Reihe nicht mehr lesbar. Gerade bei Koordinaten muss man aber genau ablesen. Vorschlag: Koordinatenbilder und Punktefelder auf dieselbe Breite bringen wie die Rechteckbilder, Achsenzahlen mindestens so groß wie der Fließtext.

4.3 Feste Beispiele. Außer bei krd sind alle Beispiele fest vorgegeben. Wer das Konzept zweimal zeigt oder üben lassen will, sieht immer dieselben Zahlen. Für die Tafel würde ich mir bei den rechnenden Schritten einen Knopf „anderes Beispiel“ wünschen, etwa bei Kernaufgaben, Malkreuz, Bruchaddition, Verschieben oder den Potenzgesetzen. Gutachten 1 (5.5) zielt auf Vorhersagefragen, hier geht es um Variation durch die Lehrkraft.

4.4 Anschluss an das Lehrbuch. Die Schritte sprechen bewusst einfach („Box“, „Hochzahl“, „Pfeil“, „Teiler“, „Zahlenstrahl“, „verfeinern“). Für das Gemeinsame Lernen ist das richtig. Lernende im Regelunterricht finden die Begriffe aber im Buch und in der Klassenarbeit unter anderen Namen. Vorschlag mit wenig Aufwand: pro Schritt eine Zeile „Im Buch heißt das:“, zum Beispiel Variable, Exponent, Verschiebungspfeil, Divisor, Zahlengerade, Erweitern, Ausklammern, äquivalente Terme, Scheitelpunktform, Laplace-Experiment. Damit ist die Brücke zum Lehrbuchkapitel geschlagen, ohne den einfachen Text aufzugeben.

4.5 Hefteintrag. Was eine Fachkollegin nach der Präsentation braucht, ist ein Merkkasten fürs Heft: Kernsatz, Leitbild und das Beispiel ihrer Klassenstufe. Eine Druck- oder Exportansicht pro Schritt gibt es nicht. Kann.

4.6 Nebenbefund. Im statischen Titel der Datei (Zeile 13) steht „Nr. 21“, angezeigt wird „Nr. 41“. Das gehört zum Lektorat.

# 5 Zu Gutachten 1

- Ich stimme den Muss-Punkten 1 bis 4 zu. Bei Punkt 4 (kks) gehe ich weiter, siehe 2.9.
- Zur Reihenfolge der Arbeit: Gutachten 1 schlägt ein elftes Konzept und mehrere neue Schritte vor. Aus Sicht der Fachkonferenz würde ich zuerst die vorhandenen zehn Konzepte fachlich und begrifflich bereinigen und erst danach erweitern. Eine Kollegin, die beim ersten Ausprobieren „7 : 2 = 3 Rest 1 = 3,5“ oder „Vektoren Klasse 7/8“ liest, setzt den Reiter sonst nicht mehr ein.
- Zu 3.6 (Höhe mal Breite) siehe 2.6: Ich stimme zu, mit der Einschränkung, dass statt einer festen Reihenfolge das Kommutativgesetz ausgesprochen wird.

# 6 Priorisierte Liste

Muss
1. krd, Kommazahlen: Der Überschlag behauptet bei kleinen Dividenden „passt ungefähr“, obwohl er um den Faktor 2 danebenliegt (0,5 : 2, 1,4 : 7). Überschlag mit passenden Zahlen oder erst ab einem Dividenden von 2, und „passt“ nur bei kleiner Abweichung.
2. kks: Vektoraddition und das Wort „Vektor“ im Kernsatz als Ausblick Oberstufe kennzeichnen, nicht „Klasse 7/8“. In der Sek I von Verschiebungspfeil sprechen.
3. kbu, Teilen mit Rest: Den Widerspruch „7 : 2 = 3, Rest 1“ und „7 : 2 = 3,5“ mit Gleichheitszeichen auflösen. Titel „Den Rest weiter teilen“.
4. Klassenstufen nach Abschnitt 3 korrigieren, vor allem Division durch zweistellige Zahlen nicht in Klasse 3/4 und Division einheitlich in Klasse 2.

Sollte
5. krd: Divisor statt Teiler, dazu Dividend und Quotient, im Eingabefeld und im Wortspeicher.
6. kzs: Zahlengerade bei negativen Zahlen einführen.
7. kpo: Hochzahl 0 nicht vor Klasse 9 benutzen (10⁰ in Klasse 5/6, 2⁰ im Baum). Potenzgesetz nur „bei gleicher Basis“. „Exponent“ einführen.
8. kks: Kernsatz für negative Koordinaten richtig fassen, x-Koordinate, y-Koordinate und Ursprung nennen. Steigungsdreieck genau beschreiben und m nennen. Normalparabel gestrichelt mitzeichnen, S → S′ und Scheitelpunktform.
9. kum: Pfeilbild „13 R 5“ durch zwei Pfeile ersetzen (· 12, + 5 und zurück − 5, : 12).
10. kan: Bei der Bruchaddition den Halbe-Streifen ergänzen und im Ergebnisstreifen die Farben der Summanden übernehmen, ein Minusbeispiel dazu. Bei der Wahrscheinlichkeit P(Ereignis) mit Zufallsexperiment und den Begriff Laplace.
11. kbu, Kommazahlen: Die Rechnung 2,3 − 0,5 = 1,8 zu Ende führen.
12. krm: Leitbild und Grundschulschritte mit Einheitsraster in richtigen Proportionen zeichnen.
13. kze, Klasse 7: von „ausklammern“ und „als Produkt schreiben“ sprechen.
14. Tafel: Koordinatenbilder und Punktefelder vergrößern.
15. Je Schritt eine Zeile „Im Buch heißt das:“ mit dem Fachbegriff.
16. Rundgang-Zeilen anklickbar machen oder Einstieg „ab Klasse …“.

Kann
17. krd: Zeile „Halbschriftlich“ bei Rest vollständig. Meldung bei „Terme teilen“ mit der echten Grenze. Kernsatz als Modell formulieren („Am Rechteck heißt Teilen …“).
18. kwa: Lösung des Gleichungssystems angeben, Fachwörter Variable, äquivalent, Äquivalenzumformung.
19. kzs: „−5 ist kleiner als −2“ am Bild, Intervallschachtelung mit einer zweiten Stufe.
20. krm: „ab = a · b“ erklären, Malkreuz-Tabelle neben dem Rechteck.
21. kpo: Regel 2⁻ⁿ = 1/2ⁿ, Bruchschreibweise vereinheitlichen.
22. kbu: Im Bild „1 Kästchen = 1 dm²“.
23. Knopf „anderes Beispiel“ für die rechnenden Schritte, Druckansicht als Merkkasten.
24. Statischen Titel „Nr. 21“ an die Versionsnummer anpassen.
