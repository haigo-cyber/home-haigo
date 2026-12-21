# Auftrag: Gutachten zur App „Seifferts Mathe-Werkzeuge“ (Version Nr. 41)

Datei: /home/claude/home-haigo/mathe-werkzeuge.html (eine einzige HTML-Datei, läuft offline im Browser).
Zielgruppe: Gymnasium NRW, Klassen 5 bis 10, Einsatz an der digitalen Tafel und auf dem Handy, auch im Gemeinsamen Lernen (Inklusion).

Schwerpunkt: der neue vierte Reiter „Grundkonzepte“ (neben Lernpfad, Quiz, Erklären) mit seinen 10 Konzepten
(Teilen am Rechteck, Zerlegen, Bündeln und Entbündeln, Zahlenstrahl, Umkehraufgabe, Malnehmen am Rechteck,
Anteil am Streifen, Waage, Koordinatensystem und Vektor, Potenzieren). Jedes Konzept führt in Schritten von Klasse 5
bis ab Klasse 10 und hat Sprungknöpfe zu passenden Themen. Prüfe außerdem, wie sich der Reiter in die App einfügt
(Navigation, Übergänge zu Erklären und Quiz). Den Rest der App nur stichprobenartig.

So arbeitest du:
- Ansehen mit Playwright: `require('/opt/npm-tools/node_modules/playwright')`, Browser `chromium.launch({ executablePath: '/usr/bin/google-chrome' })`.
  Seite: `file:///home/claude/home-haigo/mathe-werkzeuge.html#<key>`; Konzept-Keys: krd kze kbu kzs kum krm kan kwa kks kpo.
  Reiter: `#modes .mode[data-mode="konz"]`. Seitenleiste ein/aus: `#sideToggle`. Handyansicht: Viewport 390×844.
  Schritte weiterschalten: suche im jeweiligen Panel `#panel-<key>` die Weiter-Knöpfe. Mache Screenshots (Desktop 1400×900 und Handy) und sieh sie dir an (Read-Tool).
- Arbeitsdateien nur in /tmp/<deine Rolle>/ anlegen. Die App-Datei NICHT verändern.
- Lies die Gutachten deiner Vorgänger in /home/claude/appreview/ und wiederhole deren Punkte nicht; widersprich begründet, wo nötig.
- Schreibe konkret: Konzept, Schritt, was genau, Vorschlag. Am Ende eine priorisierte Liste: muss / sollte / kann.
- Deutsch, sachlich, ohne Sternchen-Formatierung im Fließtext (Überschriften mit # sind ok).
