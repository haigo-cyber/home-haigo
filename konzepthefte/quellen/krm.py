# Konzeptheft 6: Malnehmen am Rechteck – Basis, Standard, Plus
from heftlib import *

LV = int(os.environ.get("LEVEL", "1"))
TIT = "Malnehmen am Rechteck"


def _gitter(oben, seite, u=1.15):
    """Gittermultiplikation (lattice): Zehner über, Einer unter der Schräge"""
    t = [r"\begin{tikzpicture}[font=\sffamily]"]
    n, m = len(oben), len(seite)
    for i, a in enumerate(oben):
        t.append(r"\node at (%.2f,%.2f) {\textbf{%s}};" % ((i + 0.5) * u, 0.3, a))
        for j, b in enumerate(seite):
            p = int(a) * int(b); x, y = i * u, -j * u
            t.append(r"\draw (%.2f,%.2f) rectangle (%.2f,%.2f); \draw[black!55] (%.2f,%.2f) -- (%.2f,%.2f);" % (x, y, x + u, y - u, x + u, y, x - 0.35 * (i == 0), y - u - 0.35 * (i == 0)))
            t.append(r"\node at (%.2f,%.2f) {%d}; \node at (%.2f,%.2f) {%d};" % (x + 0.27 * u, y - 0.3 * u, p // 10, x + 0.72 * u, y - 0.72 * u, p % 10))
    for j, b in enumerate(seite): t.append(r"\node at (%.2f,%.2f) {\textbf{%s}};" % (n * u + 0.3, -(j + 0.5) * u, b))
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)
GITTER = _gitter("23", "14")
def kreuz(h, b, cells=None, W=7.5, H=3.2, fs=r"\large", leer=False):
    """Rechteck für h = [Teile], b = [Teile]; cells None → Produkte, leer → leere Felder"""
    rows = [{"lab": str(x), "h": max(float(str(x).replace(",", ".")) if str(x).replace(",", ".").replace(".", "").isdigit() else 3, 0.5)} for x in h]
    cols = []
    for j, y in enumerate(b):
        w = float(str(y).replace(",", ".")) if str(y).replace(",", ".").replace(".", "").isdigit() else 3
        cs = []
        for i, x in enumerate(h):
            if leer: cs.append("")
            elif cells: cs.append(cells[i][j])
            else:
                try: cs.append(de(float(str(x).replace(",", ".")) * float(str(y).replace(",", "."))))
                except ValueError: cs.append("")
        cols.append({"lab": str(y), "w": max(w, 0.5), "cells": cs})
    return rect(rows, cols, W=W, H=H, minw=1.4, minh=0.9, fs=fs)


def basis():
    H = Heft(6, "krm", 1, TIT, "Malnehmen ist Fläche:\\\\Punkte, Kästchen, Malkreuz.", kreuz([10, 3], [20, 4], W=8, H=3.6),
             "Verstehen mit Bild \\enspace·\\enspace Üben mit Bild \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Malnehmen wird als Rechteck verstanden: Reihen mal Anzahl je Reihe. Daraus folgen Tauschaufgabe, Kernaufgaben (Zerlegen in 5er und 10er), Flächen und das Malkreuz für zweistellige Zahlen.\par\smallskip
\textbf{Bild.} Links steht die Höhe (Anzahl der Reihen), oben die Breite, innen die Fläche. Diese Anordnung bleibt in allen Heften gleich, auch beim Teilen am Rechteck.\par\smallskip
\textbf{Zwischenschritte.} Bei Kernaufgaben und Malkreuz werden die Teilprodukte einzeln aufgeschrieben und dann addiert.\par\smallskip
\textbf{Häufige Fehler.} Beim Malkreuz wird nur Zehner mal Zehner und Einer mal Einer gerechnet (13 \mal 24 = 200 + 12).""")
    legende(H, r"""\begin{tabular}{@{}ll@{}}
\textbf{die Reihe} & eine Zeile im Punktefeld\\
\textbf{die Höhe} & links am Rechteck, wie viele Reihen\\
\textbf{die Breite} & oben am Rechteck, wie viele in einer Reihe\\
\textbf{die Fläche} & innen, das Ergebnis\\
\textbf{die Kernaufgabe} & leichte Aufgabe mit 1, 2, 5 oder 10\\
\textbf{das Malkreuz} & ein Rechteck in Teile zerlegt\\
\end{tabular}""", "Der QR-Code öffnet das Konzept „Malnehmen am Rechteck“ in den Seifferts Mathe-Werkzeugen.")

    H.kopf(1, "Malnehmen ist ein Punktefeld", "")
    H.add(erklaer(r"""\textbf{3 \mal 4}: 3 Reihen mit je 4 Punkten.\par\medskip
Ich zähle in Vierersprüngen: 4, 8, 12.\par\medskip
\textbf{3 \mal 4 = 12}""", punkte(3, 4, u=0.7), lw="0.55"))
    H.add(merke("Die erste Zahl sagt, wie viele Reihen. Die zweite Zahl sagt, wie viele in jeder Reihe."))
    J = [(2, 5), (4, 3), (3, 6), (5, 2)]
    cells = []
    for i, (r, c) in enumerate(J):
        cells.append(M(A(i, punkte(r, c, u=0.5) + r"\par\smallskip %s Reihen mit je %s \enspace %s \mal %s = %s" % (lz(0.7), lz(0.7), lz(0.7), lz(0.7), lz(0.9)))))
        H.sol(A(i, ""), "%d Reihen mit je %d; %d · %d = %d" % (r, c, r, c, r * c))
    H.add(jetztdu("Schreibe die Malaufgabe zum Bild.", cells, "6mm"), r"\newpage")
    U = [(2, 7), (4, 4), (3, 8), (6, 2), (5, 5), (3, 9)]
    cells = []
    for i, (r, c) in enumerate(U):
        cells.append(M(A(i, punkte(r, c, u=0.45) + r"\par\smallskip %s \mal %s = %s" % (lz(0.7), lz(0.7), lz(0.9)))))
        H.sol(A(i, ""), "%d · %d = %d" % (r, c, r * c))
    ueben(H, 1, "Punktefeld", "Zähle die Reihen. Zähle die Punkte in einer Reihe. Schreibe die Malaufgabe.", cells, [str(r * c) for r, c in U])

    H.kopf(2, "Die Tauschaufgabe", "")
    H.add(erklaer(r"""Ich drehe das Punktefeld. Aus 3 Reihen mit je 5 werden 5 Reihen mit je 3.\par\medskip
Die Anzahl bleibt gleich:\par \textbf{3 \mal 5 = 5 \mal 3 = 15}""", punkte(3, 5, u=0.55) + r"\qquad" + punkte(5, 3, u=0.55), lw="0.45"))
    H.add(merke("Bei Malaufgaben darf ich die Zahlen tauschen. Das Ergebnis bleibt gleich."))
    J = [(2, 9), (4, 7), (3, 10), (6, 5)]
    cells = []
    for i, (a, b) in enumerate(J):
        cells.append(M(A(i, r"%d \mal %d = %s \mal %s = %s" % (a, b, lz(0.7), lz(0.7), lz(0.9)))))
        H.sol(A(i, ""), "%d · %d = %d · %d = %d" % (a, b, b, a, a * b))
    H.add(jetztdu("Schreibe die Tauschaufgabe und das Ergebnis.", cells, "6mm"))
    H.add(r"\par\vspace{6mm}Welche Aufgabe ist leichter? Kreise sie ein und rechne.\par\medskip " + zellen([M(r"9 \mal 2 \quad oder \quad 2 \mal 9 \enspace = %s" % lz(0.9)), M(r"7 \mal 10 \quad oder \quad 10 \mal 7 \enspace = %s" % lz(0.9))], "6mm"))
    H.sol("2)", "2 · 9 = 18 (zweimal 9); 10 · 7 = 70")
    H.add(r"\newpage")
    U = [(8, 2), (10, 6), (5, 9), (2, 7), (9, 10), (5, 4)]
    cells = []
    for i, (a, b) in enumerate(U):
        cells.append(M(A(i, punkte(min(a, b), max(a, b), u=0.4) + r"\par\smallskip %d \mal %d = %s \mal %s = %s" % (a, b, lz(0.7), lz(0.7), lz(0.9)))))
        H.sol(A(i, ""), "%d · %d = %d · %d = %d" % (a, b, b, a, a * b))
    ueben(H, 2, "Die Tauschaufgabe", "Schreibe die Tauschaufgabe. Kreise die Aufgabe ein, die das Bild zeigt.", cells, [str(a * b) for a, b in U])

    H.kopf(3, "Kernaufgaben helfen", "")
    H.add(erklaer(r"""\textbf{7 \mal 6} ist schwer. Ich zerlege in \textbf{5 Reihen} und \textbf{2 Reihen}:\par
5 \mal 6 = 30 \enspace und \enspace 2 \mal 6 = 12.\par\medskip
\textbf{7 \mal 6 = 30 + 12 = 42}""", punkte(7, 6, split=5, u=0.42), lw="0.6"))
    H.add(merke("Ich zerlege in Kernaufgaben: 1 mal, 2 mal, 5 mal, 10 mal. Die kenne ich sicher."))
    J = [(6, 7), (8, 6), (9, 4)]
    cells = []
    for i, (a, b) in enumerate(J):
        if a == 9: t = r"9 \mal %d = 10 \mal %d $-$ 1 \mal %d = %s $-$ %s = %s" % (b, b, b, lz(0.8), lz(0.7), lz(0.8)); s = "9 · %d = %d − %d = %d" % (b, 10 * b, b, 9 * b)
        else: t = r"%d \mal %d = 5 \mal %d + %d \mal %d = %s + %s = %s" % (a, b, b, a - 5, b, lz(0.8), lz(0.8), lz(0.8)); s = "%d · %d = %d + %d = %d" % (a, b, 5 * b, (a - 5) * b, a * b)
        cells.append(A(i, (punkte(a, b, split=5, u=0.33) + r"\par\smallskip " if a != 9 else r"\textbf{9 \mal 4} ist fast 10 \mal 4.\par\smallskip ") + t))
        H.sol(A(i, ""), s)
    H.add(jetztdu("Rechne mit Kernaufgaben. Bei c) rechne 10 mal 4 minus 1 mal 4.", cells, "4mm", spalten=1), r"\newpage")
    U = [(7, 8), (6, 9), (8, 7), (7, 7), (6, 7), (6, 6)]
    cells = []
    for i, (a, b) in enumerate(U):
        cells.append(M(A(i, punkte(a, b, split=5, u=0.3) + r"\par\smallskip %d \mal %d = 5 \mal %d + %s \mal %d\par\smallskip = %s + %s = %s" % (a, b, b, lz(0.7), b, lz(0.8), lz(0.8), lz(0.8)))))
        H.sol(A(i, ""), "%d · %d = 5 · %d + %d · %d = %d + %d = %d" % (a, b, b, a - 5, b, 5 * b, (a - 5) * b, a * b))
    ueben(H, 3, "Kernaufgaben", "Die vollen Punkte sind 5 Reihen. Wie viele Reihen sind leer? Rechne beide Teile.", cells, [str(a * b) for a, b in U])

    H.kopf(4, "Rechtecke aus Kästchen", "")
    H.add(erklaer(r"""Ein Rechteck ist 3 Kästchen hoch und 7 Kästchen breit.\par
Es hat 3 Reihen mit je 7 Kästchen: \textbf{3 \mal 7 = 21 Kästchen}.\par\medskip
Das ist die \textbf{Fläche} des Rechtecks.""", grid(7, 3, "7", "3", u=0.55, fill="white"), lw="0.5"))
    H.add(merke("Fläche = Höhe mal Breite. Ich muss nicht jedes Kästchen zählen."))
    J = [(4, 6), (2, 9), (5, 5)]
    cells = []
    for i, (r, c) in enumerate(J):
        cells.append(M(A(i, grid(c, r, None, None, u=0.45, fill="white") + r"\par\smallskip Höhe %s, Breite %s, Fläche %s \mal %s = %s" % (lz(0.6), lz(0.6), lz(0.6), lz(0.6), lz(0.8))), "0.97"))
        H.sol(A(i, ""), "Höhe %d, Breite %d, %d · %d = %d" % (r, c, r, c, r * c))
    H.add(jetztdu("Bestimme die Fläche.", cells, "4mm", spalten=1), r"\newpage")
    U = [(3, 8), (6, 4), (2, 10), (4, 9)]
    cells = []
    for i, (r, c) in enumerate(U):
        cells.append(M(A(i, grid(c, r, None, None, u=0.4, fill="white") + r"\par\smallskip %s \mal %s = %s Kästchen" % (lz(0.6), lz(0.6), lz(0.8)))))
        H.sol(A(i, ""), "%d · %d = %d" % (r, c, r * c))
    cells.append(M(A(4, r"Zeichne ein Rechteck mit 12 Kästchen. Schreibe die Malaufgabe.\par\smallskip " + kfeld(3.0, 7.5) + r"\par\smallskip %s \mal %s = 12" % (lz(0.8), lz(0.8)))))
    cells.append(M(A(5, r"Zeichne ein anderes Rechteck mit 12 Kästchen.\par\smallskip " + kfeld(3.0, 7.5) + r"\par\smallskip %s \mal %s = 12" % (lz(0.8), lz(0.8)))))
    H.sol(A(4, ""), "z.\\,B. 3 · 4 = 12"); H.sol(A(5, ""), "z.\\,B. 2 · 6 = 12 oder 1 · 12 = 12")
    ueben(H, 4, "Rechtecke aus Kästchen", "Zähle Höhe und Breite. Rechne Höhe mal Breite.", cells, [str(r * c) for r, c in U])

    H.kopf(5, "Das Malkreuz: Zehner und Einer", "")
    H.add(erklaer(r"""\textbf{Mal Zehner:} 4 \mal 20 = 4 \mal 2 Zehner = 8 Zehner = 80.\par\medskip
\textbf{4 \mal 23}: Ich zerlege die Breite in \textbf{20} und \textbf{3}.\par
Zwei Teilflächen: \enspace 4 \mal 20 = 80 \enspace und \enspace 4 \mal 3 = 12.\par\medskip
\textbf{4 \mal 23 = 80 + 12 = 92}""", kreuz([4], [20, 3], W=6.5, H=1.6), lw="0.5"))
    H.add(merke("Ich zerlege die große Zahl in Zehner und Einer. Ich rechne jede Teilfläche und zähle zusammen."))
    J = [(3, 24), (5, 17)]
    cells = []
    for i, (a, b) in enumerate(J):
        z, e = b // 10 * 10, b % 10
        cells.append(A(i, row(kreuz([a], [z, e], W=6, H=1.4, leer=True), r"\textbf{%d \mal %d}\par\smallskip %d \mal %d = %s\par\smallskip %d \mal %d = %s\par\smallskip zusammen %s" % (a, b, a, z, lz(0.9), a, e, lz(0.9), lz(1.0)), "0.5")))
        H.sol(A(i, ""), "%d · %d = %d; %d · %d = %d; %d" % (a, z, a * z, a, e, a * e, a * b))
    H.add(jetztdu("Schreibe die Teilflächen ins Rechteck. Rechne.", cells, "4mm", spalten=1), r"\newpage")
    U = [(4, 26), (3, 38), (7, 14), (6, 25), (8, 43), (5, 36)]
    cells = []
    for i, (a, b) in enumerate(U):
        z, e = b // 10 * 10, b % 10
        cells.append(M(A(i, kreuz([a], [z, e], W=6.2, H=1.3, leer=True) + r"\par\smallskip %d \mal %d = %s + %s = %s" % (a, b, lz(0.9), lz(0.8), lz(1.0)))))
        H.sol(A(i, ""), "%d · %d = %d + %d = %d" % (a, b, a * z, a * e, a * b))
    ueben(H, 5, "Das Malkreuz", "Rechne die Teilflächen aus. Schreibe sie ins Rechteck. Zähle sie zusammen.", cells, [str(a * b) for a, b in U])

    H.kopf(6, "Das große Malkreuz", "")
    H.add(erklaer(r"""\textbf{13 \mal 24}: Ich zerlege beide Zahlen: 13 = 10 + 3, 24 = 20 + 4.\par
Vier Teilflächen: \enspace 200, \enspace 40, \enspace 60, \enspace 12.\par\medskip
\textbf{13 \mal 24 = 200 + 40 + 60 + 12 = 312}""", kreuz([10, 3], [20, 4], W=6.5, H=3.0), lw="0.5"))
    H.add(merke("Beim großen Malkreuz gibt es vier Teilflächen. Ich vergesse keine."))
    J = [(12, 23), (14, 31)]
    cells = []
    for i, (a, b) in enumerate(J):
        h = [a // 10 * 10, a % 10]; w = [b // 10 * 10, b % 10]
        cells.append(M(A(i, r"\textbf{%d \mal %d}\par\smallskip " % (a, b) + kreuz(h, w, W=6.3, H=2.6, leer=True) + r"\par\smallskip %s + %s + %s + %s = %s" % (lz(0.8), lz(0.8), lz(0.8), lz(0.7), lz(1.0)))))
        H.sol(A(i, ""), "%d + %d + %d + %d = %d" % (h[0] * w[0], h[0] * w[1], h[1] * w[0], h[1] * w[1], a * b))
    H.add(jetztdu("Fülle das Malkreuz aus.", cells, "4mm"), r"\newpage")
    U = [(11, 25), (13, 32), (21, 14), (15, 15)]
    cells = []
    for i, (a, b) in enumerate(U):
        h = [a // 10 * 10, a % 10]; w = [b // 10 * 10, b % 10]
        cells.append(M(A(i, r"\textbf{%d \mal %d}\par\smallskip " % (a, b) + kreuz(h, w, W=6.3, H=2.6, leer=True) + r"\par\smallskip %s + %s + %s + %s = %s" % (lz(0.8), lz(0.8), lz(0.8), lz(0.7), lz(1.0)))))
        H.sol(A(i, ""), "%d + %d + %d + %d = %d" % (h[0] * w[0], h[0] * w[1], h[1] * w[0], h[1] * w[1], a * b))
    ueben(H, 6, "Das große Malkreuz", "Rechne alle vier Teilflächen aus. Schreibe sie ins Malkreuz. Zähle sie zusammen.", cells, [str(a * b) for a, b in U])

    selbstcheck(H, [
        ("Malaufgaben im Punktefeld finden.", r"4 Reihen mit je 6: %s" % lz(1.6), "4 · 6 = 24"),
        ("die Tauschaufgabe nutzen.", r"2 \mal 8 = %s \mal %s = %s" % (lz(0.6), lz(0.6), lz(0.8)), "8 · 2 = 16"),
        ("mit Kernaufgaben rechnen.", r"7 \mal 8 = 5 \mal 8 + 2 \mal 8\par = %s + %s = %s" % (lz(0.8), lz(0.8), lz(0.8)), "40 + 16 = 56"),
        ("die Fläche von Rechtecken bestimmen.", r"6 hoch, 7 breit: %s Kästchen" % lz(0.8), "42"),
        ("mit dem Malkreuz rechnen.", r"6 \mal 34\par = %s + %s = %s" % (lz(0.8), lz(0.7), lz(0.9)), "180 + 24 = 204"),
        ("mit dem großen Malkreuz rechnen.", r"12 \mal 15 = %s" % lz(1.0), "100 + 50 + 20 + 10 = 180")])
    H.finish()


def standard():
    H = Heft(6, "krm", 2, TIT, "Malnehmen ohne Bild:\\\\Malkreuz, Kommazahlen, Flächen und Terme.", kreuz(["a", "b"], ["c", "d"], cells=[["ac", "ad"], ["bc", "bd"]], W=7, H=3.4),
             "Trainieren ohne Bild \\enspace·\\enspace Brücken zum Fachunterricht \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Das Malkreuz wird ohne Kästchenbild trainiert: zweistellig, dreistellig, mit Kommazahlen und bei Flächenberechnungen. Die Brücken führen zur schriftlichen Multiplikation, zum Ausmultiplizieren von Termen und zu Bruch mal Bruch.\par\smallskip
\textbf{Zwischenschritte.} Das Malkreuz wird als Tabelle gezeichnet. Alle Teilprodukte stehen sichtbar, die Summe darunter.""")
    H.kopf("", "Kurz und bündig: das Malkreuz", "", art="Vorweg")
    H.add(erklaer(r"""\begin{minipage}[c]{0.55\linewidth}
\textbf{34 \mal 27}\par
Zerlegen: 34 = 30 + 4, \enspace 27 = 20 + 7\par
Teilprodukte: 600 + 210 + 80 + 28 = 918\par\medskip
\textbf{Kommazahlen:} 2,3 \mal 1,4: 2 + 0,8 + 0,3 + 0,12 = 3,22\par
\textbf{Terme:} (x + 3)(x + 5) = x² + 5x + 3x + 15
\end{minipage}\hfill\begin{minipage}[c]{0.4\linewidth}\centering """ + stelltafel(["\\mal", "20", "7"], [["30", "600", "210"], ["4", "80", "28"]], w=1.2) + r"\end{minipage}"))
    H.add(merke("Ich zerlege beide Zahlen. Jeder Teil der einen Zahl wird mit jedem Teil der anderen Zahl malgenommen."))
    H.add(qr_box("Der QR-Code öffnet das Konzept „Malnehmen am Rechteck“ in den Seifferts Mathe-Werkzeugen."), r"\newpage")

    def tab(a, b, show=False):
        za = [int(x) for x in ([a // 100 * 100] if a >= 100 else []) + [a // 10 % 10 * 10 if a >= 100 else a // 10 * 10, a % 10] if x]
        zb = [int(x) for x in ([b // 100 * 100] if b >= 100 else []) + [b // 10 % 10 * 10 if b >= 100 else b // 10 * 10, b % 10] if x]
        rows = [[str(x)] + [(str(x * y) if show else " ") for y in zb] for x in za]
        return stelltafel(["\\mal"] + [str(y) for y in zb], rows, w=1.3), sum(x * y for x in za for y in zb), za, zb
    H.kopf(1, "Malkreuz zweistellig", "Bei a) und b) ist alles vorgegeben. Bei c) und d) trägst du die Zerlegung selbst ein. Bei e) und f) zeichnest du das Malkreuz selbst.")
    T1 = [(34, 27), (46, 53), (28, 19), (65, 42), (37, 38), (84, 76)]
    cells = []
    for i, (a, b) in enumerate(T1):
        t, s_, za, zb = tab(a, b)
        if i >= 4: t = r"Zeichne das Malkreuz selbst:\par\smallskip " + kfeld(2.5, 7.5)
        elif i >= 2: t = stelltafel(["\\mal", " ", " "], [[" ", " ", " "], [" ", " ", " "]], w=1.3)
        cells.append(M(A(i, r"\textbf{%d \mal %d}\par\smallskip " % (a, b) + t + r"\par\smallskip Summe: \linie")))
        H.sol(A(i, ""), " + ".join(str(x * y) for x in za for y in zb) + " = %d" % (a * b))
    H.add(zellen(cells, "7mm"))
    H.add(kontrolle([str(a * b) for a, b in T1], 61), r"\newpage")

    H.kopf(2, "Malkreuz mit großen Zahlen", "Jetzt hat eine Zahl drei Stellen. Das Malkreuz bekommt mehr Felder.")
    T2 = [(236, 4), (518, 7), (124, 32), (305, 26)]
    cells = []
    for i, (a, b) in enumerate(T2):
        t, s, za, zb = tab(a, b)
        cells.append(M(A(i, r"\textbf{%d \mal %d}\par\smallskip " % (a, b) + t + r"\par\smallskip Summe: \linie")))
        H.sol(A(i, ""), " + ".join(str(x * y) for x in za for y in zb) + " = %d" % (a * b))
    H.add(zellen(cells, "8mm"))
    H.add(r"\par\vspace{6mm}\aufg{e)} Ohne Vorlage: Zeichne selbst ein Malkreuz für 47 \mal 316.\par\smallskip" + kfeld(2.5))
    H.add(r"\par\vspace{5mm}\aufg{f)} \textbf{Fehler finden:} Jonas rechnet 305 \mal 26 = 6000 + 30 = 6030. Was hat er vergessen? Rechne richtig." + antwort(2))
    H.sol("e)", "47 · 316 = 12\\,000 + 400 + 240 + 2100 + 70 + 42 = 14\\,852")
    H.sol("f)", "Er hat nur 300 · 20 und 5 · 6 gerechnet. Es fehlen 300 · 6 = 1800 und 5 · 20 = 100: 6000 + 1800 + 100 + 30 = 7930")
    H.add(kontrolle([str(a * b) for a, b in T2] + ["14\\,852"], 62), r"\newpage")

    H.kopf(3, "Kommazahlen am Malkreuz", "Zerlege in Einer und Zehntel. Achte bei jedem Teilprodukt auf das Komma.")
    T3 = [("2,3", "1,4"), ("3,5", "2,2"), ("1,2", "4,5"), ("6", "2,7"), ("0,4", "0,8"), ("12,5", "0,6")]
    from decimal import Decimal as Dm
    cells = []
    for i, (a, b) in enumerate(T3):
        def parts(x):
            d = Dm(x.replace(",", ".")); g = int(d); r = d - g
            return [p for p in ([Dm(g)] if g else []) + ([r] if r else [])]
        pa, pb = parts(a), parts(b)
        rows = [[de(float(x))] + [" "] * len(pb) for x in pa]
        cells.append(M(A(i, r"\textbf{%s \mal %s}\par\smallskip " % (a, b) + stelltafel(["\\mal"] + [de(float(y)) for y in pb], rows, w=1.3) + r"\par\smallskip Summe: \linie")))
        prods = [x * y for x in pa for y in pb]
        H.sol(A(i, ""), (" + ".join(de(float(p)) for p in prods) + " = " + de(float(sum(prods)))) if len(prods) > 1 else "%s · %s = %s (%s · %s = %s, Komma setzen)" % (a, b, de(float(sum(prods))), a.replace(",", "").lstrip("0"), b.replace(",", "").lstrip("0"), int(a.replace(",", "")) * int(b.replace(",", ""))))
    H.add(zellen(cells, "7mm"))
    H.add(r"\par\vspace{5mm}\aufg{g)} Überschlag: Warum muss 2,3 \mal 1,4 zwischen 2 und 4 liegen?" + antwort(1))
    H.sol("g)", "2 · 1 = 2 < 2,3 · 1,4 < 2,5 · 1,6 = 4")
    H.add(r"\par\vspace{5mm}\aufg{h)} \textbf{Fehler finden:} Mia rechnet 0,4 \mal 0,8 = 3,2. Was ist falsch? Begründe mit Zehnteln." + antwort(2) + r"\newpage")
    H.sol("h)", "4 Zehntel · 8 Zehntel = 32 Hundertstel = 0,32. Ein Teil vom Teil ist kleiner als jeder Faktor.")

    H.kopf(4, "Flächen berechnen", "Fläche = Höhe mal Breite (bei Beeten und Zimmern sagt man Länge mal Breite). Schreibe die Einheit dazu: cm² oder m².")
    T4 = [("Ein Beet ist 4,5 m lang und 3 m breit.", "4,5 · 3 = 12 + 1,5 = 13,5 m²"), ("Ein Zimmer ist 5,2 m lang und 3,5 m breit. Wie viel Teppich braucht man?", "5 · 3 + 5 · 0,5 + 0,2 · 3 + 0,2 · 0,5 = 15 + 2,5 + 0,6 + 0,1 = 18,2 m²"),
          ("Ein Foto ist 13 cm hoch und 18 cm breit.", "10 · 18 + 3 · 18 = 180 + 54 = 234 cm²"), ("Ein Schulhof ist 48 m lang und 35 m breit.", "40 · 30 + 40 · 5 + 8 · 30 + 8 · 5 = 1200 + 200 + 240 + 40 = 1680 m²")]
    for i, (t, s) in enumerate(T4):
        H.add(r"\aufg{%d}%s Berechne die Fläche mit Malkreuz.\par\smallskip" % (i + 1, t) + kfeld(2.0) + antwort(1) + r"\par\vspace{3mm}")
        H.sol("%d)" % (i + 1), s)
    H.add(r"\newpage")

    H.kopf("A", "Schriftlich multiplizieren", "Das Normalverfahren fasst die Spalten des Malkreuzes zusammen.", art="Brücke")
    H.add(erklaer(r"""\textbf{34 \mal 27}\par\smallskip
Malkreuz, Spalte 20: \enspace 600 + 80 = 680, das ist 34 \mal 2 Zehner.\par Malkreuz, Spalte 7: \enspace 210 + 28 = 238, das ist 34 \mal 7.\par
Schriftlich: 34 \mal 2 Zehner = 680, \enspace 34 \mal 7 = 238, \enspace 680 + 238 = 918\par\smallskip
Beide Wege zeigen dasselbe Rechteck, nur anders zusammengefasst."""))
    TA = [(46, 23), (58, 34), (127, 45), (306, 28)]
    cells = []
    for i, (a, b) in enumerate(TA):
        cells.append(M(A(i, r"\textbf{%d \mal %d}\par\smallskip " % (a, b) + kfeld(3.0, 7.5))))
        H.sol(A(i, ""), "%d · %d = %d + %d = %d" % (a, b, a * (b // 10 * 10), a * (b % 10), a * b))
    H.add(r"\aufg{1}Rechne schriftlich. Prüfe mit dem Malkreuz.\par\medskip" + zellen(cells, "6mm") + r"\newpage")

    H.kopf("B", "Terme ausmultiplizieren", "Das Malkreuz funktioniert auch mit Buchstaben.", art="Brücke")
    H.add(erklaer(r"""\textbf{(x + 3) \mal (x + 5)}\par Teilprodukte: x \mal x = x², \enspace x \mal 5 = 5x, \enspace 3 \mal x = 3x, \enspace 3 \mal 5 = 15\par
\textbf{(x + 3)(x + 5) = x² + 8x + 15}""", kreuz(["x", "3"], ["x", "5"], cells=[["x²", "5x"], ["3x", "15"]], W=5, H=2.6), lw="0.58"))
    TB = [("(x + 2)(x + 4)", "x² + 6x + 8"), ("(a + 5)(a + 1)", "a² + 6a + 5"), ("(x + 3)(2x + 1)", "2x² + 7x + 3"), ("(x + 4)(x $-$ 2)", "x² − 2x + 4x − 8 = x² + 2x − 8 (das Feld mit −2 wird abgezogen)"), ("(2a + 3)(3a + 2)", "6a² + 13a + 6"), ("(x + y)(x + 1)", "x² + x + xy + y")]
    cells = []
    for i, (t, s) in enumerate(TB):
        cells.append(M(A(i, r"\textbf{%s}\par\smallskip Teilprodukte: \linie\par\smallskip = \linie" % t)))
        H.sol(A(i, t.replace("$-$", "−")), "= " + s)
    H.add(r"\aufg{1}Multipliziere mit dem Malkreuz aus. Fasse zusammen.\par\medskip" + zellen(cells, "8mm") + r"\newpage")

    H.kopf("C", "Bruch mal Bruch", "Auch Brüche lassen sich am Rechteck malnehmen: Ein Teil vom Teil.", art="Brücke")
    H.add(erklaer(r"""\textbf{\(\frac{2}{3}\) \mal \(\frac{3}{4}\)}: Das Ganze (ein Rechteck) wird in 3 Reihen und 4 Spalten geteilt: 12 Felder. \(\frac{3}{4}\) sind 3 Spalten, \(\frac{2}{3}\) sind 2 Reihen.\par
2 Reihen und 3 Spalten liegen übereinander: 6 Felder.\par\medskip
\(\frac{2}{3}\) \mal \(\frac{3}{4}\) = \(\dfrac{2 \cdot 3}{3 \cdot 4}\) = \(\dfrac{6}{12}\) = \(\dfrac{1}{2}\)""", pic(r"""\begin{tikzpicture}
\fill[pattern=north east lines,pattern color=black!40] (0,0) rectangle (3,3);
\fill[pattern=north west lines,pattern color=black!40] (0,0) rectangle (4,2);
\draw[step=1,black!60] (0,0) grid (4,3); \draw[line width=1.2pt] (0,0) rectangle (4,3);
\end{tikzpicture}"""), lw="0.6"))
    TC = [((1, 2), (3, 4)), ((2, 3), (1, 5)), ((3, 4), (2, 3)), ((1, 3), (3, 5))]
    from fractions import Fraction as Fr
    cells = []
    for i, ((a, b), (c, d)) in enumerate(TC):
        cells.append(M(A(i, r"\(\frac{%d}{%d}\) \mal \(\frac{%d}{%d}\) = \(\frac{\square}{\square}\) = %s" % (a, b, c, d, lz(1.2)) + r"\par\smallskip " + kfeld(3.0, 4.0))))
        r = Fr(a * c, b * d)
        H.sol(A(i, ""), "%d/%d = %s" % (a * c, b * d, "%d/%d" % (r.numerator, r.denominator)))
    H.add(r"\aufg{1}Rechne. Zeichne ein Rechteck dazu. Kürze, wenn es geht.\par\medskip" + zellen(cells, "6mm") + r"\newpage")
    H.finish()


def plus():
    H = Heft(6, "krm", 3, TIT, "Rechtecke erforschen:\\\\Fläche, Umfang, Quadrate und Tricks.", kreuz(["a", "b"], ["a", "b"], cells=[["a²", "ab"], ["ab", "b²"]], W=6, H=3.4),
             "Fläche und Umfang \\enspace·\\enspace Quadrate \\enspace·\\enspace Tricks \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Für Kinder, die das Malkreuz sicher nutzen. Sie vergleichen Fläche und Umfang, begründen binomische Formeln am Quadrat, erklären Rechentricks und lösen Malkreuz-Rätsel.\par\smallskip
\textbf{Zwischenschritte.} Jede Begründung hat eine Skizze am Rechteck und einen Satz mit \enquote{weil}.""")
    H.kopf(1, "Fläche und Umfang", "Gleiche Fläche heißt nicht gleicher Umfang.")
    H.add(r"\aufg{1}Finde alle Rechtecke mit ganzen Seiten und der Fläche 24 cm². Berechne jeweils den Umfang. Trage in eine Tabelle ein.\par\smallskip" + kfeld(4.0) + r"\par\vspace{3mm}")
    rs = [(a, 24 // a) for a in range(1, 5) if 24 % a == 0]
    H.sol("1)", "; ".join("%d · %d: U = %d cm" % (a, b, 2 * (a + b)) for a, b in rs))
    H.add(r"\aufg{2}Welches Rechteck hat den kleinsten Umfang? Was fällt dir auf?" + antwort(2) + r"\par\vspace{3mm}")
    H.sol("2)", "4 · 6 mit 20 cm. Je ähnlicher Länge und Breite, desto kleiner der Umfang; am kleinsten wäre ein Quadrat.")
    H.add(r"\aufg{3}Ein Zaun ist 20 m lang. Welches rechteckige Gehege hat die größte Fläche? Probiere mit Tabelle.\par\smallskip" + kfeld(3.5) + antwort(1) + r"\newpage")
    H.sol("3)", "5 m · 5 m = 25 m² (Quadrat). 4 · 6 = 24, 3 · 7 = 21, …")
    H.kopf(2, "Quadrate am Rechteck", "Ein Quadrat ist ein Rechteck mit gleicher Höhe und Breite.")
    H.add(erklaer(r"""\textbf{(a + b)² = a² + 2ab + b²}: Das Quadrat hat vier Teile: a², zweimal ab und b².\par\smallskip
Beispiel: 23² = (20 + 3)² = 400 + 120 + 9 = 529""", kreuz(["a", "b"], ["a", "b"], cells=[["a²", "ab"], ["ab", "b²"]], W=4.5, H=3), lw="0.6"))
    T2 = [21, 32, 45, 51, 61, 104]
    cells = []
    for i, n in enumerate(T2):
        if n == 99: t = "(100 $-$ 1)²"; s = "10 000 − 200 + 1 = 9801"
        else:
            a, b = n // 10 * 10, n % 10; t = "(%d + %d)²" % (a, b); s = "%d + %d + %d = %d" % (a * a, 2 * a * b, b * b, n * n)
        cells.append(M(A(i, r"%d² = %s = \linie" % (n, t))))
        H.sol(A(i, ""), s)
    H.add(r"\aufg{1}Rechne im Kopf mit dem Quadrat. Schreibe die drei Teile.\par\medskip" + zellen(cells, "7mm"))
    H.add(r"\par\vspace{5mm}\aufg{2}Zeichne ein Bild für (a $-$ b)² = a² $-$ 2ab + b². Warum muss man b² wieder addieren?\par\smallskip" + kfeld(3.5) + antwort(2) + r"\newpage")
    H.sol("2)", "Vom großen Quadrat a² nimmt man zwei Streifen weg. Dabei wird das kleine Quadrat b² zweimal abgezogen, also einmal wieder addieren.")
    H.kopf(3, "Rechentricks", "Warum funktionieren diese Tricks? Begründe mit einem Rechteck.")
    H.add(r"\aufg{1}23 \mal 17 = 20² $-$ 3² = 400 $-$ 9 = 391. Begründe mit (a + b)(a $-$ b) = a² $-$ b². Rechne damit 52 \mal 48 und 105 \mal 95.\par\smallskip" + kfeld(3.5) + antwort(1) + r"\par\vspace{3mm}")
    H.sol("1)", "(a + b)(a − b) = a² − ab + ab − b² = a² − b². 52 · 48 = 2500 − 4 = 2496; 105 · 95 = 10 000 − 25 = 9975")
    H.add(r"\aufg{2}Mal 11: 43 \mal 11 = 473 (4, 4 + 3, 3). Begründe mit dem Malkreuz 43 \mal (10 + 1). Was passiert bei 78 \mal 11?\par\smallskip" + kfeld(3.0) + antwort(2) + r"\par\vspace{3mm}")
    H.sol("2)", "43 · 10 + 43 · 1 = 430 + 43 = 473: Die Ziffern werden verschoben addiert. 78 · 11 = 780 + 78 = 858 (7 + 8 = 15 gibt einen Übertrag).")
    H.add(r"\aufg{3}Mal 25: 36 \mal 25 = 36 : 4 \mal 100 = 900. Warum klappt das?" + antwort(2) + r"\newpage")
    H.sol("3)", "25 = 100 : 4. Also 36 · 25 = 36 · 100 : 4 = 3600 : 4 = 900.")
    H.kopf(4, "Malkreuz-Rätsel", "In jedem Malkreuz fehlen Zahlen. Finde sie und schreibe auf, wie.")
    def rkreuz(hl, bl, cells):
        return kreuz(hl, bl, cells=cells, W=6, H=2.6)
    cells = [M(A(0, rkreuz(["30", "?"], ["20", "?"], [["", "210"], ["80", "28"]]))), M(A(1, rkreuz(["?", "?"], ["?", "6"], [["400", "?"], ["40", "12"]]))),
             M(A(2, rkreuz(["?", "5"], ["?", "?"], [["1200", "?"], ["200", "15"]]))), M(A(3, rkreuz(["x", "?"], ["x", "?"], [["x²", "7x"], ["2x", "?"]])))]
    H.sol("a)", "Zeile 4 (80 : 20), Spalte 7 (210 : 30); 30 · 20 = 600; 34 · 27 = 918")
    H.sol("b)", "Zeile 2 (12 : 6), Spalte 20 (40 : 2), Zeile 20 (400 : 20); 20 · 6 = 120; 22 · 26 = 572")
    H.sol("c)", "Spalte 40 (200 : 5), Spalte 3 (15 : 5), Zeile 30 (1200 : 40); 30 · 3 = 90; 35 · 43 = 1505")
    H.sol("d)", "Spalte 7, Zeile 2, 2 · 7 = 14: (x + 2)(x + 7) = x² + 9x + 14")
    H.add(zellen(cells, "8mm"))
    H.add(r"\par\vspace{6mm}\aufg{e)} Erfinde selbst ein Malkreuz-Rätsel mit genau einer Lösung.\par\smallskip" + kfeld(3.5) + r"\newpage")
    H.sol("e)", "individuell; z.\\,B. zwei Randzahlen und zwei Innenzahlen angeben")
    H.kopf(5, "Offene Aufgaben", "Mehrere Lösungen sind möglich.")
    H.add(r"\aufg{1}Ein Rechteck wird doppelt so lang und doppelt so breit. Wie verändert sich die Fläche? Und wenn es dreimal so lang und halb so breit wird?\par\smallskip" + kfeld(3.5) + antwort(2) + r"\par\vspace{3mm}")
    H.sol("1)", "Doppelt und doppelt: 4-fache Fläche. Dreimal und halb: 1,5-fache Fläche.")
    H.add(r"\aufg{2}Finde zwei Zahlen, deren Summe 20 ist und deren Produkt möglichst groß ist. Begründe mit Rechtecken.\par\smallskip" + kfeld(3.0) + antwort(1) + r"\par\vspace{3mm}")
    H.sol("2)", "10 · 10 = 100; jede andere Zerlegung (9 · 11 = 99, 8 · 12 = 96) ergibt weniger: Das Quadrat hat bei gleichem Umfang die größte Fläche.")
    H.add(r"\aufg{3}Beim Gittermultiplizieren (englisch: lattice) schreibt man jedes Teilprodukt mit Zehner und Einer in ein geteiltes Kästchen. Das Bild zeigt 23 \mal 14 = 322. Erkläre, wie die Schrägen zusammengezählt werden. Warum ist es dasselbe wie das Malkreuz? Rechne dann \mbox{34 \mal 27} ebenso.\par\smallskip\begin{minipage}[c]{0.3\linewidth}" + GITTER + r"\end{minipage}\hfill\begin{minipage}[c]{0.66\linewidth}" + kfeld(4.0) + r"\end{minipage}" + r"\newpage")
    H.sol("3)", "Jedes Kästchen enthält ein Teilprodukt Ziffer mal Ziffer; die Diagonalen sammeln gleiche Stellenwerte. Das sind die Felder des Malkreuzes, nach Stellen sortiert. 23 · 14: rechts 2, Mitte 8 + 1 + 3 = 12 (2 hin, 1 weiter), links 2 + 0 + 0 + 1 = 3. Und 34 · 27 = 918.")
    H.finish()


{1: basis, 2: standard, 3: plus}[LV]()
