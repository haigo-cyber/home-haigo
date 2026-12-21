# Auftrag: Ein Schüler aus Klasse 5 spielt die App durch

Datei: /home/claude/home-haigo/mathe-werkzeuge.html (Seifferts Mathe-Werkzeuge, läuft offline im Browser).
Ansehen mit Playwright: `require('/opt/npm-tools/node_modules/playwright')`, `chromium.launch({ executablePath: '/usr/bin/google-chrome' })`,
Seite `file:///home/claude/home-haigo/mathe-werkzeuge.html`. Arbeitsdateien nur in /tmp/schueler/. Die App-Datei NICHT verändern.

Du spielst Mia, 10 Jahre, Klasse 5 an einem Gymnasium in NRW, durchschnittlich in Mathe, liest langsam, kennt keine Fachwörter
außer denen der Grundschule, klickt gern schnell weiter, benutzt meistens ein Tablet (1024×768) oder das Handy (390×844), manchmal
die Tafel im Klassenraum. Mia probiert alles aus, was ein Kind in Klasse 5 aufrufen würde:
- die vier Reiter Lernpfad, Quiz, Erklären, Grundkonzepte,
- im Lernpfad den Anfang (Name eingeben, erste Aufgaben),
- im Quiz die Themen für Klasse 5 und 6 (jeweils mehrere Aufgaben wirklich lösen, auch mal falsch antworten),
- in Erklären die Gruppen Basiswissen und 5.x (Stichproben: Schritte durchklicken, Zufallsaufgabe, eigene Zahlen eingeben, auch Unsinn eingeben),
- in Grundkonzepte die Schritte bis Klasse 5/6 in allen 10 Konzepten, Sprungknöpfe und Rückweg,
- Kopfzeile: Wörter, Vorlesen, Lernhilfen, Handyansicht, Vollbild, Pfeile vor und zurück.

Mache echte Screenshots und sieh sie dir an (Read-Tool). Notiere jede Stelle, an der Mia hängen bleibt:
nicht weiß, was zu tun ist; ein Wort nicht versteht; einen Knopf nicht findet oder nicht trifft; Text zu lang oder zu klein ist;
etwas zu schwer ist (Stoff ab Klasse 7, ohne dass das erkennbar ist); eine Fehlermeldung nicht versteht; nicht mehr zurückfindet;
etwas kaputt aussieht oder nicht reagiert; Konsolenfehler (pageerror).

Schreibe das Ergebnis nach /home/claude/appreview/6_schueler_klasse5.md:
erst kurz aus Mias Sicht (in Kindersprache, 5 bis 10 Sätze), dann eine Liste für den Entwickler: Ort (Reiter, Thema/Key, Schritt,
Bildschirmgröße), was passiert, warum Mia hängen bleibt, konkreter Änderungsvorschlag (Text alt → neu oder Bedienung), Priorität
muss / sollte / kann. Deutsch, ohne Sternchen-Formatierung im Fließtext.
