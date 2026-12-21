# Gutachten 4: Lektorat (Schulbuchverlag, Mathematik Sek I)

Gutachter: Lektor für Mathematik-Lehrwerke der Sekundarstufe I, Schwerpunkt Textredaktion, Stilblatt, Satz und Bild-Text-Abgleich.
Gegenstand: Reiter „Grundkonzepte“ in mathe-werkzeuge.html, Version 21.12.2026, Nr. 41.
Grundlage: Quelltext (Objekt C ab Zeile 17238, Teilen am Rechteck ab Zeile 16767 und 17333, Themenliste Zeile 2024 bis 2044, Bildfunktionen ab Zeile 17024), dazu Ansicht mit Playwright am Desktop (1400×900, alle Schritte offen), die vier Modi von Teilen am Rechteck mit eigenen Eingaben (156 : 12, 161 : 12, 7,5 : 3, 7,1 : 3, Ausklammern linear und quadratisch, Terme teilen), ein Sprung samt Zurück-Leiste und die Vorlesetexte aus /tmp/sonderpaed/speech.json. Eigene Skripte und Screenshots liegen in /tmp/lektorat/.
Gutachten 1 bis 3 habe ich gelesen. Ihre Punkte wiederhole ich nicht. Wo ein Vorgänger ein Problem benannt hat und ich nur die konkrete Formulierung liefere, verweise ich darauf (G1, G2, G3 mit Abschnitt).

# 1 Gesamturteil

Sprachlich ist der Reiter in gutem Zustand. Rechtschreibfehler im engeren Sinn habe ich in den zehn Konzepten keine gefunden. Das Minuszeichen ist fast überall das echte Minus (U+2212), nicht der Bindestrich. Der Strich bei A′ ist ein echter Prime. Prozent und Euro stehen mit Leerzeichen. Die Ich-Form in den Schritten („Ich zerlege …“, „Ich lege ein Stück …“) ist ein guter Kniff: Sie modelliert lautes Denken und ist durchgehalten. Ein ß, das in den Grundkonzepten als SS erscheint, gibt es nicht.

Was fehlt, ist ein Stilblatt. Dieselbe Sache wird an verschiedenen Stellen verschieden geschrieben: Klassenangaben mit Schrägstrich, mit „bis“ und mit „Ab“, Brüche mal mit Bruchstrich, mal mit Schrägstrich, mal als Sonderzeichen ½, Koordinaten mal mit, mal ohne Leerzeichen um den senkrechten Strich, Malpunkt mal mit, mal ohne Leerzeichen. Dazu kommen schwankende Begriffe (Teil oder Stück, Kommazahl oder Dezimalzahl, Teilen oder Geteilt) und einige Satzbrüche durch doppelte Doppelpunkte. Einzeln sind das Kleinigkeiten. In der Summe wirkt der Reiter dadurch weniger geprüft, als er inhaltlich ist.

Drei Funde gehen über Stilfragen hinaus: Eine Fehlermeldung in Teilen am Rechteck zeigt eine falsche Zahl (aus 7,1 wird 71). Die Zurück-Leiste hat einen doppelten Doppelpunkt („Zurück zu: Konzept: Waage“). Und in der Stichprobe außerhalb des Reiters wird ß im Quiz doch als SS gedruckt, nämlich durch eine Großschreibung per CSS („GRÖSSEN UND STELLENWERTE“). Diese Seite erreicht man vom Konzept Bündeln aus mit zwei Klicks.

# 2 Vorschlag für ein Stilblatt (gilt für alle zehn Konzepte)

2.1 Trenner in Schrittüberschriften. G3 (2.1) hat gezeigt, dass „Klasse 1 · Die 10 zerlegen“ als „mal“ vorgelesen wird. Auch typografisch ist der Malpunkt als Trenner unglücklich, weil er in derselben Zeile als Rechenzeichen vorkommt (etwa „Klasse 7 · Mehrere Boxen“ über „3x + 2 = 14“). Regel: Klassenangabe und Titel mit Halbgeviertstrich und Leerzeichen trennen: „Klasse 1 – Die 10 zerlegen“. Dann steht in keiner Überschrift mehr ein zweiter Doppelpunkt, siehe 2.6.

2.2 Klassenangaben. Heute gibt es fünf Muster: „Klasse 3/4“, „Klasse 5 bis 7“, „Klasse 3 bis 10“, „Klasse 8 bis 10“, „Ab Klasse 10“. Regel: zwei benachbarte Klassen „Klasse 5 und 6“, Spannen ab drei Klassen „Klasse 7 bis 9“, offene Angaben „ab Klasse 10“. Kein Schrägstrich (das löst auch G3, 2.4). Wenn die Klassenangaben nach G1 (4.1), G2 (3) und G3 (4.1) ohnehin überarbeitet werden, sollte diese Regel gleich mitgelten.

2.3 Malpunkt und Rechenzeichen. Im ganzen Reiter stehen Leerzeichen um ·, +, −, :, = (richtig). Ausnahme: Die Umschalter im Modus Ausklammern heißen „m·x + n“ und „m·x² + n·x“. Regel: immer mit Leerzeichen, und bei Variablen den Malpunkt weglassen, wie es die App sonst tut (6x, 2ab): „mx + n“ und „mx² + nx“.

2.4 Koordinaten und Pfeile. Überall „(4|3)“ ohne Leerzeichen, aber in kks, Pfeile hintereinander, „(3 + 1 | 1 + 2)“. Regel: ohne Leerzeichen um den senkrechten Strich, auch bei Termen: „(3 + 1|1 + 2)“. Wenn G1 (3.9) mit eigener Pfeilschreibweise umgesetzt wird, die Regel dort mitführen.

2.5 Brüche. Im Text stehen Brüche mit Bruchstrich (gut). In den Bildern stehen sie mit Schrägstrich: die Streifenbeschriftungen „1/4“, „2/4“, „3/4“, „6/8“ in kan und die Skala am Zahlenstrahl in kzs, Brüche. In kpo steht „½“ als Sonderzeichen in Text und Skala (G2, 2.10, nennt nur den Text). Regel: In den Bildern Brüche ebenfalls zweistöckig setzen (SVG-Text mit kleinem Zähler, Strich, Nenner) oder mindestens denselben Bruch im Text und im Bild gleich schreiben. Das ½ durch einen gesetzten Bruch ersetzen.

2.6 Doppelpunkt. G3 (2.2) behandelt den Doppelpunkt als Vorleseproblem. Für den Lesetext gilt zusätzlich: höchstens ein Doppelpunkt pro Satz, und keiner direkt hinter einer Rechnung. Wo heute „Rechnung: Satz“ steht, wird daraus „Rechnung. Satz“ oder „Bei Rechnung …“. Konkrete Fassungen stehen in Abschnitt 3.

2.7 Zahlen mit Tausendertrennung. „3 680“, „4 000“, „1 000 000“, „4 500 000“ sind mit einem normalen Leerzeichen gesetzt. Am Zeilenende kann die Zahl dann auseinanderbrechen (am Handy bei 390 px Breite in kpo, Zehnerpotenzen, möglich). Regel: schmales geschütztes Leerzeichen (U+202F). In der Bildbeschriftung für Screenreader steht dagegen „3680“ ohne Leerzeichen. Beides vereinheitlichen. Vierstellige Zahlen können nach DIN 5008 ohne Trennung stehen. Weil die Stellenwerte hier aber das Thema sind, würde ich die Trennung beibehalten.

2.8 Ziffer oder Zahlwort. Wer zählt, schreibt Ziffern. Dieselbe Anzahl darf aber nicht im Text als Wort und im Bild als Ziffer stehen. kpo, Gleiche Faktoren: Im Text steht „drei gleiche Faktoren“, unter dem Bild „3 Faktoren“. Regel: Anzahlen, die im Bild beschriftet sind, als Ziffer. Sonst Zahlwörter bis zwölf („zwei Teile“, „vier Teilflächen“ dürfen bleiben).

2.9 Begriffe einheitlich halten
- Teil oder Stück (kan): Im Kernsatz und in „Anteil“ heißt es „gleich große Teile“ und „4 gleiche Teile“, in „Verfeinern“ „jedes Stück“, in „Vergröbern“ „je 2 Stücke“, in „Plus und Minus“ „gleich große Stücke“, in „Dezimalzahl“ „100 Stücke“. Regel: in kan immer „Teil“ und immer „gleich große Teile“. Das Wort „Stück“ ist in krd schon für die gelegten Rechteckstücke vergeben.
- Kommazahl oder Dezimalzahl: kbu, krm und krd sagen „Kommazahlen“, kan „Dezimalzahl“, der Lernpfad „6.2 Dezimalzahlen“, die Seitenleiste im Quiz „Kommazahlen“. Regel: „Dezimalzahl“ als Begriff, beim ersten Vorkommen im Reiter erklärt: „Dezimalzahlen (Kommazahlen)“. Das ergänzt G2 (4.4) um einen Begriff, der dort fehlt.
- Namen der Rechenarten: kum „Mal und Geteilt“, kzs „Geteilt: rückwärts springen“, krm „Rückwärts: Teilen“, kum „Probe beim Teilen“. Regel: Tätigkeit „malnehmen“ und „teilen“, Rechenzeichen gesprochen „mal“ und „geteilt durch“. Also „Malnehmen und Teilen“, „Teilen: rückwärts springen“ (mit der Regel aus 2.1 dann „Teilen als Rückwärtsspringen“).
- Stellenwertmaterial: kbu sagt „Stange aufbrechen“, kpo „Platte, Stange, Würfel“, in kbu selbst kommt das Wort „Platte“ nicht vor, kze spricht von „Würfelreihe“, kpo bei den Kubikzahlen von „kleinen Würfeln“. Regel: beim ersten Vorkommen in kbu die drei Namen einführen („Einerwürfel, Zehnerstange, Hunderterplatte“) und danach nur diese benutzen.
- Kästchen oder kleine Quadrate: kbu, Größen umrechnen „10 · 10 kleine Quadrate“, kpo und krm „Kästchen“. Regel: „Kästchen“.

2.10 Ansprache. Schritttexte in der Ich-Form, Bedienung in der Du-Form: Das ist sinnvoll und bis auf zwei Stellen eingehalten.
- Im Wortspeicher von krd stehen „Fragen zum Bild“ mit „man“ („Wo sieht man die Höhe?“). Regel: du.
- Die Fehlermeldungen in krd mischen Infinitiv-Bitten und Du-Imperativ in derselben Meldung („Bitte als Fläche … eingeben.“ neben „Wähle eine größere Fläche.“). Regel: überall du.

# 3 Korrekturliste (alt → neu)

Die Fundstellen sind nach Konzept und Schritt angegeben, die Zeilennummern beziehen sich auf mathe-werkzeuge.html, Nr. 41. Inhaltliche Änderungen der Vorgänger (etwa neue Schritte) setze ich nicht voraus. Wo eine Vorgängerforderung den Text ohnehin ändert, ist das vermerkt.

## 3.1 Übergreifend

1. Zurück-Leiste nach einem Sprung (Zeile 17389): „Zurück zu: Konzept: Waage“ → „Zurück zum Konzept Waage“. Technisch: in titleOf() das Präfix „Konzept: “ abschneiden oder für Konzepte eine eigene Formulierung wählen. Bei Sprüngen von Thema zu Thema bleibt „Zurück zu: Größen und Stellenwerte“.
2. Kasten „Wo kommt das vor?“ (whereCard, Zeile 17016): „In Lernreihenfolge. Tippe auf ein Thema, dann springst du dorthin.“ → „Sortiert nach Klassen. Tippe auf ein Thema, dann springst du dorthin.“ Der Satzrest „In Lernreihenfolge“ stimmt heute nicht: In kwa steht Klasse 8 vor „Klasse 7 bis 9“, in kbu Klasse 6 vor „Klasse 5/6“, in krm „Klasse 3 bis 10“ am Ende. Die Formulierung erst ändern, wenn die Reihenfolge nach G1 (Abschnitt 6, Punkt 12) gerichtet ist. Bis dahin den Satzanfang streichen.
3. Doppelte Zeilen im Kasten „Wo kommt das vor?“: In kwa erscheint „Gleichungen lösen (Knack die Box)“ zweimal (Klasse 5 bis 7 und Klasse 7). In whereFrom() Ziele, die schon in einer früheren Zeile stehen, nicht noch einmal ausgeben. (G1 nennt nur die Dopplung in kks.)
4. Schrittüberschriften aller neun Konzepte: „Klasse 1 · Die 10 zerlegen“ → „Klasse 1 – Die 10 zerlegen“ (Stilblatt 2.1). Eine Stelle im Code (Zeile 17328, s.kl + " · " + s.t).
5. Untertitel in der Kopfzeile (Themenliste Zeile 2024 bis 2044), Zeichensetzung und Anschluss an die Schritttitel:
   - kze: „erst Zehner dann Einer“ → „erst Zehner, dann Einer“
   - kks: „ein Pfeil sagt wie weit“ → „ein Pfeil sagt, wie weit“
   - kwa: „Knack die Box“ → „die Box“ (der Schritt heißt „Die Box“, „Knack die Box“ ist der Name des Erklär-Themas)
   - kpo: „kleine Hochzahlen“ → „Hochzahl 0 und negative Hochzahlen“ („kleine Hochzahlen“ benennt etwas anderes als der Schritt)
   - kzs: „Geteilt als Rückwärtsspringen“ → „Teilen als Rückwärtsspringen“ (Stilblatt 2.9)
   - kan: „Anteil, erweitern, kürzen, plus und minus, Dezimalzahl“ → „Anteil, Verfeinern und Vergröbern, Plus und Minus, Dezimalzahl“ (wie die Schritttitel; heute mischt die Liste großgeschriebene Nomen und kleingeschriebene Verben)
6. Klassenangaben (Stilblatt 2.2): „Klasse 1/2“ → „Klasse 1 und 2“, „Klasse 2/3“ → „Klasse 2 und 3“, „Klasse 3/4“ → „Klasse 3 und 4“, „Klasse 5/6“ → „Klasse 5 und 6“, „Klasse 6/7“ → „Klasse 6 und 7“, „Klasse 7/8“ → „Klasse 7 und 8“, „Klasse 8/9“ → „Klasse 8 und 9“, „Klasse 9/10“ → „Klasse 9 und 10“, „Ab Klasse 10“ → „ab Klasse 10“. Ebenso im Kasten „Wo kommt das vor?“ von krd (Zeile 17343).
7. Vorlesetext der Mitrechnen-Frage in krd (aus speech.json): „Nimm so viel wie möglich.. Möglichkeit 1: …“ → „Nimm so viel wie möglich. Möglichkeit 1: …“. Der Fragesatz endet schon mit Punkt, Predict hängt einen zweiten an. Beim Zusammensetzen nur dann einen Punkt anhängen, wenn der Text nicht schon auf . ? ! endet.

## 3.2 Teilen am Rechteck (krd)

8. Fehlermeldung bei Kommazahlen (Zeile 17362), sachlich falsche Zahl: Eingabe 7,1 : 3 ergibt „71 geteilt durch 3 geht nicht mit höchstens 3 Stellen nach dem Komma auf.“ → „7,1 : 3 geht nicht mit höchstens 3 Stellen nach dem Komma auf. Wähle andere Zahlen, zum Beispiel 7,5 : 3.“ Ursache: Ausgegeben wird d.n (die Zahl ohne Komma) statt der Eingabe. Abhilfe: K.fmtS(d.n, d.p) oder den Eingabetext verwenden.
9. Fehlermeldungen in Du-Form (Stilblatt 2.10):
   - „Bitte als Fläche eine ganze Zahl von 1 bis 9999 eingeben.“ → „Gib als Fläche eine ganze Zahl von 1 bis 9999 ein.“
   - „Bitte als Höhe eine ganze Zahl von 2 bis 99 eingeben.“ → „Gib als Höhe eine ganze Zahl von 2 bis 99 ein.“
   - „Bitte als Fläche eine Kommazahl wie 7,5 eingeben (höchstens 2 Stellen nach dem Komma).“ → „Gib als Fläche eine Dezimalzahl wie 7,5 ein, mit höchstens 2 Stellen nach dem Komma.“
   - „Bitte zwei Zahlen von 1 bis 99 eingeben.“ → „Gib zwei Zahlen von 1 bis 99 ein.“
   - „Der Teiler ist größer als die Zahl. Bitte eine größere Zahl teilen.“ → „Die Höhe ist größer als die Fläche. Wähle eine größere Fläche.“ (passt dann zu den übrigen Meldungen im Rechteckbild)
10. Schritt „Was ist noch übrig?“ mit Rest: „Darum bleibt ein Rest 5.“ → „Darum bleibt der Rest 5.“
11. Gleiche Schrittnamen in allen Modi: Zahlen und Kommazahlen „1. Stück“, „2. Stück“, Ausklammern und Terme „Erstes Stück“, „Zweites Stück“. → überall „1. Stück“, „2. Stück“.
12. Terme teilen, Schritt „Zweites Stück“: „Für 3x brauche ich x · 3. Breite 3. Fläche: (x + 2) · 3 = 3x + 6.“ → „Für 3x brauche ich x · 3. Das zweite Stück hat die Breite 3. Seine Fläche ist (x + 2) · 3 = 3x + 6.“ (wie im ersten Stück und im Modus Zahlen)
13. Ausklammern, Schritt „Aufgabe“: „Gleich hoch, aber wie hoch und wie breit?“ → „Beide Teile sind gleich hoch. Wie hoch sind sie, und wie breit?“
14. Ausklammern, Umschalter: „m·x + n“ → „mx + n“, „m·x² + n·x“ → „mx² + nx“ (Stilblatt 2.3).
15. Terme teilen, Feldbeschriftungen: „vor x²“, „vor x“, „Zahl“, „Teiler“ → „Zahl vor x²“, „Zahl vor x“, „Zahl allein“, „Zahl in (x + …)“. Heute stehen drei kleingeschriebene Satzreste neben einem Nomen. „Teiler“ fällt nach G2 (2.1) ohnehin weg.
16. Überschlag bei Kommazahlen: „ca. 8 : 3 ≈ 2,7“ → „8 : 3 ≈ 2,7“. „ca.“ und „≈“ sagen dasselbe. (Die Rechenlogik des Überschlags behandelt G2, 2.1.)
17. Wortspeicher, Zeilenname: „Zahlen:“ → „Nomen:“. Die Zeile enthält Fläche, Höhe, Breite, Stück, Rest, Term, also keine Zahlen.
18. Wortspeicher, Zeilenname: „Satzanfänge:“ → „Mustersätze:“. Die Zeile enthält ganze Sätze.
19. Wortspeicher, Trenner: Die Sätze sind mit „ · “ getrennt, und in derselben Zeile steht „12 · 10 = 120“. Gelesen wird „Ich lege ein Stück mit der Breite 10. · 12 · 10 = 120. · Übrig sind …“. → Jeden Mustersatz und jede Frage in eine eigene Zeile setzen (Liste) oder mit Semikolon trennen.
20. Wortspeicher, Fragen: „Wo sieht man die Höhe?“ → „Wo siehst du die Höhe?“

## 3.3 Zerlegen (kze)

21. Klasse 1, Über die 10: „8 + 5: Ich zerlege die 5 in 2 und 3. 8 + 2 = 10, 10 + 3 = 13.“ → „Bei 8 + 5 zerlege ich die 5 in 2 und 3. 8 + 2 = 10, 10 + 3 = 13.“
22. Klasse 2, Erst Zehner, dann Einer: „47 + 25: Ich zerlege 25 in 20 und 5.“ → „Bei 47 + 25 zerlege ich 25 in 20 und 5.“
23. Klasse 7, Terme zerlegen: Den Satz formuliert G2 (2.2) neu. Mein Zusatz: Das Wort „Fläche“ steht hier ohne Vorbereitung, denn im Bild kommt kein Wort zur Fläche vor. In G2s Fassung („Ich schreibe die Summe 6x + 18 als Produkt …“) ist das erledigt.

## 3.4 Bündeln und Entbündeln (kbu)

24. Klasse 2, Plus über den Zehner: „38 + 5: 8 + 5 = 13 Einer.“ → „Bei 38 + 5 rechne ich erst 8 + 5 = 13 Einer.“ (zugleich Lösung für G3, 2.2)
25. Klasse 2, Minus unter den Zehner: „42 − 7: 2 Einer reichen nicht.“ → „Bei 42 − 7 reichen die 2 Einer nicht.“
26. Klasse 1, 10 Einer bündeln, Stilblatt 2.9: „Ich tausche 10 Einer in 1 Zehner.“ → „Ich tausche 10 Einerwürfel gegen 1 Zehnerstange.“ Dazu im Text von „Minus unter den Zehner“: „(Stange aufbrechen)“ → „(die Zehnerstange aufbrechen)“.
27. „tauschen in“ kommt viermal vor („Ich tausche 1 Zehner in 10 Einer“). Üblich ist „tauschen gegen“ oder „umtauschen in“. → „Ich tausche 1 Zehner gegen 10 Einer.“ An allen vier Stellen (Klasse 1, Klasse 2 Minus, Klasse 5, Klasse 6).
28. Klasse 5/6, Größen umrechnen: „denn das Quadrat hat 10 · 10 kleine Quadrate“ → „denn das Quadrat hat 10 · 10 Kästchen“ (Stilblatt 2.9).
29. Bildwort im Tauschbild „tauschen“ (Klasse 6) neben „bündeln“ und „entbündeln“ in den anderen Bildern: → „entbündeln“, denn genau das passiert dort.

## 3.5 Zahlenstrahl (kzs)

30. Klasse 2, Ergänzen mit Sprüngen: „38 + ? = 50: 38 + 2 = 40, 40 + 10 = 50.“ → „38 + ? = 50. Ich springe von 38 bis 40 (+ 2), dann bis 50 (+ 10).“ Der Folgesatz „Ich bin 12 gesprungen.“ → „Zusammen bin ich 12 weit gesprungen.“
31. Klasse 3, Geteilt: „24 : 6: Ich springe …“ → „Bei 24 : 6 springe ich in 6er-Schritten von 24 zurück bis 0.“ Titel nach Stilblatt 2.9: „Geteilt: rückwärts springen“ → „Teilen als Rückwärtsspringen“.
32. Klasse 5, Runden: „3 680“, „3 000“, „4 000“ mit schmalem geschütztem Leerzeichen setzen (Stilblatt 2.7). Bildbeschriftung für Screenreader „3680 am Zahlenstrahl“ → „3 680 am Zahlenstrahl“.
33. Klasse 6, Brüche: Die Skala unter dem Strahl zeigt „1/4, 2/4, 3/4“ mit Schrägstrich, der Text darüber den Bruchstrich (Stilblatt 2.5).

## 3.6 Umkehraufgabe (kum)

34. Klasse 2, Titel: „Mal und Geteilt“ → „Malnehmen und Teilen“ (Stilblatt 2.9).
35. Klasse 6/7, Negative Zahlen teilen: „Was mal 3 gibt −12?“ → „Welche Zahl mal 3 ergibt −12?“
36. Klasse 3/4, Probe beim Teilen: Im Text „13 Rest 5“, im Bild „13 R 5“. Wird das Bild nach G2 (2.5) nicht umgebaut, dann im Bild ebenfalls „13 Rest 5“. Die Abkürzung R wird nirgends eingeführt.

## 3.7 Malnehmen am Rechteck (krm)

37. Klasse 2, Punktefeld: „3 · 4: 3 Reihen mit je 4 Punkten.“ → „3 · 4 heißt: 3 Reihen mit je 4 Punkten.“ (ein Doppelpunkt statt zwei, siehe G3, 2.2)
38. Klasse 3/4, Malkreuz: „13 · 24: Ich zerlege beide Seiten.“ → „Bei 13 · 24 zerlege ich beide Zahlen.“ („Seiten“ ist hier doppeldeutig: Rechteckseiten oder Seiten der Gleichung.)
39. Klasse 6, Kommazahlen: „1,3 · 2,4: Einer und Zehntel getrennt.“ → „Bei 1,3 · 2,4 zerlege ich beide Zahlen in Einer und Zehntel.“ Titel „Kommazahlen“ → „Dezimalzahlen“ (Stilblatt 2.9).
40. Klasse 6, Brüche: „2 · 3 = 6 sind doppelt gefärbt.“ → „2 · 3 = 6 Kästchen sind doppelt gefärbt.“ (Subjekt fehlt.)
41. Klasse 8, Titel: „Binomische Formel“ → „Erste binomische Formel“ (Untertitel und Sprungziel sprechen von „binomischen Formeln“, gezeigt wird nur die erste).
42. Letzter Schritt, Titel: „Rückwärts: Teilen“ → „Rückwärts gedacht: Teilen“ oder, wenn G1 (3.6) umgesetzt wird, als Querverweis ohne Schrittkopf.

## 3.8 Anteil am Streifen (kan)

43. Kernsatz: „Der Nenner sagt, in wie viele gleich große Teile ich teile.“ → „Der Nenner sagt, in wie viele gleich große Teile das Ganze geteilt ist.“ (vermeidet „Teile ich teile“)
44. Klasse 5, Anteil: „3/4: Der Streifen hat 4 gleiche Teile, 3 sind gefärbt.“ → „Bei 3/4 hat der Streifen 4 gleich große Teile. 3 davon sind gefärbt.“
45. Klasse 6, Verfeinern: „Ich teile jedes Stück in 2.“ → „Ich teile jedes Teil in 2 gleich große Teile.“ Wenn das zu dicht wirkt: „Ich halbiere jedes Teil.“
46. Klasse 6, Vergröbern: „6/8 = 3/4: Ich fasse je 2 Stücke zusammen.“ → „6/8 = 3/4. Ich fasse je 2 Teile zu einem zusammen.“
47. Klasse 6, Plus und Minus: „1/4 + 1/2: Erst gleich große Stücke: 1/2 = 2/4.“ → „Bei 1/4 + 1/2 mache ich erst gleich große Teile: 1/2 = 2/4.“
48. Klasse 6, Dezimalzahl: „Fein geteilt: 100 Stücke, 75 gefärbt.“ → „Fein geteilt sind es 100 Teile, davon 75 gefärbt.“
49. Streifenbeschriftungen „1/4“, „2/4“, „3/4“, „6/8“ im Bild zweistöckig setzen (Stilblatt 2.5).

## 3.9 Waage (kwa)

50. Klasse 1, Gleichheitszeichen: „3 + 4 = 7: Links liegen 3 und 4, rechts 7.“ → „3 + 4 = 7. Links liegen 3 und 4, rechts liegt 7.“
51. Klasse 1/2, Ergänzen: „Was fehlt links, damit beide Seiten gleich schwer sind? 3.“ → „Was fehlt links, damit beide Seiten gleich schwer sind? Es fehlt 3.“ (Eine nackte Zahl als Antwortsatz liest sich wie ein Satzfehler.)
52. Klasse 7, Mehrere Boxen: „3x + 2 = 14. Beide Seiten − 2: 3x = 12. Beide Seiten : 3: x = 4.“ → „3x + 2 = 14. Ich nehme auf beiden Seiten 2 weg. Dann ist 3x = 12. Ich teile beide Seiten durch 3. Also ist x = 4.“ (Heute stehen in einem Satz zwei Doppelpunkte und ein Rechenzeichen-Doppelpunkt hintereinander: „: 3: x“. Die neue Fassung nimmt die Formulierung aus „Die Box“ auf.)
53. Klasse 8, Zwei Waagen: „Ich verbinde sie, bis nur noch eine Unbekannte übrig ist.“ → „Ich rechne mit beiden Gleichungen, bis nur noch eine Unbekannte übrig ist.“ („verbinden“ ist kein Rechenschritt, den man im Bild sieht.)
54. Begriffsbrücke Box und Unbekannte: In „Die Box“ und „Mehrere Boxen“ heißt x „Box“, in „Zwei Waagen“ ohne Übergang „Unbekannte“. Ergänzung in „Die Box“: „Übrig bleibt x = 5.“ → „Übrig bleibt die Box x. Also ist x = 5.“ und in „Zwei Waagen“: „… bis nur noch eine Unbekannte (eine Box) übrig ist.“

## 3.10 Koordinatensystem und Vektor (kks)

55. Klasse 5, Vom Zahlenstrahl zum Gitter: Das Wort „Koordinatensystem“ kommt in keinem Schritt vor, nur im Konzeptnamen. Ergänzung nach dem ersten Satz: „Zusammen heißen sie Koordinatensystem.“
56. Klasse 7/8, Pfeile hintereinander: „(3 + 1 | 1 + 2)“ → „(3 + 1|1 + 2)“ (Stilblatt 2.4). „Ich addiere die x-Zahlen und die y-Zahlen getrennt.“ → „Ich addiere die x-Werte und die y-Werte getrennt.“ (oder x-Koordinaten, wenn G2, 2.9 umgesetzt wird; „x-Zahl“ ist kein eingeführtes Wort).
57. Klasse 9, Länge eines Pfeils: „die schräge Seite eines rechtwinkligen Dreiecks“ → „die schräge Seite (Hypotenuse) eines rechtwinkligen Dreiecks“. Das Sprungziel ist der Satz des Pythagoras, und dort heißt sie so.
58. Kernsatz: „Ein Pfeil sagt, wie weit ich nach rechts und nach oben gehe. Das ist ein Vektor.“ Der Bezug von „Das“ ist unklar (der Pfeil oder die Angabe?). → „Einen solchen Pfeil nennt man Vektor.“ Wenn G2 (2.9) umgesetzt wird, entfällt der Satz in der Sek I.

## 3.11 Potenzieren (kpo)

59. Klasse 5, Gleiche Faktoren: „2 · 2 · 2 hat drei gleiche Faktoren.“ → „2 · 2 · 2 hat 3 gleiche Faktoren.“ (wie im Bild „3 Faktoren“, Stilblatt 2.8). „…, nicht 2 · 3!“ → „…, nicht 2 · 3 = 6.“ Das Ausrufezeichen ist das einzige im Reiter, und die Zahl 6 macht den Fehler sichtbar.
60. Klasse 5, Quadratzahlen: „4² = 4 · 4: Ein Quadrat …“ → „4² = 4 · 4. Ein Quadrat …“. „Darum heißt 4² auch 4 Quadrat.“ → „Darum sagt man zu 4² auch „4 Quadrat“.“ (Sprechweise in Anführungszeichen, sonst liest man es als Rechnung.)
61. Klasse 5, Kubikzahlen: „3³ = 3 · 3 · 3: Eine Schicht …“ → „3³ = 3 · 3 · 3. Eine Schicht …“. Parallel zu 60 ergänzen: „Darum heißt 3³ eine Kubikzahl.“ (Titel und Text passen dann zusammen.)
62. Klasse 5/6, Zehnerpotenzen: „10² = 100 ist eine Platte, 10¹ = 10 eine Stange, 10⁰ = 1 ein Würfel.“ → „Eine Hunderterplatte ist 10² = 100, eine Zehnerstange 10¹ = 10, ein Einerwürfel 1.“ (Stilblatt 2.9; 10⁰ fällt nach G2, 2.10 weg.) „Große Zahlen:“ → „Große Zahlen schreibe ich so:“.
63. Klasse 8/9, Titel: „Potenzgesetze: Faktoren zählen“ → mit Stilblatt 2.1 „Klasse 8 und 9 – Potenzgesetze durch Faktorenzählen“, damit kein Doppelpunkt im Titel bleibt.
64. Klasse 8/9, Text: „2³ · 2² = (2 · 2 · 2) · (2 · 2): Das sind 5 Faktoren …“ → „2³ · 2² = (2 · 2 · 2) · (2 · 2). Das sind 5 Faktoren …“
65. Klasse 9, Hochzahl 0: „Rückwärts immer durch 2 teilen:“ → „Ich gehe rückwärts und teile immer durch 2:“ (Ich-Form wie überall, Stilblatt 2.10).

# 4 Stichprobe außerhalb des Reiters

66. Muss, ß als SS: Die Klasse .qzmeta (Kopf jeder Quizkarte) und .qzsec haben text-transform:uppercase. Dadurch erscheint im Quiz zum Thema Größen „GRÖSSEN UND STELLENWERTE“ (Screenshot /tmp/lektorat/quiz_gro.png). Erreichbar aus kbu, Größen umrechnen, über den Sprung „Größen“ und dann „Quiz“. Dasselbe gilt für jedes Quizthema mit ß und für .tb-crumb. Abhilfe: text-transform:uppercase an diesen drei Stellen entfernen und die Hervorhebung über Schriftstärke und Farbe lösen (die Seitenleiste macht das in .grp-label schon so). Ein Großbuchstaben-Ersatz per CSS ist bei deutschen Texten nie ß-sicher.
67. Muss, im selben Quizbild (Funktion sqPic, Zeile 4649 bis 4652): Überschrift „1 dm² lang = 10 cm²“ → „1 dm lang = 10 cm“. Zeile darunter „1 dm²² = 100 cm²²“ → „1 dm² = 100 cm²“. Ursache: Der Aufruf übergibt die Einheit schon mit Hochzahl („dm²“), sqPic hängt noch einmal ² an. Außerdem ist „10 Reihen mit je 10 Feldern“ rechts abgeschnitten („10 Reihen mit je 10 Fe“). Die Textposition x = 316 bei einer Bildbreite von 520 reicht nicht.
68. Kann: Im Quizbild steht „Felder“, in der Erklärung derselben Sache „Kästchen“ (Zeile 5508 und 5665). Stilblatt 2.9.

# 5 Zu den Gutachten 1 bis 3

- G3 (2.2) schlägt vor, die erklärenden Doppelpunkte umzuformulieren. Dem stimme ich zu und liefere in Abschnitt 3 die Fassungen (Punkte 21, 22, 24, 25, 30, 31, 37, 38, 39, 44, 46, 47, 50, 52, 60, 61, 64). Das Muster „Bei 38 + 5 rechne ich …“ ist kürzer als ein Doppelpunktsatz und für das Vorlesen eindeutig.
- G2 (4.4) möchte je Schritt eine Zeile „Im Buch heißt das:“. Aus Sicht des Lektorats bitte mit einheitlichem Schema: einfaches Wort zuerst, Fachwort in Klammern (so auch G3, Abschnitt 8), und dieselbe Klammer nur beim ersten Vorkommen je Konzept. Sonst entstehen Sätze mit drei Klammern.
- G3 (5.3) schlägt vor, den Vorsatz „Konzept:“ zu streichen. Das würde auch Punkt 1 (Zurück-Leiste) ohne Sonderbehandlung lösen. Ich unterstütze das.
- G2 (4.6) nennt den statischen Titel „Nr. 21“. Bestätigt (Zeile 13).

# 6 Priorisierte Liste

Muss
1. ß darf nicht als SS erscheinen: text-transform:uppercase bei .qzmeta, .qzsec und .tb-crumb entfernen (Punkt 66).
2. krd: Fehlermeldung zeigt 71 statt 7,1 (Punkt 8).
3. Quizbild Flächen: „1 dm² lang = 10 cm²“ und „dm²²“ korrigieren, abgeschnittenen Text einpassen (Punkt 67).
4. Zurück-Leiste ohne doppelten Doppelpunkt (Punkt 1).
5. kwa, Mehrere Boxen: Satz mit „: 3: x“ neu fassen (Punkt 52).

Sollte
6. Stilblatt nach Abschnitt 2 festlegen und anwenden: Trenner in Schrittüberschriften, Klassenangaben ohne Schrägstrich, Koordinatenschreibweise, Malpunkt mit Leerzeichen, Brüche in Bildern zweistöckig, geschützte Tausenderleerzeichen.
7. Begriffe vereinheitlichen: Teil statt Stück in kan, Dezimalzahl mit Kommazahl als Erklärung, Malnehmen und Teilen als Namen der Rechenarten, Einerwürfel, Zehnerstange, Hunderterplatte, Kästchen (Punkte 26, 28, 34, 39, 43 bis 48, 62).
8. Doppelpunktsätze nach dem Muster „Bei … rechne ich …“ umformulieren (Liste in Abschnitt 5).
9. Kasten „Wo kommt das vor?“: Satz „In Lernreihenfolge“ korrigieren, doppelte Zeilen entfernen (Punkte 2 und 3).
10. Untertitel an die Schritttitel angleichen, Kommas ergänzen (Punkt 5).
11. krd: Fehlermeldungen in Du-Form, gleiche Schrittnamen in allen Modi, Wortspeicher mit richtigen Zeilennamen und ohne Malpunkt als Trenner (Punkte 9, 11, 12, 17 bis 20).
12. Fehlende Subjekte und Antwortsätze ergänzen: krm Brüche, kwa Ergänzen, kum Negative Zahlen teilen (Punkte 35, 40, 51).
13. Doppelten Punkt im Vorlesetext der Mitrechnen-Fragen entfernen (Punkt 7).

Kann
14. Text und Bild gleiche Zahlschreibweise (kpo „drei“ und „3 Faktoren“, Punkt 59).
15. kks: „Koordinatensystem“ und „Hypotenuse“ einmal nennen, „x-Zahlen“ ersetzen, Bezug im Kernsatz klären (Punkte 55 bis 58).
16. kwa: Übergang von Box zu Unbekannte (Punkt 54), „verbinden“ ersetzen (Punkt 53).
17. krd: „ca.“ vor „≈“ streichen, Eingabefelder bei Terme teilen benennen, Ausklammern-Aufgabe in ganzen Sätzen (Punkte 13 bis 16).
18. kbu: „tauschen gegen“ statt „tauschen in“, Bildwort „entbündeln“ statt „tauschen“ (Punkte 27 und 29).
19. Titel krm „Erste binomische Formel“, kpo Quadrat- und Kubikzahlen parallel formulieren (Punkte 41, 60, 61).
