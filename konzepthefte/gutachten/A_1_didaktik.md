# Gutachten Gruppe A (1. Gutachter, Mathematikdidaktik)

Geprüft: Konzepthefte 2–5, jeweils Basis (B), Standard (S), Plus (P), ohne die Ausgaben _EvT und _eduki. Ich habe alle 200 Seiten als Bild angesehen und die Lösungsteile per Skript nachgerechnet: 351 Gleichungsketten aus den .tex-Dateien und dazu von Hand die römischen Zahlen, Stellenwertsysteme, Treppenzahlen, Teiler und Rundungen. **Im Lösungsteil ist kein Rechenergebnis falsch.** Die Formvorgaben sind erfüllt: Seitenzahlen sind Vielfache von 4, Name/Klasse/Datum steht auf jeder Aufgabenseite, Niveaupunkte sind vorhanden, ß wird nie als SS gedruckt. Seitenangaben beziehen sich auf die PDF-Seiten.

---

## Konzept 2: Zerlegen

**Kurzurteil.** Die Stufung ist klar und fachlich sauber: Teile-Ganzes, Zehnerfreunde, Zehnerübergang, Stellenwerte, Malnehmen, danach halbschriftlich und mit Brücken. Im Standardheft werden die Gerüste vorbildlich ausgeblendet. Die Schwächen liegen vor allem bei den Darstellungen im Basisheft.

**Sichere Fehler**
- **B, S. 21–24 (gilt für alle Basishefte 2–9):** Die Lösungen der Übungsseiten verweisen auf die Erklärseite, zum Beispiel „S. 5“ statt „S. 6“. Ursache: `ueben()` ruft `H.weiter()` erst auf, nachdem `H.sol()` für die Übungszellen schon gelaufen ist. In keiner Basis-.tex gibt es einen Verweis auf ein `…b`-Label. Korrektur: In den Generatoren `H.weiter()` vor dem Aufbau der Übungszellen aufrufen und in `ueben()` entfernen.
- **S, S. 12, Brücke B:** Im Primfaktorbaum liegen die Knoten „3“ (unter 6) und „2“ (unter 10) übereinander. Korrektur: `level 1/.style={sibling distance=28mm}, level 2/.style={sibling distance=13mm}`.
- **P, S. 5, 2f) 8 · 125:** Die Lösung zeigt keine Zerlegung („8 · 125 = 1000“). Korrektur: „8 · 125 = 8 · 100 + 8 · 25 = 800 + 200 = 1000“.
- **P, S. 7, 1:** „Trage sie in die Tabelle ein“ steht da, aber es gibt keine Tabelle, nur ein Rechenfeld. Entweder eine Tabelle (Zahl | Treppe) vorgeben oder „Schreibe sie ins Rechenfeld“.
- **B, S. 5–6:** „Ergänze das fehlende Teil“ widerspricht der eigenen Legende („der Teil“). Korrektur: „den fehlenden Teil“.

**Schwächen**
- *hoch* – **B, S. 7–8, Zehnerstreifen:** Die 10 Punkte stehen in einer Reihe ohne Fünfergliederung. So muss gezählt werden, die „Kraft der Fünf“ (DZLM) fehlt. Vorschlag: 2 × 5-Feld oder eine Lücke nach dem 5. Punkt. Bei Aufgabe i) heißt es „in jeden Streifen“, es gibt aber nur einen sehr kleinen Streifen; drei Streifen in normaler Größe vorgeben.
- *hoch* – **B, S. 5:** Der Text spricht von „3 roten und 4 blauen Plättchen“, gezeigt werden aber keine Plättchen. Farbe ist auf der Kopie ohnehin nicht nutzbar. Vorschlag: 7 Plättchen zeichnen, 3 gefüllt und 4 leer.
- *mittel* – **B, S. 5, Jetzt du d):** „5 = □ + 5“ führt gleich bei der ersten Aufgabe zur 0 als Teil. Für die schwächsten Kinder sollte die erste Aufgabe ohne 0 sein, z. B. (10, 5). Die 0 später gezielt thematisieren.
- *mittel* – **B, S. 14:** Die Anweisung lautet „am Rechenstrich“, gedruckt ist aber ein Zahlenstrahl mit 60 Einerstrichen. Vorschlag: einen unskalierten Rechenstrich drucken. 37 + 45 und 63 − 27 enthalten einen Zehnerübergang, der in Stufe 5 nicht angebahnt wird. Ein Beispiel mit drei Sprüngen (37 + 40 + 3 + 2) ergänzen.
- *mittel* – **S, S. 10, T6:** „…dass beide Teile in der Reihe vorkommen“ passt nicht: 120 und 240 stehen in keiner Einmaleinsreihe. Besser: „…in leichte Teile (Zehnereinmaleins: 60, 120, 240 …)“.
- *niedrig* – Die 0 beim Zerlegen nach Stellenwerten ist uneinheitlich: In B steht „608 = 600 + 0 + 8“, in S „4307 = 4000 + 300 + 7“. Eine Konvention festlegen und im Lehrerteil nennen.
- *niedrig* – **B, S. 19, Selbstcheck 5) und 7):** Hier fehlt das Zwischenergebnis (76 bzw. 35 + 7), das im Heft sonst gefordert wird.
- *niedrig* – **P, S. 10, 3):** In der Lösung ergänzen: „für gerade Zahlen bis heute unbewiesen (Goldbach)“.

---

## Konzept 3: Bündeln und Entbündeln

**Kurzurteil.** Die Tauschsprache ist konsequent und DZLM-konform. Das Vorab-Entbündeln bei der Subtraktion ist didaktisch gut. Die Division von links nach rechts ist korrekt angelegt, mit einer 0 im Ergebnis (728 : 7). Korrigiert werden müssen zwei Darstellungen und ein Gerüst.

**Sichere Fehler**
- **B, S. 16, Stufe 6 Üben:** Jede Aufgabe hat nur einen Zehntelstreifen, die Zahlen liegen aber über 1 (1,2 − 0,5, 0,7 + 0,9 = 1,6 usw.). 12 Zehntel lassen sich nicht in einen Streifen mit 10 Feldern malen. Korrektur: je zwei Streifen abdrucken.
- **S, S. 11, Brücke A (Merkbild):** In der E-Spalte steht nur „12“, die ursprüngliche 2 fehlt. In der Z-Spalte steht „3 12“ ohne den Zwischenstand 2. Die getauschten Ziffern sind grau und nicht, wie der Text sagt, „durchgestrichen“. Korrektur: E-Spalte „~~2~~ 12“, Z-Spalte „~~3~~ ~~2~~ 12“, H-Spalte „~~5~~ 4“, mit echtem Durchstreichen (`\sout` oder TikZ-Linie).
- **S, S. 5, T1:** Es gibt nur die Zeile „1. Tausch“, b), c), d) und f) brauchen aber zwei Tausche (zum Beispiel 7 H 19 Z 19 E). Eine Zeile „2. Tausch“ ergänzen.

**Schwächen**
- *hoch* – **S, T2, T3, T6:** Hier gibt es nur Aufgaben mit vollem Gerüst. Das Ausblenden, wie es der Autor vorgibt, fehlt (im Heft 2 ist es vorbildlich gelöst). Je Seite 2–4 Aufgaben „ohne Gerüst“ mit Rechenfeld ergänzen.
- *mittel* – **S, S. 12, Brücke B:** Die schriftliche Division wird nur in Worten gezeigt, die Normalform (stellengerecht untereinander) fehlt. Außerdem fehlt der typische Fehlerfall „erste Stelle kleiner als der Divisor“ (z. B. 156 : 4 = 39, nicht 0 H). Eine Musterrechnung in Normalform und zwei solche Aufgaben ergänzen.
- *mittel* – **S, Lehrerteil:** Viele Kinder kommen mit dem Ergänzungsverfahren aus der Grundschule. Ein Satz dazu fehlt, warum hier abgezogen und entbündelt wird und wie man mit anders gelernten Kindern umgeht.
- *mittel* – **B, S. 17, Merke:** „Bei Geld und Metern … Hunderter, bei Gramm und Kilometern … Tausender“ ist ungenau. Besser: „cm → m und ct → € mit 100, g → kg und m → km mit 1000.“ Ein Hinweis auf die Zwischenstufen (10 ct, dm) würde zeigen, dass 100 zweimal Bündeln mit 10 bedeutet.
- *mittel* – **B, S. 5–6:** Die losen Würfel liegen in Dreierspalten, so lassen sich 10 schlecht umkreisen. Besser in Fünferreihen anordnen.
- *mittel* – **P, S. 7:** Die Regel „Ein kleineres Zeichen links wird abgezogen“ ist zu allgemein und erzeugt IC oder VL. Ergänzen: „nur I vor V/X, X vor L/C, C vor D/M“.
- *niedrig* – **B, S. 8, e) „1 Zehner und 23 Einer“:** Die Gerüstzeile „Tausche 10 Einer“ reicht hier nicht. Ändern in „Tausche immer 10 Einer“. **S, T4:** „10,0“ durch „10“ ersetzen. **B, S. 19–21:** Drei Seiten „Platz für Nebenrechnungen“ sind viel. Besser eine Übungsseite Geld oder Länge einfügen.

---

## Konzept 4: Zahlenstrahl

**Kurzurteil.** Die Schrittgröße als erster Schritt ist ein starkes, durchgehendes Prinzip. Die Aufgaben zum Runden mit „Mitte“ (149 999, 2501) sind gut gewählt. Das Heft widerspricht sich aber an einigen Stellen selbst (Strich statt Schritt), und das Standardheft blendet nicht aus.

**Sichere Fehler**
- **B, S. 5 und S. 7, Erklärkästen:** „zwei *Striche* nach der 5“ und „ist ein *Strich* 10“ fördern genau den Fehler, den der Lehrerteil nennt (Striche statt Abstände zählen). Korrektur: „zwei *Schritte* nach der 5“, „ist ein *Schritt* 10“, „ein kleiner *Schritt* ist 1“.
- **S, S. 16, Brücke B (Lösung):** Dort steht „-4“, „-7“, „-10“ mit Bindestrich statt mit Minuszeichen. Mit `nz()` ausgeben.

**Schwächen**
- *hoch* – **S, T1 und T4:** Die Zahl der Schritte ist bei jeder Aufgabe schon vorgegeben, „(… − …) : 10 = □“. Die Kinder zählen also nie selbst. Ab c) „(□ − □) : □ = □“ vorgeben, dann nur noch „Schrittgröße: □“.
- *mittel* – **B:** Zwischen den Zahlen bis 100 und den Zehnteln fehlt der Zahlenraum bis 1000, also Hunderterstrahl und Strahl mit 10er-Schritten. Gerade für schwache Kinder in Klasse 5 ist das wichtig. Eine Stufe ergänzen; Platz wäre durch Kürzen der Nebenrechnungsseiten in S und P frei.
- *mittel* – **B, S. 9, Jetzt du:** Dort heißt es „Springe am Rechenstrich im Kopf“, es ist aber kein Rechenstrich abgedruckt. Leere Rechenstriche drucken; im Basisheft „im Kopf“ weglassen.
- *mittel* – **S, S. 12–14 und P, S. 9–10:** Drei bzw. zwei Seiten „Platz für Nebenrechnungen“. Besser eine Trainingsseite ohne Gerüst (Ablesen, Eintragen gemischt) oder Größen am Zahlenstrahl (Maßband, Thermometer) einfügen.
- *niedrig* – **S, S. 10, A2:** „Rechne in Sprüngen über 0“ passt nicht zu b) und d), dort gibt es keinen Übergang über 0. Ändern in „Rechne in Sprüngen (über 0, wenn nötig)“. **S, T5, Lösung:** „C = 6/4“ ergänzen durch „= 3/2 = 1 1/2“. **P, S. 5, 2:** Auf dem Strahl mit 60 Strichen fehlen Hilfsmarken; längere Striche bei Zehnteln und Dritteln setzen. **P, S. 4, 7:** Die Frage ist verschachtelt formuliert. Besser: „Finde die Mitte von 0,1 und 0,2. Finde dann die Mitte von 0,1 und dieser Zahl. Geht das immer weiter?“

---

## Konzept 5: Umkehraufgabe

**Kurzurteil.** Das Pfeilbild ist klar. Die Rechenketten rückwärts sind gut gestuft, die Plus-Aufgaben (Prozent rückwärts, nicht umkehrbare Operationen, Umkehrmaschinen) sind fachlich anspruchsvoll und korrekt. Ein schwerer Notationsfehler im Standardheft muss aber vor der Veröffentlichung behoben werden.

**Sichere Fehler**
- **S, S. 7, T3:** „x · 3 + 15 : 4 ergibt 9“ mit dem Hinweis „Die Schritte werden von links nach rechts gerechnet“. Das hebelt Punkt vor Strich aus und trainiert eine Fehlvorstellung, die später bei Termen und Gleichungen schadet. Als Term bedeutet x · 3 + 15 : 4 etwas anderes. Korrektur: als Operatorkette schreiben, „x → · 3 → + 15 → : 4 → 9“, wie in Brücke A, und den Hinweis streichen. Dasselbe gilt für die Pfeilbeschriftungen der Titelbilder: S („· 3 + 2“, „− 2 : 3“) und P („· 2 + 6 : 2 − x“) in Einzelpfeile aufteilen.
- **S, S. 11, Brücke B:** Gedruckt wird „√0, 25“ und „√1, 44“ mit Leerzeichen nach dem Komma (Komma im Mathemodus). Korrektur: `\sqrt{0{,}25}`, `\sqrt{1{,}44}`.

**Schwächen**
- *hoch* – **B, Stufe 2 und 4:** Die Lücke steht immer an erster Stelle. Die Formen „7 + □ = 15“ und „15 = □ + 6“ fehlen, obwohl der Lehrerteil genau diesen Fehler (21) nennt. Je Übungsseite zwei Aufgaben mit der Lücke an zweiter Stelle und zwei mit dem Ergebnis links ergänzen. Den Merksatz erweitern: „Ich frage: Was ist das Ganze?“
- *hoch* – **B:** Die einzige Darstellung ist das Pfeilbild, also schon ein Operatordiagramm. „Verstehen mit Bild“ braucht für schwache Kinder eine inhaltliche Darstellung: Sprung am Rechenstrich hin und zurück, für Mal und Geteilt Punktefeld oder Sprünge. Je Stufe ein Bild ergänzen. Außerdem fehlen die Aufgabenfamilien (7 + 5, 5 + 7, 12 − 5, 12 − 7).
- *mittel* – **S, T3 und Brücke A:** Hier wird sofort ohne Gerüst gearbeitet. Bei a) und b) eine Gerüstzeile „□ : 4 = □ → □ − 15 = □ → □ : 3 = □“ vorgeben und dann ausblenden.
- *mittel* – **S, S. 6, T2:** Die Probe „864 : 24“ und „2000 : 16“ ist schwerer als die Ausgangsaufgabe. Bei der Multiplikation besser durch den leichteren Faktor teilen oder mit einem Überschlag prüfen. Im Lehrerteil kurz erwähnen.
- *mittel* – **S, S. 12–14:** Drei Seiten für Nebenrechnungen. Besser eine Seite „Gleichungen mit Gerüst“ oder „Umkehraufgaben bei Größen mit Komma“ einfügen.
- *niedrig* – **P, S. 7, 2:** „(ganze Zahl)“ ergänzen, sonst lautet die Lösung 45 ≤ x < 55. **S, S. 8, 4:** Die Seilaufgabe ist missverständlich. Besser: „Ein Seil wird in 6 gleiche Stücke geteilt. Lea kürzt ein Stück um 0,4 m. Es ist jetzt 1,1 m lang. Wie lang war das ganze Seil?“

---

## Heftübergreifende Punkte
1. **Falsche Seitenverweise in den Lösungen der Übungsseiten aller Basishefte (2–9).** Korrektur in `heftlib.ueben()` und in den Generatoren (siehe Konzept 2).
2. **Zahlenstrahl und Rechenstrich auseinanderhalten:** Wo Sprünge frei gezeichnet werden sollen (Hefte 2, 4 und 5), einen unskalierten Rechenstrich drucken, zum Ablesen einen Zahlenstrahl. Die Begriffe im Lehrerteil definieren.
3. **Ausblenden der Gerüste im Standardheft:** In Heft 2 ist es vorbildlich, in den Heften 3, 4 und 5 nur teilweise umgesetzt. Muster: Gerüst, dann Teilgerüst, dann Rechenfeld.
4. **„Platz für Nebenrechnungen“:** Zwei bis drei Füllseiten je Heft (3B, 4S, 4P, 5B, 5S, 5P) sind viel. Wo möglich durch Übungsseiten ersetzen.
5. **Terminologie und Typografie:** „der Teil“, „Schritt“ statt „Strich“, Minuszeichen statt Bindestrich, Dezimalkomma im Mathemodus mit `{,}`.
6. **Passung zum Lehrplan NRW:** Die Basis- und Standardinhalte decken die Klassen 5/6 (Gymnasium G9) ab: Stellenwerte, Runden, schriftliche Verfahren, Primfaktoren, Dezimalzahlen, Brüche am Strahl. Die Brücken greifen sinnvoll auf Klasse 7 vor (Terme, negative Zahlen, Gleichungen). Wurzeln, Betrag und Prozent rückwärts stehen nur in S und P, das ist für die Zielgruppen angemessen.
