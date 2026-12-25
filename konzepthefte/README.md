# Konzepthefte Mathematik (Seifferts Unterrichtsmedien)

Zehn Konzepthefte zu den zentralen Konzepten der Mathe-Werkzeuge, jedes in vier Niveaus:
Basis (●○○), Standard (●●○), Plus (●●●) und Extended (●●●●, von Klasse 1 bis zur Oberstufe).

1 Teilen am Rechteck · 2 Zerlegen · 3 Bündeln und Entbündeln · 4 Zahlenstrahl · 5 Umkehraufgabe ·
6 Malnehmen am Rechteck · 7 Anteil am Streifen · 8 Waage · 9 Koordinatensystem und Vektor · 10 Potenzieren

Heft 10 Potenzieren (Dezember 2026, Generator `quellen/kpo.py`): Faktorkette, Quadrat, Würfel, Verdopplungsbaum, Zehnerpotenzen (Basis); Potenzen, große Zahlen, Potenzgesetze, kleine Hochzahlen, Wurzel, Wachstum (Standard); Schachbrett, Endziffern, Falten bis zum Mond, Vergleiche, Winkel-Quadrate (Plus).

Extended (Dezember 2026, `quellen/ext01.py` bis `ext10.py`, Rahmen `extlib.py`): je Konzept neun oder zehn Etappen durchgehend von Klasse 1 bis zur Oberstufe (Klasse 1/2, 3/4, 5/6, 7/8, 9/10, Oberstufe; Angaben sind Richtwerte), 25 bis 35 Seiten. Dazu das Gesamtheft `Konzepthefte_Extended_Gesamtheft` mit allen zehn Konzepten, Klassenübersicht und Themenübersicht der Oberstufe (240 Seiten).
Päckchen schreibt man mit `pp("Text", ["7 + {3} = 10", …])`, die Lösung steht in geschweiften Klammern und wird mitgeprüft.
Einstiegsseiten "Langsam anfangen" (vor allem Vektorrechnung) stehen in `langsam.py`, Tipps zu den Aufgaben in `tipps.py`. Alle Hefte (Basis bis Extended) wurden im Dezember 2026 in zwei Runden überarbeitet, siehe `gutachten/C_zwei_runden_2026-12.md`.

## Ordner

- `seiffert/` Ausgabe Seifferts Unterrichtsmedien (ohne ISBN und Anschrift)
- `evt/` Arbeitskopien mit EvT-Logo
- `eduki/` eduki-Ausgabe
- `quellen/` Python-Generatoren und Build-Skripte (pdflatex)
- `gutachten/` die fünf sequenziellen Gutachten je Gruppe (A: Hefte 2–5, B: Hefte 6–9)

## Bauen

Die Skripte erwarten den Arbeitsordner `/home/claude/k3`; bei anderem Ort die Pfade in
`mk2.sh`, `make.sh`, `buildall.sh` und `all3.sh` anpassen.

- Basis, Standard und Plus, alle 30 Hefte aus jedem Ordner heraus: `./alt.sh eduki` (Ausgabe wählen, Ergebnis in `BAU`), einzelne: `HEFTE="kze:1 basis" ./alt.sh eduki`
- Älterer Weg, ein Heft: `./mk2.sh kze:1` (Modul:Niveau, optional Ausgabe `seiffert`, `evt` oder `eduki`)
- Pilotheft 1: `./make.sh standard Konzeptheft_1_Standard_Teilen_am_Rechteck evt`
- Alles in allen drei Ausgaben: `./all3.sh` (nur Basis, Standard, Plus)
- Extended, ein Heft: `./ext.sh ext06` (alle drei Ausgaben, optional `seiffert`, `evt` oder `eduki`). `PRUEF=1` rechnet die Beispiele und Lösungen mit sympy nach, `BAU=/pfad` legt den Arbeitsordner fest.
- Extended, Gesamtheft: `./gesamt.sh`

Leere Notizseiten werden nicht mehr angehängt (Heiko, 21.12.2026). Mit AUFFUELLEN=1 füllen mk2.sh und make.sh wie früher auf ein Vielfaches von 4 auf (Broschürendruck).
