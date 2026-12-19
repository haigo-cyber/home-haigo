# Prüfauftrag Konzepthefte 2 bis 9

## Worum es geht
Heiko Seiffert (Sonderpädagoge und Mathematiklehrer an einem Gymnasium in NRW) gibt unter „Seifferts Unterrichtsmedien“ Konzepthefte heraus. Jedes Heft behandelt ein zentrales Konzept der Mathematik quer durch die Klassen. Zu jedem Konzept gibt es drei Hefte:
- Basis (ein Niveaupunkt ●○○): für ganz schwache Kinder, Verstehen mit Bild, Üben mit Bild, Selbstkontrolle, Selbstcheck
- Standard (●●○): für „normale“ Kinder, Trainieren ohne Bild mit Gerüsten, die ausgeblendet werden, dazu „Brücken zum Fachunterricht“
- Plus (●●●): für begabte Kinder, Begründen, Knobeln, Verallgemeinern

Die Hefte liegen als PDF und als LaTeX-Quelltext im Ordner /home/claude/k3:
- Konzeptheft_2_*_Zerlegen
- Konzeptheft_3_*_Buendeln_und_Entbuendeln
- Konzeptheft_4_*_Zahlenstrahl
- Konzeptheft_5_*_Umkehraufgabe
- Konzeptheft_6_*_Malnehmen_am_Rechteck
- Konzeptheft_7_*_Anteil_am_Streifen
- Konzeptheft_8_*_Waage
- Konzeptheft_9_*_Koordinatensystem_und_Vektor
(jeweils Basis, Standard, Plus; nur die Dateien OHNE _EvT oder _eduki prüfen)

Die Generatoren stehen in /home/claude/k3/<kürzel>.py (kze, kbu, kzs, kum, krm, kan, kwa, kks) sowie heftlib.py und common.py. Das Pilotheft „Teilen am Rechteck“ (Konzeptheft 1) ist bereits fertig geprüft und nicht Teil dieses Auftrags.

## Feste Vorgaben des Autors (daran messen)
- Kopiervorlagen: keine dunklen Flächen (Toner), Name/Klasse/Datum auf jeder Aufgabenseite.
- Aufgaben dürfen nicht nur ein Ergebniskästchen haben: Die Kinder müssen Zwischenschritte aufschreiben. Gerüste werden im Standardheft schrittweise ausgeblendet.
- Niveaupunkte statt Klassenangaben auf Schülerseiten; kein Elternbrief.
- Sprache nach DZLM „Mathe sicher können“ (bündeln/entbündeln, Tauschsprache „Ich tausche 1 Zehner in 10 Einer“), Fachbegriffe bleiben.
- Deutscher Lehrplan (NRW). Schriftliche Division immer von links nach rechts nach Stellenwerten, nie von hinten. Untereinander notierte Rechnungen stellengerecht. In Zwischenschritten beim Zerlegen kein Normalverfahren mit Strich.
- Rechteckmodell: Höhe links, Breite oben, Fläche innen; Faktorreihenfolge Höhe · Breite.
- Das Zeichen ß nie als SS.
- Seitenzahl je Heft ein Vielfaches von 4 (Broschüre); Füllseiten heißen „Platz für Nebenrechnungen“.

## So siehst du die Seiten an
Seiten als Bild: `pdftoppm -r 60 -png -f <von> -l <bis> <datei>.pdf /tmp/<präfix>` und dann die PNG-Dateien mit dem Read-Werkzeug ansehen. Für Details einzelne Seiten mit -r 90. Den Text und die Lösungen kannst du auch in der .tex-Datei lesen. Bitte sieh dir jede Seite mindestens einmal als Bild an.

## Ergebnis
Schreibe dein Gutachten als Markdown-Datei (Pfad steht in deinem persönlichen Auftrag), auf Deutsch, sachlich und knapp. Aufbau je Konzept:
1. Kurzurteil (2–3 Sätze) für das Konzept insgesamt.
2. Fehler, die sicher korrigiert werden müssen, mit Heft (B/S/P), Seite, Aufgabe und dem konkreten Änderungsvorschlag.
3. Schwächen nach Priorität (hoch / mittel / niedrig), jeweils mit konkretem, umsetzbarem Vorschlag.
Am Ende: eine kurze Liste der heftübergreifenden Punkte.
Lies die Gutachten deiner Vorgänger (falls schon vorhanden) und wiederhole deren Punkte nicht; sage nur kurz, wo du widersprichst oder etwas ergänzt. Höchstens etwa 700 Wörter je Konzept. Verändere keine Dateien außer deinem Gutachten.
