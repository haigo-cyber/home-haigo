# Gutachten Gruppe B (Konzepthefte 6–9), 1. Gutachter: Fachdidaktik

Grundlage: alle 12 PDF (ohne _EvT/_eduki) Seite für Seite als Bild angesehen, Generatoren krm/kan/kwa/kks.py und heftlib.py gelesen, alle Lösungen nachgerechnet. Es gibt keine Vorgänger-Gutachten. Wenn nicht anders gesagt, sind die Lösungen rechnerisch richtig. Die Fehler unten betreffen Darstellung, Gerüst und Text.

---

## Konzept 6: Malnehmen am Rechteck

**Kurzurteil.** Die Stufung trägt: Punktefeld, dann Tausch, Kernaufgaben, Kästchenrechteck, Malkreuz einstellig und zweistellig, danach Kommazahlen und Terme bis zu Plus mit binomischen Formeln und Rätseln. Die Konvention Höhe · Breite wird durchgehalten. Zwei Darstellungsfehler im Standardheft stellen aber genau den Kern des Konzepts falsch dar.

**Fehler, die korrigiert werden müssen**
- **S, S. 9, Brücke A (Kasten):** „Das Normalverfahren fasst die **Zeilen** des Malkreuzes zusammen.“ Die Teilprodukte 680 und 238 sind aber die **Spalten** (20: 600 + 80, 7: 210 + 28). Die Zeilensummen 810 und 108 kommen im Verfahren nicht vor. Vorschlag: „… fasst die Spalten zusammen: Spalte 20: 600 + 80 = 680 = 34 · 2 Z; Spalte 7: 210 + 28 = 238.“ Die Zeilen-Zeile streichen.
- **S, S. 11, Brücke C (Bild):** Die Schraffur für ¾ ist nur 2 Reihen hoch (`rectangle (3,2)`). Damit sieht man ¾ gar nicht, und die Überlappung ist nicht vom Rest zu unterscheiden. Ändern in `(0,0) rectangle (3,3)`. Im Text „Das Quadrat“ durch „Das Ganze (Rechteck)“ ersetzen. Die Zeichenfelder darunter haben nur 3 Kästchen Höhe, für 4/5 · 5/6 braucht man 5 × 6: kfeld höher machen.
- **S, S. 7, g) Lösung:** Die Begründung ist widersprüchlich („kleiner als 4,5 … ≈ 3,22“) und zeigt nicht, dass das Ergebnis unter 4 liegt. Vorschlag: „2 · 1 = 2 < 2,3 · 1,4 < 2,5 · 1,6 = 4“.
- **B, Lösungen, alle Üben-Seiten:** Die Seitenverweise zeigen auf die Erklärseite (z. B. „S. 5“ statt S. 6), weil `H.sol()` vor `ueben()/H.weiter()` aufgerufen wird. Das betrifft alle Basishefte (siehe heftübergreifend).

**Schwächen**
- *hoch:* Im Standardheft gibt es kein Ausblenden der Gerüste. In Training 1–3 sind Zerlegung und Tafelkopf immer vorgegeben, die Anweisung „Zeichne das Malkreuz“ passt dann nicht. Vorschlag: In Training 1 bei a)–b) alles vorgeben, bei c)–d) nur das leere Gitter, bei e)–f) kfeld. Training 2 und 3 entsprechend.
- *hoch:* Typische Fehler werden nicht geübt: die Null im Stellenwert (305 · 26 lässt den Zehner weg, ohne darüber zu sprechen) und das Komma bei 0,4 · 0,8 (3,2 / 0,032). Vorschlag: Je eine Aufgabe „Finde den Fehler“ in Training 2 und 3 (z. B. 13 · 24 = 200 + 12, 0,4 · 0,8 = 3,2).
- *mittel:* B, S. 10: Die Zerlegungen 9 · 6 = 5 · 6 + **4** · 6 und 8 · 8 = 5 · 8 + **3** · 8 nutzen keine Kernaufgabe im Sinn des Merksatzes. Besser 10 · 6 − 1 · 6 oder 8 · 8 = 10 · 8 − 2 · 8. Die Anweisung „Die Linie zeigt 5 Reihen“: Es gibt keine Linie, sondern volle und leere Punkte. Den Text anpassen.
- *mittel:* B, S. 9 c): Die Anweisung lautet „10 · minus 1 · leichter“. Neu: „Bei c) rechne 10 mal 4 minus 1 mal 4.“ Dazu ein Bild mit 10 Reihen, eine davon durchgestrichen.
- *mittel:* S, Training 4 sagt „Länge mal Breite“. Das bricht die Begriffe Höhe/Breite. Vorschlag: „Fläche = Höhe mal Breite (bei Beeten: Länge mal Breite)“.
- *mittel:* S, Brücke B d) (x + 4)(x − 2): Negative Teilflächen gibt es im Flächenmodell nicht. Einen Hinweis „Das Feld −2 wird abgezogen“ ergänzen oder die Aufgabe ins Plusheft verschieben.
- *niedrig:* P, S. 5: 99² = (100 − 1)² kommt vor der Einführung von (a − b)² (Aufg. 2). Ersetzen durch 31² oder die Reihenfolge tauschen. P, Rätsel a): Das leere Feld oben links mit „?“ kennzeichnen. In der Lösung „Zeile 4 (80 : 20)“ statt „(28 : 7)“ schreiben.
- *niedrig:* B, Selbstcheck 1 und 6 haben nur ein Ergebniskästchen (12 · 15 = □). Vier Teilfelder vorgeben. Lösung 3) an die Lücke anpassen („2 · 8; 56“).

---

## Konzept 7: Anteil am Streifen

**Kurzurteil.** Das Streifenmodell ist gut gewählt und sauber gestuft: Stammbrüche, Zähler/Nenner, Anteil einer Menge, Verfeinern, Vergleichen, Zehntel. Standard und Plus schließen fachlich richtig an (Erweitern, Addieren, Prozent, Wahrscheinlichkeit; ägyptische Brüche, Perioden). Ein Layoutfehler macht aber ausgerechnet das Vergleichen am Streifen unbrauchbar.

**Fehler, die korrigiert werden müssen**
- **B, S. 12 (Verfeinern-Üben) und S. 14 (Vergleichen-Üben):** Der obere Streifen steht hinter dem Label „a)“ und ist darum um etwa 7 mm gegenüber dem unteren versetzt. Die Kinder vergleichen deshalb falsch, z. B. wirkt bei d) 2/3 größer als 4/6. Der untere Streifen muss bündig darunter stehen: Label in eine eigene Zeile setzen (wie auf S. 11/13) oder den unteren Streifen um die Labelbreite einrücken.
- **B, S. 6 (Stufe 1 Üben):** „Der Streifen ist 7,4 cm lang“, geteilt werden soll in 3, 5, 6 und 8 Teile (2,47 / 1,48 / 1,23 / 0,925 cm). Das kann ein Basis-Kind nicht messen. Vorschlag: Streifen 6 cm (3 / 2 / 1,5 / 1,2 / 1 / 0,75 cm) oder 12 cm einspaltig. Die Kontrollzeile „1/2 · 1/4 · 1/8“ passt nicht zu Schraffieraufgaben und sollte wegfallen.
- **P, Titelseite:** Die drei Streifen stehen nebeneinander und laufen über den Seitenrand hinaus (`\par` wirkt im Cover-Bild nicht). Sie müssen in einer tabular/minipage untereinander stehen.
- **S, S. 9, Training 5:** Der Hinweis „Erweitere auf Hundertstel“ ist bei 1/8 nicht ausführbar (12,5/100 ist kein Bruch mit ganzzahligem Zähler). Entweder 1/8 ersetzen (z. B. 7/50) oder ergänzen: „1/8 = 125/1000 = 12,5 %“.

**Schwächen**
- *hoch:* Der wichtigste Fehler aus dem Lehrertext (ungleich große Teile) wird nirgends geübt. Vorschlag in B, Stufe 1: „Ist das ein Viertel? ja/nein, warum?“ mit drei Streifen, von denen einer ungleich geteilt ist.
- *hoch:* S, Training 3 übt den Kernfehler 1/4 + 1/6 = 2/10 nicht. Eine Aufgabe „Ali rechnet … Erkläre am Streifen“ ergänzen.
- *mittel:* B: Die Brüche in Anweisungen stehen als kleine `\frac` im Fließtext (z. B. „Schraffiere ½“). Für Basis überall `\dfrac` und eine größere Schrift verwenden.
- *mittel:* P, S. 4: Bei 2/3 und 3/5 zeigt der Streifen mit b Teilen die Zerlegung nicht (½ ist auf 3 oder 5 Teilen nicht abgrenzbar). Streifen mit 6 bzw. 10 Teilen nehmen.
- *mittel:* P, Perioden: Die Lösungen geben nur Ziffernfolgen an. Die Periode benennen und mit Periodenstrich schreiben (0,3̅, 0,0̅9̅, 0,1̅4̅2̅8̅5̅7̅).
- *niedrig:* B, S. 16: „0,6 = □/10 = □“ fragt die gegebene Zahl noch einmal ab. Bei den Kommazahl-Aufgaben genügt □/10. S: Im Lehrertext steht „Zahl am Pfeil“, die Aufgaben haben keine Pfeile. S, Brücke A: In den Lösungen a) und d) fehlt der 10-%-Schritt.

---

## Konzept 8: Waage

**Kurzurteil.** Die didaktische Linie ist vorbildlich: relationales Gleichheitszeichen, Ergänzen, beide Seiten, Box, mehrere Boxen. Die Gerüste mit Umformungsstrich und Probe sind gut. Die Waagenzeichnung selbst widerspricht aber an zwei Stellen dem Modell. Dazu kommt ein Programmierfehler in den Kontrollzeilen.

**Fehler, die korrigiert werden müssen**
- **B, S. 5/6 (Stufe 1):** Auch ungleiche Seiten (4 + 4 | 9; 9 | 4 + 6; 4 + 4 | 3 + 6) sind als waagerechte Waage im Gleichgewicht gezeichnet. Das Bild beantwortet die Frage also falsch. Es braucht eine gekippte Waage (Parameter für den Neigungswinkel) oder für diese Aufgaben einen neutralen Balken mit Fragezeichen.
- **B, S. 11–14, S S. 7/11, P Titel:** Die Aufhängeschnüre laufen quer durch die Boxen, sodass sie **durchgestrichen** aussehen. Im Waagemodell heißt das „weggenommen“. Bei 4 bis 5 Boxen schrumpft die Waage außerdem stark (B, S. 14 c, e), und die Schalen hängen schief unter dem Balken. Vorschlag: Schnüre zu Schalenenden, die breiter sind als die Last, oder kurze senkrechte Bügel. Feste Bildbreite, die Schale wächst mit.
- **S, S. 6–8, Kontrollzeilen Training 2–4:** Dort stehen Bruchstücke wie „35 | : 5:“ und „12 | : 3:“ statt der Lösungen, weil `s.split("x = ")[1]` am ersten „…x = “ (z. B. „5x = 35“) trennt. Korrektur: `s.rsplit("x = ", 1)[1]`.
- **S, S. 12, Brücke B:** Die Anweisung sagt „x = 1, 2 und 5“, die Tabelle hat keine Spalte x = 5. Spalte ergänzen.
- **P, S. 6, Lösung 4):** „beim Wegbringen von −x dreht sich das Zeichen“ ist falsch. Addiert man x, dreht sich nichts (5 > 2 + x ⇒ 3 > x). Das Zeichen dreht sich nur beim Multiplizieren mit −1. Die Lösung entsprechend umschreiben.
- **S, S. 9/10:** Aufgabe 4 wird umbrochen, S. 10 ist fast leer. Den Abstand verkleinern oder Aufgabe 4 als Ganzes auf S. 10 setzen.

**Schwächen**
- *hoch:* Die Gerüste im Standardheft werden nicht ausgeblendet. Training 1–4 haben dieselben Zeilen „___ | □“. Vorschlag: In Training 3 nur noch Strichzeilen, in Training 4 kfeld. Die Zeilenzahl in Training 4 d)–f) reicht nicht (Ausmultiplizieren und 3 Umformungen), eine Zeile mehr einplanen.
- *hoch:* Der Gleichheitszeichen-Fehler in Rechenketten (3 + 4 = 7 + 2 = 9) fehlt, obwohl er der Anlass des Konzepts ist. In B, Stufe 1 Üben eine Aufgabe „Stimmt das?“ ergänzen.
- *mittel:* P, Ungleichungen: Es gibt keinen Platz für die Umformungen, nur Zahlenstrahl und „x □“. Zwei Strichzeilen ergänzen und den Zahlbereich nennen (ganze Zahlen markieren oder Strecke zeichnen).
- *mittel:* P, Forschen 4: Die Brüche sind mit Schrägstrich gesetzt (x/3, 3x/4). Echte Bruchstriche verwenden (`\dfrac{x}{3}`).
- *mittel:* P, Waagerätsel: Hier gibt es kein einziges Waagenbild. Kreis/Dreieck/Quadrat als Bildwaagen zeichnen.
- *niedrig:* B, S. 12 f): x + 6 = 6 ergibt eine Box mit dem Gewicht 0, das passt nicht zum Gegenstandsbild. Ersetzen. In B, S. 13 Jetzt du ist dreimal x = 4, die Zahlen bitte variieren. S, Training 1: Bei x − 8 und x : 4 trägt die Waage nicht, ein Verweis auf Konzeptheft 5 (Umkehraufgabe) wäre sinnvoll.

---

## Konzept 9: Koordinatensystem und Vektor

**Kurzurteil.** Gut angelegt: Der Zahlenstrahl wird in die Fläche fortgesetzt, der Vektor erscheint als Verschiebungsanweisung, Pfeile werden hintereinander gesetzt. Im Standardheft folgen vier Quadranten und der Spaltenvektor, im Plusheft Parallelogramm, Kollinearität, Scheitelverschiebung und Raum. Die Schreibweise P(x|y) ist richtig. Die Spaltenschreibweise wird aber in den Lösungen und bei Dezimalzahlen nicht eingehalten.

**Fehler, die korrigiert werden müssen**
- **S und P, Lösungsteil:** Alle Vektoren stehen in Punktschreibweise, z. B. „(3|4)“, „AB = (4|1)“, „Vektor (6|8)“. Das widerspricht der eigenen Festlegung (Lehrertext S. 3) und vermischt Punkt und Vektor. In `H.sol` Vektoren als `\begin{pmatrix}…\end{pmatrix}` setzen. Nur Punkte bleiben (x|y).
- **S, S. 6 f) und S. 7 e):** Dezimalkommas im Spaltenvektor werden als „1, 5“ bzw. „2, 5“ gesetzt, was wie zwei Zahlen aussieht. Lösung: `{,}` oder das Paket icomma.
- **B, Lösungen:** Die Seitenverweise der Üben-Aufgaben sind falsch (siehe heftübergreifend).

**Schwächen**
- *hoch:* Im Basisheft kommt die Spaltenschreibweise nie vor. Der Übergang zu Standard, wo der Vektor sofort als Spalte steht, ist zu steil. Vorschlag für B, Stufe 3/4: einen Kasten „So schreibt man den Pfeil“ mit Spalte (rechts oben / hoch unten) und in Stufe 4 eine Zeile mit Spaltenvektoren. (Vektoren sind im KLP Sek I NRW nicht verbindlich. Der Spaltenvektor ist Oberstufen-Schreibweise und als Brücke vertretbar, er sollte dann aber angebahnt werden.)
- *hoch:* B, Stufe 3: Das Pfeilbild zeigt nur die Schräge. Für Basis gehört der Treppenweg (3 rechts, 1 hoch) gestrichelt dazu, wie in Stufe 1 schon für Punkte (`steps`).
- *mittel:* Der Fehler „Kästchen statt Linien zählen“ steht im Lehrertext, wird aber nicht geübt. Eine Aufgabe „Mia sagt A(4|3) liegt hier …, stimmt das?“ ergänzen, außerdem einen Punkt zwischen den Gitterlinien als Fehlerbild.
- *mittel:* Negative Verschiebungen (nach links/unten) fehlen in Basis ganz. Ein Satz mit Pfeil nach links im 1. Quadranten (z. B. von (5|3) nach (2|1)) würde Standard vorbereiten.
- *mittel:* P, Raum: Es gibt kein Schrägbild des Würfels mit Achsen. Eins ergänzen, sonst sind 8 Ecken für viele nicht vorstellbar.
- *niedrig:* B, S. 12: a) und b) haben beide die Lösung (6|4), die Zahlen bitte variieren. B, S. 9: Alle drei Aufgaben heißen „B“. S, Training 2 a) ist identisch mit dem Vorweg-Beispiel. P, Aufg. 1/1 ist identisch mit S, Training 3/3. Den Merksatz „Ein Vektor ist Endpunkt minus Anfangspunkt“ präzisieren: „Den Vektor von A nach B erhalte ich mit Ende minus Anfang.“

---

## Heftübergreifende Punkte

1. **Seitenverweise in den Lösungen aller Basishefte:** Üben-Lösungen verweisen auf die Erklärseite. Ursache ist `sol()` vor `ueben()`/`weiter()`. Korrektur: In `ueben()` die gesammelten Lösungen des Abschnitts auf das neue Label umhängen, oder `weiter()` vor dem Sammeln aufrufen. Dabei Üben-Lösungen mit eigener Kennung („Üben a)“) unterscheiden, weil a)–d) jetzt doppelt vorkommen.
2. **Ausblenden der Gerüste im Standardheft** fehlt in 6, 8 und 9 weitgehend (Autorvorgabe). Ein Schema für alle Hefte: Training 1 volles Gerüst, Training 2 Teilgerüst, ab Training 3 nur kfeld.
3. **Fehler finden:** Keines der vier Hefte hat Aufgaben, in denen ein typischer Fehler erkannt und erklärt werden soll. Je Standardheft eine solche Aufgabe würde die Lehrertexte („Häufige Fehler“) einlösen.
4. **Plus-Hefte:** 2 bis 3 von 12 Seiten sind „Platz für Nebenrechnungen“ (8P und 9P je 25 %). Besser eine weitere Forschen-Seite pro Heft.
5. **Bildgrößen:** Brüche im Fließtext (7B, 7S Vorweg, 9P) und volle Waagen (8B) werden zu klein. Für Basis eine Mindestschriftgröße für Bildbeschriftungen festlegen.
6. **Toner:** Die großen Punktefelder in 6B mit voll schwarzen Punkten (bis 60 Stück) und die hellblau gefüllten Malkreuze sind vertretbar. Man könnte die Punkte als Kreise mit 60 % Grau setzen.
