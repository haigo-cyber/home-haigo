# Konzepthefte Mathematik (Seifferts Unterrichtsmedien)

Zehn Konzepthefte zu den zentralen Konzepten der Mathe-Werkzeuge, jedes in vier Niveaus:
Basis (●○○), Standard (●●○), Plus (●●●) und Extended (●●●●, bis zu den Themen der Oberstufe).

1 Teilen am Rechteck · 2 Zerlegen · 3 Bündeln und Entbündeln · 4 Zahlenstrahl · 5 Umkehraufgabe ·
6 Malnehmen am Rechteck · 7 Anteil am Streifen · 8 Waage · 9 Koordinatensystem und Vektor · 10 Potenzieren

Heft 10 Potenzieren (Dezember 2026, Generator `quellen/kpo.py`): Faktorkette, Quadrat, Würfel, Verdopplungsbaum, Zehnerpotenzen (Basis); Potenzen, große Zahlen, Potenzgesetze, kleine Hochzahlen, Wurzel, Wachstum (Standard); Schachbrett, Endziffern, Falten bis zum Mond, Vergleiche, Winkel-Quadrate (Plus).

Extended (Dezember 2026, `quellen/ext01.py` bis `ext10.py`, Rahmen `extlib.py`): je Konzept sieben Etappen von der Grundlage über die Mittelstufe bis zur Oberstufe (Analysis, Vektoren, Stochastik), 21 Seiten. Dazu das Gesamtheft `Konzepthefte_Extended_Gesamtheft` mit allen zehn Konzepten und einer Themenübersicht (176 Seiten).
Die älteren Hefte Basis, Standard und Plus nennen auf ihrer Reihenseite noch drei Niveaus, sie wurden nicht neu gebaut.

## Ordner

- `seiffert/` Ausgabe Seifferts Unterrichtsmedien (ohne ISBN und Anschrift)
- `evt/` Arbeitskopien mit EvT-Logo
- `eduki/` eduki-Ausgabe
- `quellen/` Python-Generatoren und Build-Skripte (pdflatex)
- `gutachten/` die fünf sequenziellen Gutachten je Gruppe (A: Hefte 2–5, B: Hefte 6–9)

## Bauen

Die Skripte erwarten den Arbeitsordner `/home/claude/k3`; bei anderem Ort die Pfade in
`mk2.sh`, `make.sh`, `buildall.sh` und `all3.sh` anpassen.

- Ein Heft: `./mk2.sh kze:1` (Modul:Niveau, optional Ausgabe `seiffert`, `evt` oder `eduki`)
- Pilotheft 1: `./make.sh standard Konzeptheft_1_Standard_Teilen_am_Rechteck evt`
- Alles in allen drei Ausgaben: `./all3.sh` (nur Basis, Standard, Plus)
- Extended, ein Heft: `./ext.sh ext06` (alle drei Ausgaben, optional `seiffert`, `evt` oder `eduki`). `PRUEF=1` rechnet die Beispiele und Lösungen mit sympy nach, `BAU=/pfad` legt den Arbeitsordner fest.
- Extended, Gesamtheft: `./gesamt.sh`

Leere Notizseiten werden nicht mehr angehängt (Heiko, 21.12.2026). Mit AUFFUELLEN=1 füllen mk2.sh und make.sh wie früher auf ein Vielfaches von 4 auf (Broschürendruck).
