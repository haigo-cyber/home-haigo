# Gutachten Gruppe A (3. Gutachter, Layout und Mediengestaltung)

Geprüft wurden die Konzepthefte 2–5, jeweils Basis (B), Standard (S) und Plus (P), ohne die Ausgaben _EvT und _eduki. Ich habe alle 200 Seiten mit 60 dpi angesehen, die kritischen Stellen mit 100 dpi. Mit einem Skript habe ich je Seite die Tonerdeckung, die Ränder und die größte leere Fläche im Satzspiegel gemessen. Außerdem habe ich die Schriftgrößen (pdftotext -bbox) und die Kastengrößen in `common.py` und den .tex-Dateien ausgewertet. Seitenangaben beziehen sich auf die PDF-Seiten.

**Stand:** Heft 2 Basis wurde während meiner Prüfung neu gebaut (14:16 Uhr). Die Selbstcheck-Nummern, die Lösungsbezeichnungen „Üben a)“ und die Trennung der Selbstkontrolle ohne Malpunkt sind dort schon umgesetzt. Alle anderen Hefte habe ich im Stand von 13:55 Uhr geprüft. Punkte aus A_1 und A_2 wiederhole ich nicht.

**Messwerte, die für alle Hefte gelten:**
- Grundschrift 12 pt, Arbeitsanweisungen 14,4 pt, Kopfzeile, Fußzeile und Selbstkontrolle 11 pt.
- Lückenkästchen sind 8,8 mm hoch und 6–22 mm breit.
- Rechenkaros: 5 mm, Linien in 42 % Grau mit 0,35 pt.
- Ränder: links 22 mm, rechts 18,6 mm; Kopf 14 mm, Fuß 13 mm unter bzw. über der Blattkante.
- Tonerdeckung 1–4,5 % je Seite. Am meisten verbrauchen die Karoseiten „Platz für Nebenrechnungen“.

Die Hefte sind kopiertauglich und lochbar. Sie haben keine Vollflächen, keine Haarlinien unter 0,3 pt, und die dunklen Farbvarianten bleiben in Graustufen kräftig. Das Kernproblem ist ein anderes: Viel Platz bleibt ungenutzt, während Bilder, Kästchen und Rechenfelder zu klein sind.

---

## Konzept 2: Zerlegen

**Kurzurteil.** Der Aufbau ist ruhig und durchgehend gleich (Erklärkasten, Merke, Jetzt du). Kopf- und Fußzeilen sitzen sauber. In Basis sind die Bilder zum Zählen und die Kästchen für mehrstellige Zahlen zu klein. In Standard und Plus bleiben 30–45 % der Seitenhöhe leer, während die Rechenfelder knapp sind.

**Sichere Fehler**
- **S, S. 12, Brücke B:** Für den Primfaktorbaum gibt es nur 3 Karos (15 mm), ein Baum mit drei Ebenen braucht etwa 35 mm. Das untere Drittel der Seite ist leer. → `kfeld` auf 7 Karos erhöhen (ergänzt A_1, Knotenüberlappung).
- **S, S. 11, Brücke A, Musterrechnung:** Die Übertragsziffer ist etwa 5 pt groß und auf der Kopie kaum lesbar. „+ 2“ steht in der H-Spalte, damit steht das Operatorzeichen in einer Stellenwertspalte. → Eine Vorspalte ohne Kopf für „+“ einfügen, die Übertragsziffer mit mindestens 9 pt in eine niedrige eigene Zeile über den Ergebnisstrich setzen. In den leeren Tafeln a)–d) diese Übertragszeile vorgeben.
- **B, S. 16 a)–d):** „583 = □ + □ + □“: Dreistellige Teile (500, 900) kommen in 9–10 mm breite Kästchen. → Mindestens 15 mm.

**Schwächen**
- *hoch* – **B, S. 17–18, Punktefelder:** Die Punkte sind etwa 2 mm groß, das Feld ist 25 mm breit, und die Fünferlücke ist kaum zu erkennen. Bei a) und c) steht der Aufgabenbuchstabe zwischen dem vollen und dem leeren Teil und trennt das Bild. → Punkte 3,5 mm, Abstand 2 mm, nach 5 Spalten und nach 5 Zeilen eine Lücke von 4 mm. Den Buchstaben oben links über das Bild setzen.
- *hoch* – **B, S. 15, Dienes-Bilder:** Die Einerwürfel sind etwa 1,5 mm groß, die Zehnerstangen 3 mm breit. Zählen kann man das nicht. → Alles um den Faktor 1,5 vergrößern, Einerwürfel mindestens 4 mm; Platz ist da (unteres Viertel leer).
- *hoch* – **B, S. 14:** Die Zahlenstrahlen 50–110 haben Einerstriche im Abstand von etwa 1,9 mm. Für schwache Kinder lässt sich so kein Sprung zeichnen (A_1 fordert dort einen Rechenstrich; das ist die Layoutbegründung dazu).
- *mittel* – **Basis-Erklärseiten S. 5, 7, 13, 17:** Unter dem Jetzt-du-Kasten bleiben 58–94 mm leer. → Das Bild im Erklärkasten vergrößern (S. 5: das Teile-Ganzes-Bild ist nur 35 mm breit) und die Zeilenabstände im Jetzt-du-Kasten erhöhen.
- *mittel* – **S, S. 5, 8, 10:** e)–h) bzw. d)–f) haben nur eine Linie von etwa 45 mm für eine Rechnung mit zwei bis drei Schritten. 35–45 % der Seite sind leer. → Zwei Linien über die volle Spaltenbreite oder ein Rechenfeld mit 3 Karos.
- *mittel* – **P, S. 5, 6, 8, 9:** Die Rechenfelder sind 3 Karos hoch, unten bleiben 25–35 % frei. Bei Begründungen gibt es nur eine Antwortlinie (S. 8, 9). → Rechenfelder auf 5 Karos erhöhen, immer zwei Antwortlinien.
- *niedrig* – **S, S. 12, Musterkasten:** Im fetten Satz ist der Malpunkt ungleich gesperrt („6 ·10“). Siehe heftübergreifend Punkt 9.

---

## Konzept 3: Bündeln und Entbündeln

**Kurzurteil.** Die Stellentafeln sind klar und die Zehntelstreifen schraffiert statt gefüllt, das ist vorbildlich für die Kopie. Das Material ist aber zu klein gezeichnet, und die Stellentafeln der Brücken lassen keinen Platz für das Durchstreichen.

**Sichere Fehler**
- **S, S. 11, Brücke A:** Die Spalten der leeren Tafeln sind 11 mm breit und haben keine Zeile für den Tausch. „~~3~~ 12“ passt so nicht hinein. → Spalten 16 mm breit und über der Minuendzeile eine niedrige Tauschzeile (ergänzt A_1, Merkbild).
- **S, S. 12, Brücke B:** Das Rechenfeld ist 4 Karos hoch. Eine dreistellige Division in Normalform braucht mit den Zwischenzeilen 7–8 Karos, und darunter steht nur noch eine Probe-Linie. → 8 Karos; die Seite hat dafür Platz.
- **B, S. 18, Selbstcheck, Zeile „minus mit Entbündeln“:** Das Ergebniskästchen rutscht allein in die nächste Zeile. → Die Spalte „Prüfaufgabe“ von etwa 50 mm auf 70 mm verbreitern und „Ich kann …“ schmaler setzen.
- **B, S. 13, Jetzt du a):** Der einzelne Einerwürfel ist etwa 1,5 mm groß und wirkt wie ein Punkt. → Einerwürfel mindestens 4 mm.

**Schwächen**
- *hoch* – **B, S. 5, 6, 12, 14:** Die Würfel sind etwa 3 mm groß, der Abstand ist unter 0,5 mm, und das Umkreisen von 10 Würfeln gelingt so nicht. Unter jedem Bild bleiben 40–50 mm leer. → Würfel 5 mm, Abstand 1,5 mm, in Fünferreihen (siehe A_1). Die Zehnerstangen auf S. 7 und S. 12 von 3 auf 5 mm verbreitern, damit sie beim Durchstreichen nicht verschwimmen.
- *hoch* – **Kästchenbreite:** Es gibt 86 Kästchen mit 0,8 cm in B und 40 mit 0,6 cm in S (S. 6: „→ □ Z □ E“). In B werden darin zweistellige Werte (13, 23 Einer) geschrieben. → 1 Stelle 10 mm, 2 Stellen 13 mm, 3 Stellen 16 mm.
- *mittel* – **S, S. 5–9 und 13:** 26–38 % der Seitenhöhe sind leer, auf S. 13 sogar 90 mm. S. 8 hat für Kommazahlen mit Tausch nur Rechenfelder mit 3 Karos. → Auf S. 8 eine Stellentafel mit Kommaspalte vorgeben (E | , | z | h); die übrigen Felder auf 5 Karos erhöhen.
- *mittel* – **B, S. 8:** Die Gerüste sind umbrochen (siehe A_2). Unter jeder Aufgabe stehen außerdem etwa 35 mm leer. → Einspaltig setzen, dann passt das Gerüst in eine Zeile.
- *niedrig* – **P, S. 4:** Für vier Teilaufgaben gibt es ein gemeinsames Rechenfeld, die Antwortlinien sind etwa 30 mm lang. → Jeder Teilaufgabe ein eigenes Feld mit 3 Karos geben; 40 % der Seite sind frei.
- *niedrig* – **B, S. 13 und S. 5:** Die Hunderterplatte (Raster 1,2 mm, 0,3 pt) wird beim Kopieren zur grauen Fläche. Als Symbol ist das hinnehmbar. Zum Zählen eine größere Platte nur auf S. 13 zeigen.

---

## Konzept 4: Zahlenstrahl

**Kurzurteil.** Die Zahlenstrahlen sind technisch sauber: kräftige Hauptstriche, gut lesbare Beschriftung, Punkte in dunklem Blau (in Graustufen 29 %). Kritisch sind die winzigen Brüche, eine Kollision im Selbstcheck und große Leerflächen im Basisheft.

**Sichere Fehler**
- **B, S. 17, Selbstcheck Zeile 2:** Das Kästchen hinter „Ein Schritt ist“ ragt in die Zeile darüber, sodass „50 sind“ durchgestrichen aussieht. → Das Kästchen nicht hochstellen (`baseline` anpassen) oder die Zeile umstellen: „Von 0 bis 50 sind 5 Schritte.“ und darunter „1 Schritt = □“.
- **S, S. 9, S. 4 und P, S. 5:** Die Brüche sind in Textgröße gesetzt (`\tfrac`, Ziffern etwa 6 pt) und auf der Kopie nicht lesbar. Die Antwortkästchen sind 8,8 mm hoch, ein gestapelter Bruch passt nicht hinein. → `\dfrac` oder mindestens 9 pt für die Ziffern. Die Antwortfelder als Bruchkästchen (□ über □, 16 mm hoch) setzen.

**Schwächen**
- *hoch* – **Basis, Leerflächen:** Die Erklärseiten S. 5, 7, 9, 11, 13 und 15 haben 77–120 mm Leerraum unten, das ist bis zur Hälfte der Seitenhöhe. → Die Zahlenstrahlen im Erklär- und Jetzt-du-Kasten auf die volle Breite strecken (derzeit 150 mm, möglich 165 mm) und je eine zweite Jetzt-du-Aufgabe ergänzen. Damit wäre auch Platz für die Stufe bis 1000, die A_1 fordert.
- *hoch* – **B, S. 14:** Die Zahlenstrahlen sind nur 75 mm lang und beidseitig voll beschriftet. Der markierte Punkt trägt dieselbe Zahl noch einmal (doppelt). → Einspaltig, 150 mm, nur die Zehner beschriften, den Punkt ohne Zahl.
- *mittel* – **Aufgabenbuchstaben:** In B steht „a)“ auf S. 6 und S. 16 unter dem Strahlanfang, auf S. 14 darüber. → Immer oben links vor die Aufgabenzeile.
- *mittel* – **S, S. 6–8:** 28–32 % der Seite sind leer. Auf S. 6 ist die Linie „Sprünge:“ etwa 70 mm lang für 3–4 Sprünge. → Zwei Linien je Aufgabe; den Rechenstrich auf S. 6, 2 auf 6–8 mm Bogenraum nach oben anlegen.
- *niedrig* – **P, S. 7:** Unter jedem Zahlenstrahl folgt nur eine Antwortlinie, unten bleiben 30 % frei. → Zwei Linien. **P, S. 6:** Wurzelzeichen und Radikand sind klein (siehe A_2, Matheschrift).

---

## Konzept 5: Umkehraufgabe

**Kurzurteil.** Das Pfeilbild ist groß genug und gleichmäßig über die Seite verteilt; die Übungsseiten in Basis sind die am besten gefüllten der Gruppe. Die Unterscheidung von Hin- und Rückpfeil hängt aber allein an der Farbe, und Standard und Plus haben ausgesprochen leere Seiten.

**Sichere Fehler**
- **B, S. 5–12 (alle Pfeilbilder) und alle Titelbilder:** Hinpfeil (grün) und Rückpfeil (ocker) haben in Graustufen fast denselben Grauwert (31 % gegenüber 36 %). Auf der S/W-Kopie ist der Rückweg nur noch an der Pfeilspitze erkennbar. → Den Rückpfeil gestrichelt setzen (`dash pattern=on 3pt off 2pt`) und die Pfeilspitzen vergrößern (`-{Stealth[length=3mm]}`).
- **S, S. 9, Training 5:** Sechs Aufgaben füllen nur das obere Drittel, 152 mm bleiben leer. → Jede Aufgabe mit einem Rechenfeld von 3 Karos (Umrechnung hin und Probe) und einer Selbstkontrolle (siehe A_2) gleichmäßig verteilen.
- **P, S. 8:** „Tabelle: x = 0, 1, 2, 3: ____“ – es gibt keine Tabelle, nur eine Linie von 30 mm. Die Seite ist zu 55 % leer. → Je Maschine eine Wertetabelle mit 2 × 5 Zellen (x | y) und eine Linie für die Umkehrmaschine.

**Schwächen**
- *hoch* – **B, S. 6, 8, 10, 12:** Der leere Kreis ist etwa 18 mm groß und enthält ein zusätzliches Kästchen (Doppelrahmen), der Zahlkreis etwa 11 mm. → Beide Kreise 15 mm groß, ohne inneres Kästchen; die Kinder schreiben in den Kreis.
- *mittel* – **S, S. 5, 6, 11:** 86–124 mm sind leer. Auf S. 6 kleben die Ankreuzkästchen am Wort („□richtig“), und die Linien für „falsch:“ sind etwa 35 mm lang. → Ein Leerzeichen hinter dem Kästchen, die Probe-Linie über die volle Spaltenbreite, je Aufgabe ein Rechenfeld mit 2 Karos für die Probe.
- *mittel* – **S, S. 11:** Das Hochzeichen ² hinter dem Kästchen („□²“) ist etwa 6 pt groß und auf der Kopie schwer zu sehen. → Das Kästchen etwas tiefer setzen und ² in Grundschriftgröße.
- *mittel* – **B, S. 13–14:** S. 13 ist zu 34 % leer. Auf S. 14 steht je Aufgabe eine Linie „Rückwärts“ ohne Gerüst. → Zwei Linien (ein Schritt je Linie), mit dem frei werdenden Platz.
- *niedrig* – **P, S. 7:** Es gibt nur Antwortlinien und kein Rechenfeld, obwohl die Seite zu 27 % frei ist.

---

## Heftübergreifende Punkte

1. **(hoch) Lösungen auf der Rückseite:** In allen 12 Heften landen Lösungsreste auf der letzten Seite, also der Umschlagrückseite der Broschüre. Das betrifft 2B S. 24, 4B S. 20, 5B S. 20 (2–3 Zeilen), 4P S. 12 und 5P S. 12 (1–2 Zeilen), 2S, 2P, 3S, 3P, 4S und 5S jeweils mit halben Seiten. Bei geheftetem Heft liegen die Lösungen damit außen sichtbar. → Die vorletzte Seite als letzte Lösungsseite planen. Die Lösungen zweispaltig mit 10 pt setzen und je Stufe mit `\needspace{6\baselineskip}` zusammenhalten; damit vermeidet man auch die Umbrüche mitten im Stufenblock (3S S. 14/15, 4B S. 18/19, 5B S. 18/19). Die Rückseite einheitlich mit Reihenübersicht, Niveaupunkten und QR-Code gestalten.
2. **(hoch) Kästchenmaß nach Stellenzahl** in `heftlib.py` festlegen: 1 Stelle 10 mm, 2 Stellen 13 mm, 3 Stellen 16 mm, 4 und mehr 20 mm. Die Höhe von 8,8 mm passt; für Brüche 16 mm.
3. **(hoch) Weißraum verteilen statt abschneiden:** Etwa 45 Aufgabenseiten haben unten mehr als 60 mm Leerraum. Die Aufgabenblöcke mit `\vfill` über die Seite verteilen und Rechenfelder und Linien vergrößern. Das ist besser, als Füllseiten anzuhängen (ergänzt A_1, Punkt 4).
4. **(hoch) Mindestgrößen für Material in Basis:** Einerwürfel 4–5 mm, Punkte 3,5 mm mit Fünferlücke, Zehnerstange 5 mm breit, Teilungsstriche zum Zeichnen mindestens 5 mm Abstand.
5. **(mittel) Schrift in Basis:** Aufgabentext 13 pt statt 12 pt (wie schon auf „Dein Konzeptheft“). Standard und Plus bleiben bei 12 pt.
6. **(mittel) S/W-Kopie:** Unterscheidungen nie nur über die Farbe (Pfeile in Heft 5). Die Schraffur der Zehntelstreifen in Heft 3 ist das Vorbild.
7. **(mittel) Einheitliche Platzierung:** Den Aufgabenbuchstaben immer oben links über das Bild setzen. Rechenfelder auf die volle Spaltenbreite: `\kfeld` zieht 2 pt ab und rundet ab, deshalb enden die Felder 5 mm vor den Antwortlinien. → Den Abzug streichen oder das Feld zentrieren.
8. **(mittel) Titelseiten:** Der Aufbau ist in allen Heften gleich und hochwertig. Die Titelbilder sind aber unterschiedlich groß (Rahmenbreite etwa 55 mm bei 2P bis 125 mm bei 4B) und wirken verloren. → Einen festen Bildrahmen von 120 × 65 mm vorgeben und das Bild darin auf die volle Breite skalieren; die Beschriftung im Titelbild mindestens 14 pt.
9. **(niedrig) Malpunkt:** `\mal` = `\,·\,` ergibt im Fettsatz einen ungleichen Abstand und einen kleinen Punkt. Besser `$\cdot$` mit festem Abstand, im Mathemodus einheitlich mit dem Text (siehe A_2, Punkt 8).
10. **Positiv, beibehalten:** Die Ränder sind nicht gespiegelt; das ist richtig für Einzelkopien mit Lochung links. Name/Klasse/Datum stehen 14 mm unter der Blattkante, das ist kopierfest. Die Karoseiten sind mit 42 % Grau gut sichtbar und trotzdem sparsam. Kopf, Niveaupunkte und Kastenstil sind in allen 12 Heften identisch.
