# Gutachten 6: Mia, Klasse 5, spielt die ganze App durch

Gegenstand: mathe-werkzeuge.html, Version 21.12.2026, Nr. 41.
Vorgehen: Playwright mit Chrome, Tablet 1024×768 als Hauptgröße, Handy 390×844 für Stichproben. Ich habe als Gast und als Spielerin „Mia“ gespielt, im Lernpfad die erste Lektion bis zum Ende, im Quiz alle 41 Themen der Gruppen Plus und Minus, Rechnen, Brüche, Kommazahlen und Diagramme mit je 2 bis 3 Aufgaben (bewusst auch falsch), in Erklären alle 27 Themen aus Basiswissen, 5.1, 5.3 und 5.4 (Schritte, Mitrechnen-Fragen, Zufallsaufgabe, Eingaben leer, −5, 99999999, 3.5, abc), in Grundkonzepte alle 10 Konzepte Schritt für Schritt bis zum ersten Schritt ab Klasse 7, dazu Sprung und Rückweg, sowie alle Knöpfe der Kopfzeile. Alle Screenshots habe ich angesehen. Skripte und Bilder liegen in /tmp/schueler/.
Konsole: kein einziger pageerror und keine JavaScript-Fehlermeldung. Nur die Webschriften von Google laden offline nicht, das sieht man nicht.

## Was Mia sagt

Das Quiz finde ich cool, die Bilder mit den Kästchen und dem Geld helfen mir, und wenn ich was falsch mache, steht da, wie es geht. Im Lernpfad habe ich eine Antwort angetippt und dann ist nichts passiert, weil der Prüfen-Knopf ganz unten versteckt war. Und als ich falsch war, stand da „0 von 1 richtigen gefunden, 1 falsche angeklickt“, das habe ich nicht verstanden, und nach drei Fehlern waren meine Smileys weg und ich musste ganz von vorne anfangen. Bei „Ordne: 4 · 3 · 13“ dachte ich, ich soll malrechnen. Bei Erklären habe ich bei „Erst zerlegen, dann schriftlich“ zehnmal auf „Nächster Schritt“ gedrückt und es ist gar nichts passiert. Manchmal steht da „Die Zahl lautet“ mit einem Kästchen, aber ich kann da nichts reinschreiben. Oft drücke ich auf den großen grünen Knopf und es geht nicht weiter, weil oben noch eine gelbe Frage ist, die ich nicht gesehen habe. Bei „Mal mit dem Rechteck“ und bei „Flächen und Umfang“ kamen auf einmal x, a² und π, das hatten wir noch nie, obwohl da 5 oder Basiswissen dransteht. In Grundkonzepte ist gleich das erste Thema schwer, da steht Dividend und Divisor und Terme. Auf meinem Handy ist oben alles zerquetscht, und als ich „Handyansicht“ angemacht habe, wurde es noch schlimmer. Wenn ich Wörter nachschlagen will, kommt als Erstes „allgemeine Form f(x) = ax²“, und „Rundungsstelle“ gibt es gar nicht.

## Liste für den Entwickler

Reihenfolge: erst alle Muss-Punkte, dann Sollte, dann Kann. Ort jeweils als Reiter, Thema oder Key, Schritt, Bildschirmgröße.

### Muss (12 Punkte)

M1. Lernpfad, erste Lektion „Darstellungen kennenlernen“, jede Aufgabe, Tablet 1024×768.
Was passiert: Die dritte Antwort ist halb abgeschnitten, der Knopf „Prüfen“ liegt unter dem Bildrand. Tippt Mia eine Antwort an, wird sie nur blau umrandet, sonst passiert nichts. Im Quiz dagegen reicht ein Tipp.
Warum Mia hängt: Sie wartet auf eine Rückmeldung und sieht keinen Knopf. Die beiden Bereiche verhalten sich verschieden.
Vorschlag: Bei Aufgaben mit genau einer richtigen Antwort wie im Quiz sofort prüfen, ohne Prüfen-Knopf. Sonst nach dem Antippen automatisch zum Prüfen-Knopf scrollen und ihn dauerhaft unten am Bildschirm anheften.

M2. Lernpfad, Rückmeldung bei falscher Antwort, alle Größen.
Was passiert: Text „Nicht ganz. 0 von 1 richtigen gefunden, 1 falsche angeklickt. Grün gestrichelt sind die, die noch fehlten. Diese Aufgabe kommt später noch einmal.“ Er steht außerdem unter dem Knopf „Weiter“, Mia klickt Weiter, bevor sie ihn liest.
Warum Mia hängt: Bei „Genau 1 Möglichkeit ist richtig“ ergibt „0 von 1 richtigen gefunden“ keinen Sinn, und es fehlt der Hinweis, wie man richtig rechnet. Im Quiz gibt es dafür „Rechne nach: …“.
Vorschlag: Text alt → neu: „Nicht ganz. 0 von 1 richtigen gefunden, 1 falsche angeklickt. Grün gestrichelt sind die, die noch fehlten.“ → „Nicht ganz. Die richtige Antwort ist grün umrandet. [Hinweis wie im Quiz, z. B. Zähle noch einmal: Maus steht 3-mal da.]“. Die Rückmeldung über den Knopf Weiter setzen.

M3. Quiz, Rechnen, „Zahlen vergleichen“, Aufgabentyp Ordnen, Tablet.
Was passiert: „Ordne: 4 · 3 · 13 · 12 · 7“, darunter „Schon geordnet: 3 < 4. Welche Zahl kommt als Nächstes?“
Warum Mia hängt: Der Punkt in der Mitte ist das Malzeichen, Mia liest „4 mal 3 mal 13“. „Als Nächstes“ verstehen Kinder als „die nächste Zahl in der Liste“ (13) und nicht als „die nächstgrößere“ (7). Es fehlt, ob von klein nach groß geordnet wird.
Vorschlag: „Ordne: 4 · 3 · 13 · 12 · 7“ → „Ordne von klein nach groß: 4, 3, 13, 12, 7“ und „Welche Zahl kommt als Nächstes?“ → „Welche Zahl ist die nächstgrößere?“. Allgemein den Malpunkt nie als Trennzeichen benutzen (siehe auch S12).

M4. Quiz, Kommazahlen, „Runden am Zahlenstrahl“, Aufgabe mit genau 7,5 (auch andere x,5-Zahlen), Tablet.
Was passiert: Frage „Runde 7,5 auf Ganze. Welche Ganze liegt näher?“. Der Punkt sitzt genau auf der Mitte. Die Erklärung sagt „Der Punkt liegt rechts von der Mitte (ab 5 wird aufgerundet).“
Warum Mia hängt: Keine Zahl liegt näher, beide sind gleich weit weg. Die Erklärung behauptet etwas, das sie im Bild nicht sieht.
Vorschlag: Für Zahlen genau auf der Mitte eigene Frage und eigener Text: „7,5 liegt genau in der Mitte. Dann wird aufgerundet. Gerundet: 8.“ Die Frage „Welche Ganze liegt näher?“ nur stellen, wenn eine Seite wirklich näher ist. Dasselbe in „Große Zahlen runden“ für …5 prüfen.

M5. Erklären, Basiswissen, „Erst zerlegen, dann schriftlich“ (Key snv), alle Größen.
Was passiert: „Nächster Schritt“ (beide Knöpfe), „Alle Schritte zeigen“, „Zufallsaufgabe“ und die Fehlermeldung bei falscher Eingabe tun nichts. Es bleibt immer Schritt 1. Ursache: Die Ids szRandom, szBack, szNext, szAll, szShort, szRestart, szRow, szMsg, szSteps und szLeg gibt es doppelt, in panel-zl und panel-snv. Die Knöpfe in snv steuern das Thema „Zahlen zerlegen“ (zl). Nachgewiesen: Zufallsaufgabe in snv ändert den Inhalt von zl, snv selbst bleibt gleich. Zusätzlich doppelt: kcar zweimal in panel-kks.
Warum Mia hängt: Das Thema ist für sie tot, sie drückt und nichts passiert.
Vorschlag: Ids in snv umbenennen (z. B. snRandom, snNext …) und die Bindungen anpassen. kcar in kks eindeutig machen. Eine kleine Prüfung auf doppelte Ids in den Test aufnehmen.

M6. Erklären, Basiswissen (vor Klasse 5), „Mal mit dem Rechteck“ (Key mul), Tablet.
Was passiert: Oben stehen Beispielknöpfe „(a + b) · (c + d)“, „(x + 3) · (x + 5)“, „(a + b)²“, „(x² + 2x) · (x + 4)“, „(2x + 1) · (x² + 3)“, neben jedem Eingabefeld ein kleiner Knopf „x“ (etwa 20 px), „+ Summand“, „nach Stellenwerten“, „zusammenfassen“. Gibt Mia Buchstaben ein, erscheint „Zeichenwerte (nur für die Zeichnung und die Probe): a = 6 b = 4 c = 5“. Bei −5 kommt „Bitte nur Summanden wie 12, x, 3x, ab oder a²b eingeben: Zahlen von 1 bis 9999, Buchstaben a bis z, Exponenten von 2 bis 9 mit ^ oder ² (zum Beispiel x^2).“ Anders als die Nachbarthemen gibt es keine Schritte.
Warum Mia hängt: Stoff aus Klasse 8 in der Gruppe „vor Klasse 5“, ohne Kennzeichnung. Sie weiß nicht, ob der x-Knopf löscht oder etwas anderes tut. Die Fehlermeldung versteht sie nicht.
Vorschlag: In Basiswissen nur Zahlen bis 1 000, keine Beispielzeile, keine x-Knöpfe. Den Algebra-Teil hinter einen Schalter „Mit Buchstaben (ab Klasse 7)“ legen oder als eigenes Thema in „Ab Klasse 7: Algebra“. Fehlermeldung für Zahlen: „Bitte eine Zahl von 1 bis 9999 eingeben.“

M7. Erklären und Grundkonzepte, Lernhilfe Mitrechnen (ab Werk an), z. B. „Plus und Minus bis 20“ (sr1), „Große Zahlen runden“ (rgz), „Teilen am Rechteck“ (krd), Tablet.
Was passiert: Nach „Nächster Schritt“ erscheint oben eine gelbe Frage („Welches Ergebnis ist richtig?“). Der große grüne Knopf „Nächster Schritt“ bleibt grün und leuchtend, reagiert aber nicht, solange die Frage offen ist, und auch nicht nach einer falschen Antwort. Die Frage steht über dem Schritt, oft halb unter der Kopfzeile.
Warum Mia hängt: Sie drückt den grünen Knopf mehrmals, nichts passiert, und sie weiß nicht warum. Der Satz „Tippe auf eine Antwort oder auf ‚Ohne Auswahl weiter‘“ erscheint erst nach dem ersten Fehlversuch.
Vorschlag: Solange die Frage offen ist, den grünen Knopf grau machen und in ihm „Erst die Frage oben beantworten“ zeigen, oder beim Klick zur Frage scrollen und sie kurz aufleuchten lassen. Den Hinweissatz von Anfang an zeigen.

M8. Erklären, „Plus und Minus bis 20“ (sr1) Schritt 2 und 4 sowie „Check-in und Check-out“ (gleiches Muster in den anderen Themen mit Check-in), Tablet und Handy.
Was passiert: „Wie viele Würfel siehst du? Zähle die Würfel und schreibe die Zahl auf. Die Zahl lautet: [Kästchen]“. Im Check-in steht „Löse die Aufgaben. Kreuze danach an …“ mit vielen leeren Kästchen. Keines der Kästchen ist ein Eingabefeld (im ganzen Panel 0 inputs), man kann nichts hineinschreiben und nichts ankreuzen.
Warum Mia hängt: Sie tippt ins Kästchen und will schreiben, nichts passiert. Sie weiß nicht, ob sie ins Heft schreiben soll.
Vorschlag: Entweder echte Eingabefelder mit Prüfung, oder den Text ändern: „Schreibe die Zahl auf“ → „Schreibe die Zahl in dein Heft. Mit ‚Nächster Schritt‘ siehst du die Lösung.“ und „Löse die Aufgaben. Kreuze danach an …“ → „Löse die Aufgaben im Heft oder an der Tafel …“. Die leeren Kästchen gestrichelt zeichnen, damit sie nicht wie Felder aussehen.

M9. Erklären, Gruppe „5.4 Flächen und Körper“, „Flächen und Umfang“ (Key fla), Tablet.
Was passiert: Neben Rechteck und Quadrat stehen gleichrangig Dreieck, Parallelogramm, Trapez, Raute, Drachen und Kreis. Beim Kreis kommt „u = 2 · π · r, A = π · r²“ und „Formelsammlung“.
Warum Mia hängt: Unter der Überschrift 5.4 erwartet sie Klasse-5-Stoff. π und Trapez kennt sie nicht und kann nicht erkennen, dass das später kommt.
Vorschlag: In 5.4 nur Rechteck und Quadrat (und Zusammensetzen) als Knöpfe. Die übrigen Formen mit „ab Klasse 7“ beschriften, Kreis mit „ab Klasse 9“, oder sie in die Gruppe „Ab Klasse 7: Geometrie“ verschieben.

M10. Grundkonzepte, erstes Konzept „Teilen am Rechteck“ (krd), Einstieg in den Reiter, Tablet.
Was passiert: Mia landet beim Klick auf „Grundkonzepte“ sofort hier. Kernsatz „Das klappt mit Zahlen, Kommazahlen und Termen“, Knöpfe „Ausklammern“ und „Terme teilen“, Eingabefelder „Fläche (Dividend)“ und „Höhe (Divisor)“, Aufgabe 156 : 12. Anders als alle anderen neun Konzepte haben die Schritte keine Klassenangabe („Aufgabe“, „1. Stück“ …).
Warum Mia hängt: Gleich das erste Bild ist das schwerste. Dividend, Divisor, Terme und Ausklammern sind ihr fremd, und sie kann nicht sehen, was für ihre Klasse gedacht ist.
Vorschlag: „Teilen am Rechteck“ nicht als erstes Konzept, sondern nach „Malnehmen am Rechteck“ einordnen (Einstieg z. B. mit „Zerlegen“). Feldnamen „Fläche (Dividend)“ → „Fläche“, „Höhe (Divisor)“ → „Höhe“, die Fachwörter in den Wortspeicher. Variantenknöpfe beschriften: „Zahlen teilen (Kl. 4/5)“, „Kommazahlen teilen (Kl. 6)“, „Ausklammern (ab Kl. 7)“, „Terme teilen (Oberstufe)“. Beispielzahl für den Start 84 : 6 oder 156 : 12 nur als Zufallsaufgabe.

M11. Grundkonzepte, „Bündeln und Entbündeln“ (kbu), Schritt 5 „Klasse 5 – Dezimalzahlen (Kommazahlen)“, Tablet.
Was passiert: Text „Jetzt ist der Würfel 1 Einer und die Stange 1 Zehntel“. Das Bild zeigt aber eine flache blaue Platte mit 10 × 10 Kästchen, die in 10 Stangen entbündelt wird. In der Stellenwerttafel und im Konzept Potenzieren (Schritt 5) ist genau diese Platte der Hunderter.
Warum Mia hängt: Text und Bild widersprechen sich, und das Bild widerspricht dem, was sie in der Stellenwerttafel gelernt hat („Hunderter Quadrate (Platten)“).
Vorschlag: Entweder einen Würfel zeichnen, der in 10 Platten zerfällt, oder den Text ändern: „Jetzt ist die Platte 1 Einer und die Stange 1 Zehntel. Vorher war die Platte ein Hunderter, jetzt schauen wir genauer hin.“

M12. Kopfzeile auf dem Handy 390×844, Knopf „Handyansicht“ eingeschaltet.
Was passiert: Mit Handyansicht wird es schlechter als ohne: Der Titel „Quiz: Thema wählen“ steht dreizeilig, die Versionsangabe „Version 21.12.2026 · Nr. 41“ fünfzeilig, der Knopf Lernhilfen und die Pfeile vor und zurück ragen rechts aus dem Bild und sind nicht erreichbar. Die Kopfzeile ist über 190 px hoch.
Warum Mia hängt: Sie macht die Handyansicht an, weil sie ein Handy hat, und findet danach die Pfeile und Lernhilfen nicht mehr.
Vorschlag: In der Handyansicht die Versionsangabe ausblenden (nur im Menü zeigen), den Titel einzeilig mit Auslassung, Wörter, Gast und Lernhilfen als reine Symbolknöpfe, Pfeile fest rechts. Die Kopfzeile darf auf 390 px nicht breiter als der Bildschirm werden.

### Sollte

S1. Handy 390×844 ohne Handyansicht (Grundeinstellung), alle Reiter.
Der Seitentitel ist nicht lesbar: Er wird von „Version 21.12.2026 · Nr. 41“ und dem Lernhilfen-Symbol überdeckt, es bleiben Bruchstücke wie „Konz“ oder „Prim“. Die Vorlesen-Knöpfe fehlen. Mia weiß nicht, in welchem Thema sie ist.
Vorschlag: Versionsangabe auf dem Handy ausblenden, Titel eine Zeile mit Auslassungspunkten. Handyansicht auf schmalen Geräten automatisch einschalten (nach Behebung von M12).

S2. Lernpfad, Herzen und Aufgabenzahl, Tablet.
Der Einleitungstext sagt „Lektionen mit je 6 Aufgaben. Bei einem Fehler verlierst du ein Herz“. Gezeigt werden drei Smileys, die zu Gespenstern werden. Nach einem Fehler steht „Aufgabe 4 von 8“. Nach drei Fehlern ist die Lektion verloren („Keine Herzen mehr. Noch nicht geschafft“), schon in der allerersten Lektion.
Vorschlag: Text an das Bild anpassen („verlierst du ein Smiley“) oder Herzen zeigen. Die Zählung bei 6 lassen und Wiederholungen als „Extra-Aufgabe“ zählen. In den ersten Lektionen 5 Leben oder bei 0 Leben die Lektion fortsetzen lassen statt abbrechen.

S3. Quiz, viele Themen (Plus und Minus: „10 zerlegen“, „Umkehraufgaben“, „Zwei große Zahlen“, „Minus unter die 10“; Rechnen: „Zehnerübergang“, „Stellenwerte“, „10 in Faktoren zerlegen“, „Einmaleins“).
Fragen stehen in der Mehrzahl: „Welche Zerlegungen der 10 stimmen?“, „Welche Rechenwege stimmen?“, „Welche Aufgaben haben das Ergebnis 73?“, „Welche Schreibweisen zeigen die Zahl 1561?“. Es stimmt aber immer genau eine, und nach dem ersten Tipp ist die Aufgabe vorbei. Mia sucht eine zweite richtige.
Vorschlag: „Welche Zerlegung stimmt?“, „Welcher Rechenweg stimmt?“ usw., oder wie im Lernpfad „Genau 1 Möglichkeit ist richtig.“ dazuschreiben.

S4. Quiz, alle Themen, Zähler.
„Du bekommst 10 Aufgaben“, nach Fehlern steht „Aufgabe 2 von 11“, „Aufgabe 3 von 12“, die Punktreihe wird länger, auf dem Handy bis an den Rand. Am Ende „0 von 10 richtig“ und „Das war noch schwierig (11)“. Mia denkt, sie hat sich verzählt oder die App spinnt.
Vorschlag: Zähler bei 10 lassen, Wiederholungen als „Noch einmal: Aufgabe 2“ anzeigen.

S5. Quiz, Endbildschirm.
„Schau dir auch die Erklärung an.“ ohne Knopf. Mia findet die passende Erklärung nicht.
Vorschlag: Knopf „Zur Erklärung“ direkt zum passenden Erklär-Thema.

S6. Quiz, Plus und Minus, „Umkehraufgaben“, Tablet.
In der Frage ist 4 blau, 11 grün, 15 orange. Im Bild darunter steht „4 (blau) und 11 (orange)“, die 11 Kästchen sind orange. Mia verbindet Orange mit der 15.
Vorschlag: Im Bild die Farben der Frage verwenden (11 grün).

S7. Quiz, Brüche, „Gleichwertige Brüche“ und „Stufenzahlen“, Rückmeldung.
„Zähle unten die hellblauen Teile bis zur gestrichelten Linie.“ Unten sind die Teile dunkelblau (stahlblau), hellblau ist nur der obere Streifen.
Vorschlag: „Zähle unten die blauen Teile bis zur gestrichelten Linie.“ oder unten tatsächlich hellblau färben.

S8. Quiz, Rückmeldungen und Antworten mit der Zahl 1.
„🏀 Basketball: 1 Kinder“, „🐟 Fisch: 1 Stücke“, „🐱 Katze: 1 Kästchen“ (passt), „1 Gruppen: 1 · 6 = 6“, „Zähle die blauen Gruppen: Es sind 1.“
Vorschlag: Einzahl bei 1: „1 Kind“, „1 Stück“, „1 Gruppe“, „Es ist 1.“

S9. Quiz, alle Themen, Block „So geht es:“ nach einer falschen Antwort, Tablet.
Links steht klein „So geht es:“, der Erklärsatz beginnt weit rechts in der Mitte und bricht dann unter dem Etikett um. Das sieht kaputt aus, Mia liest die zweite Zeile zuerst.
Vorschlag: „So geht es:“ als eigene Zeile über dem Satz, Satz linksbündig.

S10. Quiz, Rechnen, „Negative Zahlen“ in der Gruppe „Klasse 5 und 6“.
In Erklären steht das Thema unter „6.4 Muster und Figuren“, in Grundkonzepte unter „Klasse 7 – Negative Zahlen“. Mia weiß nicht, ob sie das können muss.
Vorschlag: Einheitlich einordnen. Nach Kernlehrplan NRW eher Klasse 7: im Quiz unter „Schwerere Themen“ oder „Ab Klasse 7“.

S11. Erklären, „Über den Zehner rechnen“ (uez) und andere Basiswissen-Themen.
Der erste Schritt ist ein langer Absatz mit Fachwörtern: „Oben liegt der erste Summand 38 … gruppiere Stück für Stück um“, dazu „Zehnerübergang (Zehnerüberschreitung): Es müssen Stellen gebündelt werden“. Knöpfe „Addition“, „Subtraktion“, „Multiplikation mit Stufenzahlen“.
Vorschlag: Knöpfe „Plus“, „Minus“, „Mal 10, 100, 1000“. Schritt 1 kürzen: „Oben ist die 38 (hellblau), unten die 27 (grün). Wir legen alles zusammen und fangen bei den Einern an.“ Das Wort Summand erst im Wortspeicher.

S12. Erklären, Rechnen mit Längen, Gewichten und Zeit sowie weitere Stellen: Malpunkt als Trennzeichen.
„Umrechnen: 1 d = 24 h · 1 h = 60 min · 1 min = 60 s“, „1 km = 1 000 m · 1 m = 100 cm“, Grundkonzepte „Orange: Umfang (Rand) · grün schraffiert: Fläche“. Mia liest den Punkt als „mal“.
Vorschlag: Trennen mit Semikolon, Schrägstrich oder neuer Zeile: „1 d = 24 h; 1 h = 60 min; 1 min = 60 s“.

S13. Erklären, „Rechnen mit Zeit“ (zeit) und die anderen Größen-Themen, Tablet.
Felder heißen „Größe A“ und „Größe B“, die Einheiten „d“ und „s“ sind ohne Erklärung. „Größe“ heißt für Mia „wie groß jemand ist“.
Vorschlag: „Größe A“ → „Erste Zeitspanne“ (bzw. „Erste Länge“, „Erstes Gewicht“, „Erster Betrag“). Unter den Kürzeln klein „Tage, Stunden, Minuten, Sekunden“.

S14. Erklären, „Große Zahlen runden“ (rgz), Schritt 1 mit Mitrechnen-Frage, Tablet.
Frage „Welche Ziffer steht an der Rundungsstelle (Tausender)?“ mit 3, 5, 7. In der Tafel steht über den drei linken Spalten der Kopf „Tausender“ mit H, Z, E darunter, also über der 3 und der 5. Mia weiß nicht, welche gemeint ist. „Rundungsstelle“ fehlt im Wörterbuch.
Vorschlag: Die Rundungsstelle in der Tafel farbig markieren, bevor gefragt wird. Frage: „Auf Tausender runden: Welche Ziffer steht bei den Tausendern (T)?“ Kopfzeile für Mia besser als ZT, T, H, Z, E statt Dreiergruppen. Merksatz alt „Runden: Rundungsstelle festlegen, Ziffer rechts daneben ansehen, auf- oder abrunden, rechts lauter Nullen.“ → „So rundest du: 1. Stelle suchen. 2. Die Ziffer rechts daneben ansehen. 3. Bei 0 bis 4 abrunden, bei 5 bis 9 aufrunden. 4. Rechts davon nur Nullen.“

S15. Erklären, „Mal mit dem Rechteck“ (mul).
„Fahre mit der Maus über eine Fläche …“. Mia hat ein Tablet ohne Maus.
Vorschlag: „Tippe auf eine Fläche oder einen Teil der Rechnung …“ und das Markieren auch per Tippen auslösen.

S16. Erklären, „Alle Schritte zeigen“ in allen Themen.
Die Schritte stehen rückwärts, oben die Antwort, unten Schritt 1. Mia liest von oben und sieht zuerst das Ergebnis. Der Hinweis „Der neueste Schritt steht immer oben“ steht nur versteckt im Lernhilfen-Menü.
Vorschlag: Bei „Alle Schritte zeigen“ von 1 nach unten sortieren, oder einen festen Satz über der Liste zeigen: „Schritt 1 steht ganz unten.“

S17. Erklären, „Terme aufstellen (Punktemuster)“ (ter) in Gruppe 5.3.
Merksatz „… stelle den Term für jede beliebige Bildnummer x auf.“, Ergebnis „2 + x · 4“. Buchstaben als Zahlen kennt Mia nicht.
Vorschlag: In Klasse 5 bei Bild 15 und Bild 42 enden („Bild 15: 2 + 15 · 4“). Den Schritt mit x als „Ausblick Klasse 7“ kennzeichnen. „jede beliebige“ → „jede“.

S18. Erklären, „Größen und Stellenwerte“ (gro) in Gruppe 5.4.
Startbeispiel „12,03 km in m“, die Tafel nutzt Zehntel, Hundertstel, Tausendstel; Knopf „Volumen“. Kommazahlen kommen in Klasse 6.
Vorschlag: Startbeispiel ohne Komma, z. B. „3 km 250 m in m“. Kommazahlen erst über einen Knopf „mit Komma (Klasse 6)“.

S19. Grundkonzepte, Klassenangaben passen nicht zu Erklären.
„Klasse 5 – Dezimalzahlen (Kommazahlen)“ (kbu), „Klasse 5 – Anteil“ (kan), „Klasse 5 und 6 – Zehntel“ (kzs), in Erklären stehen dieselben Themen unter „6.1 Anteile und Brüche“ und „6.2 Dezimalzahlen“. „Klasse 4 – Probe beim Teilen: 161 : 12 = 13 Rest 5“ (kum) teilt durch eine zweistellige Zahl, das ist nicht Grundschule.
Vorschlag: Klassenangaben an die Gruppen in Erklären angleichen (Kommazahlen und Brüche Klasse 6). In kum ein Beispiel wie „47 : 5 = 9 Rest 2. Probe: 9 · 5 + 2 = 47.“

S20. Kopfzeile, „Wörter“, alle Größen.
Die Liste beginnt mit „abbrechend“ und „allgemeine Form f(x) = ax² + bx + c“, das Suchfeld sagt „zum Beispiel Nullstelle“. Es fehlen Wörter, die in Klasse-5-Themen vorkommen: Rundungsstelle, Kubikzahl, Teilprodukt, Vektor (steht im Kernsatz des Konzepts Koordinatensystem).
Vorschlag: Filter oder Voreinstellung „Klasse 5 und 6“, Beispiel im Suchfeld „zum Beispiel Summand“. Die vier Wörter ergänzen.

S21. Kopfzeile, „Vorlesen“, Gerät ohne deutsche Stimme (im Test 0 Stimmen).
Der Knopf wird nur hell, es kommt kein Ton und keine Meldung.
Vorschlag: Wenn keine Stimme da ist, kurz einblenden: „Auf diesem Gerät gibt es keine Vorlesestimme.“

S22. Quiz, Kommazahlen, „Rechnen mit Geld“, Handy.
Die Münzen sind etwa 25 px groß, die Aufschrift „20 ct“ ist kaum lesbar.
Vorschlag: Münzen auf dem Handy mindestens 44 px, Aufschrift mindestens 12 px.

### Kann

K1. Erklären, Mitrechnen in sr1: Bei der Antwort 8 statt 9 steht „Die letzte Ziffer stimmt nicht.“ Bei einstelligen Zahlen besser „Zähle noch einmal genau.“

K2. Erklären, Lösungsüberschrift „Wie viele Würfel siehst du?: Lösung“ → „Lösung: Wie viele Würfel?“

K3. Quiz, Rückmeldungen wiederholen die Frage mit „?.“: „Richtig! Wie viele Kinder sagen 🏀 Basketball?. Striche zählen.“ → „Richtig! Striche zählen.“

K4. Erklären, Größen-Themen, Fehlermeldung bei zu großer Zahl: „Bei A sind in der Spalte km höchstens 999 möglich. Mehr schreibe ich in die nächstgrößere Einheit .“ Leerzeichen vor dem Punkt, und km, t und d haben keine größere Einheit. → „In der Spalte km sind höchstens 999 möglich.“

K5. Erklären, „Große Zahlen runden“: Die Meldung „Bitte eine ganze Zahl von 10 bis 1 000 000 000 000 eingeben.“ ist für Mia eine unlesbare Zahl. → „… von 10 bis zu einer Billion …“ oder kleinere Grenze.

K6. Erklären, Seitenleiste: Gruppennummern 5.1, 5.3, 5.4 (5.2 fehlt), „Negative Zahlen“ steht unter „6.4 Muster und Figuren“, „Größen und Stellenwerte“ unter „5.4 Flächen und Körper“. Mia sucht vergeblich 5.2. Nummern weglassen oder lückenlos zählen, Themen passend einsortieren.

K7. Erklären, Knopf „Check-in und Check-out“ und „Kurzerklärung: aus“ sind für Mia unklar. Vorschlag: „Teste dich: vorher und nachher“, „Kurz erklärt: aus“.

K8. Grundkonzepte, Kopfzeile: Titel wie „Konzept: Koordinatensystem und Vektor“ brechen bei 1024 px in drei Zeilen um, die Kopfzeile wird etwa 140 px hoch. Kernsatz von kks endet mit „In der Oberstufe heißt so ein Pfeil Vektor.“ Für Mia reicht der erste Satz; den Oberstufen-Satz in den letzten Schritt verschieben.

K9. Grundkonzepte, Kreis in fla und Waage: „grün schraffiert“, die Fläche ist aber vollflächig grün. → „grün: Fläche“.

K10. Erklären, Stellenwerttafel (stell): Die Einerwürfel sind etwa 8 px groß und in der Legende „Einer = 1“ kaum zu sehen. Einer größer zeichnen.

K11. Kopfzeile, „Vollbild“: Die Beschriftung bleibt nach dem Einschalten „Vollbild“. → „Vollbild beenden“, wenn aktiv.

K12. Quiz, Rechnen: „Schriftlich rechnen“ und „Teilbarkeitsregeln“ sind Kern von Klasse 5, stehen aber unter „Schwerere Themen“ zugeklappt. Mia findet sie nicht. Aufklappen oder in die Hauptliste holen.

## Was gut funktioniert

Das Quiz ist für Mia die stärkste Stelle: große Antwortknöpfe, Bilder zu fast jeder Aufgabe, Rückmeldung sofort und meist mit Rechenhinweis. Die Eingabeprüfungen in Erklären fangen leere, negative und zu große Eingaben fast überall mit verständlichen Sätzen ab („Bitte zwei ganze Zahlen von 0 bis 999 eingeben.“). In Grundkonzepte funktionieren die Sprungknöpfe „Zum Thema“ und der Rückweg „Zurück zum Konzept …“ auf Tablet und Handy: Mia landet wieder beim selben Schritt an derselben Stelle. Die Namenseingabe im Lernpfad klappt auch mit der Eingabetaste. Konsolenfehler gab es in keinem einzigen Durchlauf.
