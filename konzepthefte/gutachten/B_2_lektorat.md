# Gutachten Gruppe B (Konzepthefte 6–9), 2. Gutachter: Lektorat

Grundlage: alle 12 PDF (ohne _EvT/_eduki) Seite für Seite als Bild angesehen, Texte und Lösungen per pdftotext gegengelesen, Stellen in krm/kan/kwa/kks.py, heftlib.py und common.py nachgeschlagen. Die Punkte aus B_1_didaktik.md wiederhole ich nicht. Wo ich ergänze oder widerspreche, steht „zu B_1“ dabei. Seitenzahlen sind die gedruckten Seitenzahlen.

---

## Konzept 6: Malnehmen am Rechteck

**Kurzurteil.** Die Sprache ist überwiegend kurz und kindgerecht, und die Lösungen stimmen. Es gibt aber drei Satzfehler: Formeln werden in den Erklärkästen umbrochen, im Plusheft steht ein Doppelwort, und Tausender werden uneinheitlich geschrieben. Die Arbeitsanweisungen auf den Üben-Seiten wechseln zwischen Imperativ, Infinitiv und Satzfragmenten.

**Fehler, die korrigiert werden müssen**
- **P, S. 11, Lösung Forschen 2/2):** „nimmt man zwei Streifen **ab weg**“. Ändern in „nimmt man zwei Streifen weg“.
- **P, S. 11, Lösung 2 e)/f):** „10 000“ steht neben „10000“ und „10816“. Einheitlich mit schmalem Leerzeichen setzen: „10 000 + 800 + 16 = 10 816“ (wie in S, „12 000“ und „14 852“).
- **B, S. 9, 11, 13, 15; S, S. 4 und 10; P, S. 6:** Im Erklärkasten brechen Formeln um, z. B. „3 · 7 =⏎21 Kästchen“, „4 · 3 =⏎12“, „13 = 10 +⏎3“, „= ⏎3,22“, „3⏎· 5 = 15“, „Rechne damit 52⏎· 48“. Für Basis-Kinder ist das ein Lesehindernis. Kurze Rechnungen mit `\mbox{…}` oder geschützten Leerzeichen (`~`) setzen.
- **S, S. 16, Lösungen Brücke B:** Zwischen Aufgabe und Ergebnis fehlt das Gleichheitszeichen („(x + 2)(x + 4) x² + 6x + 8“). Einfügen.

**Schwächen**
- *hoch:* Die Operatoren auf den Üben-Seiten von B sind uneinheitlich: „Höhe mal Breite.“ (S. 12), „Teilflächen eintragen, dann zusammenzählen.“ (S. 14), „Vier Teilflächen, dann zusammenzählen.“ (S. 16). Auf den Jetzt-du-Seiten steht dagegen der Imperativ. Einheitlich: „Schreibe die Malaufgabe. Rechne.“ / „Schreibe die Teilflächen ins Malkreuz. Zähle zusammen.“
- *hoch:* B, S. 8: „Das Bild zeigt eine der beiden Aufgaben. Welche?“ Es gibt aber kein Feld zum Markieren, die Kästchen verlangen die Tauschaufgabe. Neu: „Schreibe die Tauschaufgabe. Kreise die Aufgabe ein, die das Bild zeigt.“
- *mittel:* Die Begriffe wechseln zwischen den Niveaus: B sagt „Teilflächen“, S führt im Vorweg ohne Brücke „Teilprodukte“ ein. Vorschlag für S, S. 4: „Teilprodukte (das sind die Teilflächen)“.
- *mittel:* B, S. 7: Aufgabe „2 Welche Aufgabe ist leichter?“ trägt eine Nummer, es gibt aber keine Aufgabe 1 (die Jetzt-du-Aufgabe ist ohne Nummer). Entweder „1“ vor Jetzt du setzen oder die 2 streichen und die Aufgabe als e)/f) in den Kasten holen.
- *mittel:* B, S. 15/16: Beim großen Malkreuz fehlt die Malaufgabe („12 · 23 =“). Auf S. 13/14 steht sie dagegen. Ergänzen, sonst ist das Ergebnis keiner Aufgabe zugeordnet.
- *mittel:* P, S. 8, Forschen 5/3: Antwortlinie fehlt (1 und 2 haben eine). P, S. 4/3 „Probiere mit Tabelle“ → „mit einer Tabelle“. „(Lattice)“ streichen oder „englisch: lattice“ schreiben.
- *niedrig:* S: Viermal „Berechne die Fläche mit Malkreuz“ → „mit dem Malkreuz“. S, S. 4 und im Inhalt: Doppelpunkt doppelt („Vorweg: Kurz und bündig: das Malkreuz“). Besser: „Vorweg – Kurz und bündig: das Malkreuz“.
- *niedrig:* S, S. 15, Lösung 3 e): „0,32 = 0,32“ ist sinnlos. Dort das Teilprodukt zeigen: „0,4 · 0,8 = 0,32 (4 · 8 = 32, zwei Stellen nach dem Komma)“. Ebenso in S, Lösung Brücke C a): statt „3/8 = 3/8“ lieber „3/8 (nicht kürzbar)“.
- *niedrig:* B, S. 4, Wortliste: „das Malkreuz – ein Rechteck in Teile zerlegt“ → „ein Rechteck, das in Teile zerlegt ist“.

---

## Konzept 7: Anteil am Streifen

**Kurzurteil.** Gut lesbare Hefte mit einheitlichem Streifenbild. Die Begriffe sind zwischen den Niveaus aber nicht verzahnt (verfeinern/erweitern, gleicher/gemeinsamer Nenner/Hauptnenner). Einige Anweisungen sind elliptisch oder doppeldeutig. In den Lösungen und in einer Schülertabelle stehen Schrägstrich-Brüche, während die Aufgaben echte Bruchstriche haben.

**Fehler, die korrigiert werden müssen**
- **S, S. 5, Training 1:** „Erweitere oder kürze **so weit wie möglich**“ passt nicht zu a)–d). Dort ist der Zielnenner vorgegeben, und erweitern kann man beliebig weit. Neu: „Ergänze den fehlenden Zähler oder Nenner. Schreibe dazu, womit du erweitert oder gekürzt hast.“
- **B, S. 9, Jetzt du:** Bei a)–d) rutscht das letzte Ergebniskästchen in die nächste Zeile (unter „· 1 =“). Die Zeile kürzen (z. B. „15 : 3 = □; □ · 1 = □“) oder einspaltig setzen.
- **B, S. 10 (Stufe 3 Üben):** Zwei Kästchen „□ , □“ ohne Rechenzeichen. Das Kind weiß nicht, was hinein soll. Gerüst wie auf S. 9: „16 : 2 = □, □ · 1 = □“.
- **S, S. 6 (Training 2) a)–f):** Es fehlt der Auftrag zum Vergleichen, obwohl ein Vergleichskästchen da ist. Ergänzen: „Setze <, > oder = ein.“

**Schwächen**
- *hoch:* B, Titel Stufe 1 „Halbe, Viertel, Achtel“: Jetzt du und Üben verlangen auch Drittel, Fünftel, Sechstel und Zehntel. Titel ändern in „Gleich große Teile“.
- *hoch:* B, S. 6 „Teile in 2 gleiche Teile“ und P, S. 8 „Teile ein Rechteck … so in Teile“: Verb und Nomen sind gleich. Für Kinder mit Förderbedarf Sprache ist das missverständlich. Vorschlag: „Zerlege den Streifen in 2 gleich große Teile.“
- *hoch:* Begriffe über die Niveaus: B „verfeinern“ → S „erweitern“ ohne Verbindung. S, Vorweg ergänzen: „Erweitern heißt: den Streifen verfeinern.“ „Gleicher Nenner“ (S, S. 7), „gemeinsamer Nenner“ (Lehrkraftseite) und „Hauptnenner“ (Lösung 2 g) auf „gemeinsamer Nenner“ vereinheitlichen.
- *mittel:* Das zentrale Verb im Basisheft ist „schraffieren“, auf dem Titel steht aber „färben“, und das Wort fehlt in „Wörter, die du brauchst“. Den Titel in „teilen, schraffieren, vergleichen“ ändern und die Wortliste ergänzen: „schraffieren – mit Strichen ausmalen“, dazu „das Zehntel“, „die Kommazahl“.
- *mittel:* S, S. 9: In der Schülertabelle stehen „3/4“, „75/100“ mit Schrägstrich. Dort echte Brüche setzen (`\dfrac`). Die Lösungsteile aller drei Hefte ebenso (oder zumindest im Basisheft).
- *mittel:* S, S. 10, Brücke A: Die Aufgaben a)–f) haben keinen Auftrag. Ergänzen: „Rechne mit dem Streifen. Schreibe die Zwischenschritte auf.“ In e) „Wie viel %“ → „Wie viel Prozent“. Lösungen mit Einheit in jeder Größe: „8 € · 2 = 16 €“ statt „8 · 2 = 16 €“. Bei d) den Schritt „10 % = 120 €“ zeigen.
- *mittel:* S, S. 11, Brücke B: „Gib die Wahrscheinlichkeit als Bruch an, gekürzt.“ → „Gib die Wahrscheinlichkeit als gekürzten Bruch an.“ Die Lösungen e)/f) geben zusätzlich Prozent an, die nicht verlangt sind. Vereinheitlichen.
- *niedrig:* B, S. 7 Merke: „Der Nenner sagt, in wie viele Teile. Der Zähler sagt, wie viele genommen.“ Ohne Verb ist das schwer nachzusprechen. Neu: „… in wie viele Teile der Streifen geteilt ist. … wie viele Teile genommen sind.“
- *niedrig:* P, S. 12, Lösung Forschen 4/1): Einheit und Format sind uneinheitlich („1100; 1210; … 1464,10; 1610,51 €“). Alle Beträge mit zwei Nachkommastellen und €. „1,07 hoch 10“ als Potenz setzen. P, Lösung Forschen 2 a) „1/8 = 1/8“ → „1/8“.

---

## Konzept 8: Waage

**Kurzurteil.** Die Anweisungen sind im Basisheft vorbildlich knapp. Die Schreibweise der Umformungen ist aber nicht festgelegt, und in den Lösungen ist sie mehrdeutig: Der Doppelpunkt steht als Trenner und als Geteilt-Zeichen. Das hat auch den Kontrollzeilenfehler verursacht (zu B_1). Einige Sachaufgaben haben keine Frage.

**Fehler, die korrigiert werden müssen**
- **B, S. 19; S, S. 15/16; P, S. 12, Lösungen:** „| − 4: 2x = 6 | : 2: x = 3“. Der Doppelpunkt ist hier zugleich Trenner und Divisionszeichen. Einheitlich mit Pfeil wie im Vorweg von S: „| − 4 → 2x = 6 | : 2 → x = 3“. Bei S, Training 4 d)–f) und Brücke A fehlt zusätzlich ein Trenner zwischen Aufgabe und erstem Schritt („4(x + 2) = 2x + 18 4x + 8 = …“).
- **S, S. 9, Training 5/1 und 5/3:** Es gibt keine Frage. Ergänzen: „Welche Zahl denkt sich Lea?“ und „Wie alt sind Tom und Mia?“
- **S, S. 9, Training 5:** Die Anweisung verlangt „die Lösung“, das Gerüst hat aber nur „x ist / Gleichung / Antwort“. Zeile „Lösung: x =“ ergänzen. Auch die Lösungen nennen nie „x ist …“. Ergänzen, z. B. „x = Alter von Mia; x + x + 3 = 25; x = 11“.
- **S, S. 12, Brücke B:** Die Lösungen sind mit a)–f) bezeichnet, die Tabellenzeilen haben keine Buchstaben. Zeilen mit a)–f) beschriften.
- **B, S. 5/6:** Das Zeichen ≠ wird verlangt, aber nirgends erklärt. In Merke oder Wortliste ergänzen: „≠ heißt: nicht gleich viel.“

**Schwächen**
- *hoch:* Die Gerüste wechseln innerhalb von B. Auf S. 9 steht „Links: □ Also: …“, auf S. 10 „… (Links: □)“ hinten. Dieselbe Reihenfolge wie auf S. 9 verwenden. Auf S. 14 ist der zweite Schritt „□ | □ x = □“ ohne Beschriftung unverständlich. Wie auf S. 13 schreiben: „2x = □ | : 2“, „x = □“.
- *mittel:* Die Merksätze haben unterschiedliche Formen: „Ich rechne zuerst …“ (S. 9), aber „Erst die Gewichte wegnehmen. Dann … teilen.“ (S. 13). Zum Nachsprechen durchgehend die Ich-Form: „Ich nehme erst die Gewichte weg. Dann teile ich durch die Anzahl der Boxen.“
- *mittel:* Verben: B „wegnehmen“, S „wegbringen“ (S. 6), P „Mache die Brüche weg“ (S. 7). Für S/P „auf beiden Seiten … abziehen/addieren“ bzw. „Multipliziere beide Seiten mit dem Nenner“.
- *mittel:* P, S. 5, Aufgaben 1–4 haben keinen Auftrag (nur Gleichung und „Antwort:“). Ergänzen: „Forme um. Wie viele Lösungen gibt es?“ P, S. 8/2: „Minuten frei“ → „alle Minuten inklusive“. In der Lösung „Ab mehr als 200 Minuten“ → „Bei mehr als 200 Minuten“.
- *mittel:* S, S. 11, Brücke A: Die Aufgaben haben keinen Auftrag („Löse.“). Die Lösungen benutzen „subtrahieren“, das Beispiel zeigt nur „addieren“ und „einsetzen“. Im Kasten einen Satz ergänzen.
- *niedrig:* B, S. 15, Selbstcheck „das Gleichheitszeichen erklären“, die Prüfaufgabe verlangt aber Einsetzen. Neu: „das Gleichheitszeichen richtig setzen“. B, Lösungen Stufe 2: „Es fehlt 4“ neben bloßem „6“. Vereinheitlichen.
- *niedrig:* Inhalt S: „Brücke A: Zwei Waagen: Gleichungssysteme“ (doppelter Doppelpunkt). P, Lösung 2/1 „2x weg: 3 = 5 ist falsch: keine Lösung“ ebenso.

---

## Konzept 9: Koordinatensystem und Vektor

**Kurzurteil.** Klar aufgebaut, mit guten Anweisungen in Basis. Die Richtungswörter wechseln aber zwischen „nach rechts/nach oben“ und „rechts/hoch“. Typografisch fallen der Apostroph statt Strich bei A′, ein Bindestrich als Minus und „=“ bei gerundeten Werten auf. Zu B_1: Die Spaltenschreibweise in den Lösungen teile ich. Ergänzend fehlt bei Vektorbezeichnungen wie „AB“, „BC“ der Pfeil.

**Fehler, die korrigiert werden müssen**
- **S, S. 16, Lösung Brücke A b):** „(2|-4)“ mit Bindestrich. Ursache: `kks.py` Z. 163 setzt `%d`. Über `nz()`/`de()` mit echtem Minus (−) ausgeben.
- **S, S. 16, Lösung Brücke B c)/e):** „√(1 + 1) = 1,41“, „= 5,39“. Gerundete Werte mit „≈“ angeben (P macht es richtig). Aufgabentext „auf zwei Stellen gerundet“ → „auf zwei Nachkommastellen gerundet“.
- **B, S. 9/10/15; S, S. 4/6/16:** „A’“, „P’“, „B’“ sind mit typografischem Apostroph gesetzt (Quelltext `A'` im Textmodus). Richtig ist der Strich: `A$'$` → A′.
- **S, S. 16, Lösung Brücke C e):** „x1 + (x2 − x1) : 2“. Die Indizes sind nicht tiefgestellt, die Aufgabe hat sie aber tiefgestellt. Angleichen.
- **P, S. 6, Kasten:** Die Formel bricht um („y = (x⏎− d)² + e“). Mit `\mbox`/Mathemodus schützen. Ebenso S, S. 9 „Steigung m⏎= 2 : 1“ und B, S. 11 Jetzt du („3 rechts, 2⏎hoch“).

**Schwächen**
- *hoch:* B mischt „nach rechts / nach oben“ (Stufe 1–3, Wortliste, Titelseite) mit „rechts / hoch“ (Merke S. 7, Stufe 4, Selbstcheck). Die Merkhilfe der Lehrkraftseite („Erst gehen, dann springen“) taucht im Schülerteil nicht auf. Vorschlag: durchgehend „nach rechts … nach oben“, „Hoch-Schritte“ → „Schritte nach oben“. Die Merkhilfe entweder in den Merksatz Stufe 1 übernehmen oder streichen.
- *mittel:* Schreibweise des Bildpunkts: B/S schreiben in Aufgaben „P′ = (□|□)“, in Vorweg und Lösungen „P′(5|4)“. Einheitlich „P′(□|□)“.
- *mittel:* Vektorbezeichnungen ohne Pfeil: S, S. 7/3 „Der Vektor von A nach B“ ist gut. In P, S. 5/2 und in den Lösungen („AB = …“, „D = A + BC“) aber `\overrightarrow{AB}` setzen. „D = A + BC“ addiert formal Punkt und Vektor. Besser: „D = A + BC“ mit Pfeil als „Verschiebe A um BC“ schreiben.
- *mittel:* S, S. 7/3 „Ein Viereck ABCD mit A(1|1), …“ ist kein Satz. Neu: „Gegeben ist ein Viereck ABCD mit …“. S, S. 5/2: Die Lösung nennt Quadranten I–IV, die Nummerierung wird aber nicht eingeführt. Eine Skizze mit I–IV in den Kopf von Training 1 setzen.
- *mittel:* P, S. 6/1 „Schreibe die Gleichung und den Scheitelpunkt auf“: Es gibt nur ein Feld „y = ___“. „Scheitel ( | )“ ergänzen. P, S. 7/1 und S. 8/2: Antwortzeilen bzw. Zeilen für die Punkteliste fehlen.
- *niedrig:* Zahlen an den Achsen (S, S. 5/8/9; P, S. 4/6/8) werden von Gitterlinien durchkreuzt und liegen im negativen Bereich dicht an der Achse. Achsenbeschriftung mit weißem Hintergrund (`fill=white, inner sep=1pt`) setzen.
- *niedrig:* Lehrkraftseite B: „Pfeilzahl“, S: „Vektorzahl“. Kunstwörter vermeiden: „die Zahlen des Vektors“. S, Brücke C ist ohne Aufgabennummer, Brücke A/B haben „1“, „2“. Vereinheitlichen.

---

## Heftübergreifende Punkte

1. **Impressum (common.py, Z. 319):** Für Basis steht „Verstehen mit Bild, Üben mit Bild, **Legematerial**“. Das stimmt nur für Konzeptheft 1. Die Hefte 6–9 haben kein Legematerial, die Titelseite nennt „Lösungen“. Text je Heft als Parameter übergeben oder neutral schreiben: „Verstehen mit Bild, Üben mit Bild, Selbstcheck“. (Fehlende Anschrift/ISBN ist laut Vorgabe gewollt und kein Mangel.)
2. **Inhaltsverzeichnis:** In allen 12 Heften fehlen die Einträge „Lösungen“ (und ggf. „Platz für Nebenrechnungen“). Für ein Verlagsprodukt ergänzen.
3. **Lehrkraftseite uneinheitlich:** Basis hat Ziel/Bild/Zwischenschritte/Häufige Fehler, Standard und Plus haben nur Ziel/Zwischenschritte (9S zusätzlich „Schreibweise“). Für Standard und Plus „Häufige Fehler“ und einen Satz „Anschluss an Basis/Plus“ ergänzen.
4. **Selbstkontrolle-Zeile:** Wenn sie umbricht, beginnt die zweite Zeile mit „·“ (6S S. 5, 7B S. 12, 7S S. 5/7, 8S S. 5/8, 9B S. 6). Den Trenner mit dem folgenden Wert koppeln (`\nolinebreak` vor „·“ bzw. `~·~`).
5. **Formelumbrüche im Fließtext:** Rechnungen sind als Text mit normalen Leerzeichen gesetzt und brechen deshalb mitten in der Gleichung um. Eine Hilfsfunktion in heftlib (z. B. `rech()` → `\mbox{}`) für alle kurzen Rechnungen einführen.
6. **Lösungsteil:** Brüche mit Schrägstrich, Hochzahlen und Indizes als Fließtext, Vektoren als Punkte (zu B_1). Mittelfristig die Lösungen im Mathemodus setzen. Mindestens im Basisheft echte Brüche verwenden.
7. **Merksätze und Operatoren:** Durchgehend Ich-Form in Merksätzen und Imperativ in Arbeitsanweisungen („Schreibe …“, „Rechne …“). Keine Infinitive („… eintragen, dann zusammenzählen“) und keine verblosen Anweisungen („Höhe mal Breite.“, „Jede Ecke wird gleich verschoben.“).
8. **Doppelte Doppelpunkte** in Titeln und Inhalt („Vorweg: Kurz und bündig: …“, „Brücke A: Zwei Waagen: …“). Halbgeviertstrich oder Umformulierung verwenden.
9. **ß:** Keine Fehlschreibung gefunden. Die Seitenzahlen (20/16/12) sind Vielfache von 4, Name/Klasse/Datum stehen auf allen Aufgabenseiten.
