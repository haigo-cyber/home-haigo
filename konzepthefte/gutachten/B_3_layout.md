# Gutachten Gruppe B (Konzepthefte 6–9), 3. Gutachter: Layout und Mediengestaltung

Grundlage: alle 12 PDF (ohne _EvT/_eduki) Seite für Seite als Bild bei 40 dpi angesehen (Kontaktbögen), kritische Seiten bei 100 dpi, Ausschnitte bei 150 bis 250 dpi. Dazu eine Graustufen- und Schwellwert-Simulation (Kopierer im Textmodus). Zum Nachprüfen habe ich in heftlib.py `koord()`, `streifen()` und `zellen()` gelesen, die Präambel in common.py und `pdffonts` ausgewertet. Einen Gitterfehler habe ich mit einem kleinen TikZ-Test in /tmp nachgestellt. Die Punkte aus B_1 und B_2 wiederhole ich nicht. „zu B_1/B_2“ markiert Ergänzungen. Seitenzahlen sind die gedruckten.

Was gut ist: Satzspiegel (oben 24, unten 25, links 22, rechts 18 mm, einseitig) und Lochrand stimmen. Name/Klasse/Datum stehen auf jeder Aufgabenseite, auch auf den Nebenrechnungsseiten. Die Grundschrift ist 13 pt, die Kopf- und Kastengestaltung ist in allen 12 Heften gleich. Die Pastellflächen der Malkreuze und die Schraffuren überstehen die Graustufenkopie. Die hellgrauen Rahmen der Erklärkästen brechen bei der Schwellwertkopie teilweise weg, das ist aber unkritisch.

---

## Konzept 6: Malnehmen am Rechteck

**Kurzurteil.** Das Layout ist sauber und ruhig, und die Malkreuze sind groß genug. Schwächen gibt es bei den Schreibflächen: Die Kästchen sind für Basis zu klein, die Brüche im Standardheft lassen sich nicht ausfüllen, und es gibt viel ungenutzten Weißraum, während an anderer Stelle Platz fehlt.

**Fehler**
- **S, S. 11 (Brücke C), a)–f):** Die Lücken „□/□“ stehen als `\square` in einem Textstil-`\frac` und sind nur etwa 2 mm groß, so dass niemand hineinschreiben kann. Das ist der eigentliche Zwischenschritt. Vorschlag: `\dfrac{\luecke[0.9cm]}{\luecke[0.9cm]}` oder ein eigenes Makro `\bruchluecke` (zwei Kästchen à 9 × 8 mm mit Bruchstrich). Auch das Beispiel im Kasten (2·3/3·4) steht in Indexgröße, besser `\dfrac` verwenden. Zum zu flachen kfeld siehe B_1.

**Schwächen**
- *hoch:* **B, Schreibkästchen:** Die Faktor-Kästchen messen 6 × 9 mm, die Ergebniskästchen 8 × 9 mm (gemessen auf S. 6, 12). Dreistellige Ergebnisse wie 104, 276 oder 312 (S. 14, 16) passen für schwache Schreiber nicht hinein. Vorschlag für Basis: mindestens 10 × 10 mm je Ziffer, Ergebniskästchen 18–20 mm breit (`lz(2.0)`).
- *hoch:* **B, S. 12 a)–d):** Die Rechteckbilder haben 4-mm-Kästchen und Gitterlinien in black!45 mit 0,3 pt. Das Abzählen fällt schwer, und auf schwachen Kopierern verschwinden die Linien. Vorschlag: 5 mm (Heftkästchen) und 0,5 pt black!60. Die Bilder sind etwa 3–4 cm breit, obwohl die Spalte 8 cm Platz bietet.
- *mittel:* **Bildhöhen in Zweispalten-Zellen:** Weil die Bilder links und rechts unterschiedlich hoch sind, stehen die Gerüste nicht auf einer Höhe (B, S. 6 b/d, S. 8, S. 12 b/d), und das Label „a)“ hängt unten links neben dem Bild statt oben (auch P, S. 7). Vorschlag: In `zellen()` jedes Bild in eine Box fester Höhe setzen (`\parbox[b][4cm][b]{…}`). Das Label gehört in eine eigene Zeile über das Bild.
- *mittel:* **Weißraum:** Bei B, S. 11, 13, 15 und 17 ist die untere Hälfte leer. Auf S. 9 hat der Jetzt-du-Kasten links Bilder und Gleichungen, die rechte Hälfte bleibt leer. Vorschlag: S. 9 zweispaltig wie S. 13. Den Platz für größere Kästchen nutzen (siehe oben). Im Selbstcheck die Zeilen auf mindestens 15 mm erhöhen.
- *mittel:* **S, S. 9–11:** Die drei Brückenseiten sind jeweils nur zur Hälfte gefüllt, danach folgen drei Seiten „Platz für Nebenrechnungen“ (S. 12–14). Vorschlag: Die Gitter der Brücke A von 4 auf 6 Reihen erhöhen (schriftliche Multiplikation mit Zeilen für die Teilprodukte und den Übertrag). Die Teilprodukte-Zeilen der Brücke B verdoppeln. Dann reichen zwei Füllseiten oder eine.
- *niedrig:* **P, S. 7:** Unter „schreibe auf, wie“ steht keine Zeile. Unter jedes Rätsel zwei Antwortlinien setzen, der Platz ist da (unteres Drittel leer).
- *niedrig:* **Satz des Malpunkts:** In Erklärkästen und Aufgabenköpfen steht „7 ·6“ mit ungleichen Abständen (B, S. 9; S, S. 5 „34 ·27“). Durchgehend `\mal` aus der Präambel verwenden.

---

## Konzept 7: Anteil am Streifen

**Kurzurteil.** Die Streifen sind groß und klar, und die Schraffur ist kopierfest (in der Simulation geprüft). Schwach sind die Brüche: Sie sind in Serifenschrift und meist in Textgröße gesetzt. Im Standardheft bleiben auffällig viele Seiten halb leer.

**Fehler**
- **S, S. 16:** Die Lösungen laufen mit nur 2 Zeilen auf eine eigene Seite über (Hurenkind-Seite). Den Abstand zwischen den Lösungsblöcken verringern oder S. 9 kürzen, damit die Lösungen auf S. 14–15 passen.
- **B, S. 5 (Erklärbild):** Die Beschriftung „1/8“ steht ohne weißen Hintergrund auf der Schraffur und ist dort kaum lesbar. Die Achtelbrüche sind etwa 3 mm hoch. Vorschlag: Die Beschriftung über das Teil setzen oder `fill=white` verwenden (wie bei `teil` in `streifen()`), dazu `\dfrac` in `\large`.

**Schwächen**
- *hoch:* **B, Brüche in Bildern und Gerüsten** (zu B_1 „Brüche im Fließtext“): Auch die Bruchlabels neben und unter den Streifen (S. 13, 14 „2/5 □ 4/5“) und in den Selbstcheck-Zellen (S. 17) stehen in Textgröße. Das Vergleichskästchen ist größer als die Brüche. Vorschlag: In Basis alle Brüche als `\dfrac` in `\Large`. Das Vergleichskästchen mittig zwischen die Streifenenden setzen, nicht darunter.
- *hoch:* **B, S. 13 Jetzt du:** Die Streifen sind nur etwa 7 cm breit, Bild und Gerüst stehen einspaltig untereinander, und die rechte Hälfte bleibt leer. Vorschlag: Streifen auf 12 cm Breite (wie im Erklärkasten), oder a)–c) zweispaltig mit 8-cm-Streifen.
- *mittel:* **S, S. 9 (Training 5):** Die Tabelle nimmt nur die halbe Breite und das obere Drittel ein. Die Zeilen sind 7 mm hoch, zu wenig für Brüche wie 75/100. Vorschlag: volle Breite, Zeilenhöhe 12 mm, darunter ein kfeld für die Nebenrechnungen. Ebenso S, S. 10/11: Die Rechengitter haben nur 3 Reihen, die untere Hälfte der Seite ist leer. Sechs Reihen sind besser, dafür eine Nebenrechnungsseite streichen.
- *mittel:* **S, S. 4 Vorweg:** Vier Formelzeilen in Indexgröße füllen nur ein Drittel der Seite. Diese Zeilen sind das Nachschlage-Werkzeug des Hefts. Vorschlag: `\dfrac`, eine Zeile Abstand dazwischen und je ein kleiner Streifen daneben (Erweitern 3/4 → 6/8 als Doppelstreifen).
- *mittel:* **Doppelstrich im Bruchkästchen** (B, S. 5, 7, 8; S, S. 5, 6): Die Unterkante des Zählerkästchens, der Bruchstrich und die Oberkante des Nennerkästchens liegen dicht aufeinander. Bei 100 dpi und in der Kopie wirkt das wie „=“. Vorschlag: 1,5 mm Abstand zwischen Kästchen und Strich, und der Strich etwas breiter als die Kästchen.
- *niedrig:* **Titelseiten:** Das Titelbild von B (ein Streifen, etwa 6 × 1 cm) und von S ist sehr klein im Verhältnis zum Rahmen (zu P siehe B_1). Vorschlag: Das Titelbild auf eine einheitliche Höhe von etwa 5 cm skalieren, z. B. drei Streifen 1/2, 1/4, 3/4 untereinander.

---

## Konzept 8: Waage

**Kurzurteil.** Die Rechenseiten im Standard- und Plusheft sind vorbildlich gegliedert: Umformungsstrich, Kästchen und Probezeile stehen jeweils in einer Flucht. Beim Basisheft liegen die Probleme in den Bildern: Die Waagengrößen schwanken (zu B_1), und die Bildschrift schrumpft mit.

**Fehler**
- **B, S. 14 c), e) und S. 13 d):** Durch `pic()` (adjustbox max width) wird die ganze Waage verkleinert, auch die Schrift. Die Gewichtszahlen „2“, „4“, „22“ sind etwa 1,5–2 mm hoch, die x-Boxen etwa 3 mm. Das ist für Basis nicht lesbar. Zu B_1 ergänzt: Die Ursache ist die Skalierung, nicht die Waage an sich. Vorschlag: `waage()` mit fester Gesamtbreite zeichnen, statt sie zu skalieren. Bei mehr als 3 Boxen die Boxen zweireihig stapeln. Die Schriftgröße im Bild ist dann fest `\large`.
- **B, S. 20:** Es gibt eine Lösungsseite mit nur 2 Zeilen (wie 7S). Die Lösungen auf S. 18–19 zusammenziehen. Dann wird S. 20 eine dritte Nebenrechnungsseite, oder besser wird der Selbstcheck vergrößert.

**Schwächen**
- *hoch:* **B, Bildgröße einheitlich:** Auf einer Seite stehen Waagen mit 7, 9 und 11 cm Breite nebeneinander (S. 14 b/d, S. 13 a/b). Die Gerüste darunter beginnen deshalb auf verschiedenen Höhen (siehe Konzept 6, Bildhöhen). Vorschlag: Eine Waagenbreite je Seite, Bild in einer Box fester Höhe.
- *mittel:* **B, S. 15 Selbstcheck:** Die Tabelle ist 12 cm schmal, die Zeilen sind 8 mm hoch, und ab der Seitenmitte ist alles leer. Vorschlag: volle Breite, Zeilen 15 mm hoch, Kästchen 10 × 10 mm. Gleiches gilt für alle Selbstchecks in 6B, 7B und 9B.
- *mittel:* **Titelseiten (B, S, P):** Der einzeilige Titel „Waage“ hinterlässt eine Lücke von etwa 3 cm bis zum Untertitel, weil der Untertitel fest für zwei Titelzeilen positioniert ist. Vorschlag: Den Untertitel relativ zum Titelknoten setzen (`below=6mm of titel`). Das Titelbild ist mit etwa 6 cm Breite klein (siehe Konzept 7).
- *mittel:* **P, S. 6:** Beim Zahlenstrahl fallen Pfeilspitze und Strich bei 10 zusammen. Den Strahl 0,6 Einheiten über 10 hinausführen, wie in `zstrahl()`. Die Zeichen ≤ und − stehen in Computer-Modern neben serifenloser Schrift (siehe heftübergreifend).
- *niedrig:* **S, Umformungskästchen** (S. 5–8): Mit 12 × 9 mm reichen sie für „− 4“ oder „: 5“, aber nicht für „− 2x“ oder „· 4“ mit Vorzeichen (Training 3/4). In Training 3 und 4 auf 16 mm verbreitern.
- *niedrig:* **P:** Drei Nebenrechnungsseiten (S. 9–11) bei 12 Seiten (zu B_1, Punkt 4). Aus Layoutsicht sollte die Ungleichungsseite (S. 6, unteres Viertel leer) Zeilen für die Umformungen bekommen.

---

## Konzept 9: Koordinatensystem und Vektor

**Kurzurteil.** In allen drei Heften und auf allen drei Titelbildern liegt das Kästchengitter nicht auf den Koordinaten. Damit ist das zentrale Bild des Konzepts falsch. Daneben sind die Koordinatensysteme durchweg zu klein, vor allem im Basisheft.

**Fehler**
- **Gitter falsch skaliert (B, S, P, alle Seiten mit `koord()`, auch die Titelbilder):** `koord()` setzt `x=u cm`, zeichnet das Gitter aber mit `grid` ohne `step`. TikZ nimmt dann die Standardschrittweite von 1 cm statt einer Einheit. Bei u = 0,85 liegen die Gitterlinien deshalb neben den Achsenzahlen, und die Punkte stehen zwischen den Linien. Beispiele: B, S. 5 Punkt D(1|4), S, S. 5 F(−5|0), S, S. 10 Pfeilspitze (3|4). Bei u = 0,55 (P, S. 4, 6, 8) kommt sogar nur auf jede zweite Einheit eine Gitterlinie. Das erzeugt genau den Fehler „Kästchen statt Linien zählen“, und die Kinder können nicht sauber eintragen. Die von B_2 bemerkten „von Gitterlinien durchkreuzten Achsenzahlen“ sind eine Folge davon. Im TikZ-Test nachgestellt. Korrektur in heftlib.py, Z. 203: `\draw[black!30,line width=0.3pt,step=1] (…) grid (…);`, danach alle Hefte neu bauen.

**Schwächen**
- *hoch:* **Größe der Koordinatensysteme:** B: u = 0,8–0,95 cm, das System ist etwa 6 × 5 cm groß, und darunter bleibt die halbe Seite leer (S. 8, 10, 12). S: u = 0,55–0,62 cm (S. 5, 8, 9). P: u = 0,55 cm, für eine Parabel bis y = 8 auf etwa 4,5 cm Höhe (S. 6). Vorschlag: In Basis 1 Einheit = 1 cm und volle Spaltenbreite, bei Üben-Seiten ein System je halbe Seite. In S/P mindestens 0,8 cm. Das Parabelsystem auf S. 6 soll die ganze Breite einnehmen.
- *hoch:* **Unbeschreibbare Lücken im Mathemodus** (S, S. 6, 7, 9, 10, 11; P, S. 5): Die „□“ in Spaltenvektoren und unter Wurzeln sind Glyphen mit etwa 2,5 mm Größe. Vorschlag: Ein Makro `\vluecke`, also eine pmatrix mit zwei `\luecke[0.9cm]`, und unter der Wurzel `\luecke[0.8cm]`. Die Spaltenvektoren der Aufgaben dazu in `\large`.
- *mittel:* **Linien und Punkte:** Gitter in black!30 mit 0,3 pt, Punkte r = 1,1 mm in Blau. In der Schwellwertkopie verschwindet das Gitter fast ganz. Vorschlag: Gitter in black!50 mit 0,5 pt, Punkte als Kreuz oder Punkt r = 1,5 mm in Schwarz, Punktnamen in `\normalsize`.
- *mittel:* **P, S. 4, Aufgaben 1–3:** Zum Finden der vierten Ecke gibt es nur ein dreireihiges kfeld. Ein kleines Koordinatensystem (0–7 × 0–6) wäre passender. Auf B, S. 7 (Jetzt du) und S, S. 8 gehört das System neben die Aufgaben, nicht darunter.
- *niedrig:* **Umfang:** B hat 16 Seiten, die anderen Basishefte haben 20. Das ist zulässig, fällt in der Reihe aber auf. Mit den größeren Systemen (siehe oben) ergeben sich die 20 Seiten ohne neuen Inhalt.

---

## Heftübergreifende Punkte

1. **Zwei Schriften für Zahlen:** Fließtext und Aufgaben sind in Source Sans gesetzt, Brüche, Spaltenvektoren, Wurzeln, ≤, − und Variablen dagegen in Computer Modern (laut `pdffonts` CMR/CMSY). Dieselbe Ziffer erscheint so auf einer Zeile in zwei Formen (7S, S. 4; 8P, S. 6; 9S, S. 7). Für schwache Leser ist das unnötig schwer. Vorschlag: `\usepackage[italic]{mathastext}` nach sourcesanspro laden, oder `sfmath`, dann kommen die Mathe-Ziffern aus derselben Schrift.
2. **Grundsatz für Schreibflächen in Basis:** Kästchen mindestens 10 × 10 mm, Ergebniskästchen nach Stellenzahl breiter, keine Lücke in Index- oder Textbruchgröße. Für Brüche ein eigenes Lückenmakro.
3. **Kein Skalieren von Bildern mit Schrift:** `pic()` verkleinert ganze Bilder samt Beschriftung (Waagen, Koordinatensysteme, Malkreuze in Zellen). Bilder in Zielgröße zeichnen und `max width` nur als Notbremse verwenden. Für Bildbeschriftungen in Basis mindestens 11 pt.
4. **Zellenraster:** Bilder in Zweispalten-Zellen in Boxen fester Höhe setzen, Labels oben links. So stehen Gerüste nebeneinander auf einer Linie.
5. **Weißraum umverteilen:** In fast allen Heften stehen halb leere Aufgabenseiten neben 2–3 vollen Nebenrechnungsseiten. Erst die Aufgabenseiten mit größeren Bildern, Kästchen und Rechengittern füllen, dann die verbleibenden Seiten bis zum Vielfachen von 4 als Nebenrechnungsseiten auffüllen.
6. **Lösungsteil:** Keine Seite mit nur 1–3 Zeilen (7S, 8B, auch 9B S. 16 mit 4 Zeilen). Lösungen notfalls zweispaltig setzen.
7. **Titelseiten:** Titelbild einheitlich etwa 5 cm hoch und zentriert. Untertitel relativ zum Titel positionieren (einzeilige Titel wie „Waage“).
8. **Feine Linien:** Kein Linienelement unter 0,4 pt oder heller als black!45 in Schülerbildern (Gitter in `koord`, `kfeld`, Kästchenrechteck). Die Nebenrechnungsgitter (black!42, 0,35 pt) sind als Hilfsraster in Ordnung.
