# Konzeptheft 2: Zerlegen – Basis, Standard, Plus (LEVEL=1/2/3)
from heftlib import *
import random as _r

LV = int(os.environ.get("LEVEL", "1"))
TIT = "Zerlegen"
R = _r.Random(2)

def gerust(*teile):
    """Zeile aus Text und Kästchen: Zahlen = Kästchenbreite in cm"""
    return " ".join(lz(t) if isinstance(t, float) else str(t) for t in teile)

# ======================================================================= BASIS
def basis():
    cov = teile("47", "40", "7", w=9.0, h=1.6, fs=r"\Huge")
    H = Heft(2, "kze", 1, TIT, "Zahlen in Teile zerlegen:\\\\so wird Rechnen leicht.", cov,
             "Verstehen mit Bild \\enspace·\\enspace Üben mit Bild \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Zerlegen ist das wichtigste Werkzeug beim Rechnen: Teile und Ganzes, Zerlegen der 10, Zehnerübergang, erst Zehner, dann Einer, Stellenwerte und Zerlegen beim Malnehmen. Das Heft folgt dieser Reihenfolge.\par\smallskip
\textbf{Bild.} Das Teile-Ganzes-Bild (oben das Ganze, unten die Teile) bleibt im ganzen Heft gleich. Plättchen, Zehnerstreifen und Zahlenstrahl können dazugelegt werden. Eine 0 als Stellenwert darf geschrieben werden (608 = 600 + 0 + 8) oder wegfallen (608 = 600 + 8).\par\smallskip
\textbf{Zwischenschritte.} Jede Aufgabe hat Kästchen für die Zwischenschritte. Das Ergebniskästchen kommt immer zuletzt.\par\smallskip
\textbf{Hilfsmittel und NTA.} Wendeplättchen, Zehnerstreifen, Hunderterfeld, Stellenwertkarten. Die Seiten können vergrößert kopiert werden.\par\smallskip
\textbf{Häufige Fehler.} Beim Zehnerübergang wird der zweite Teil vergessen (8 + 5 = 10). Beim Zerlegen nach Stellenwerten wird 347 als 3 + 4 + 7 geschrieben.""")
    legende(H, r"""\begin{tabular}{@{}ll@{}}
\textbf{das Ganze} & die ganze Zahl, oben im Bild\\
\textbf{der Teil, die Teile} & die Zahlen unten im Bild\\
\textbf{die Zehnerfreunde} & zwei Zahlen, die zusammen 10 sind\\
\textbf{der Zahlenstrahl} & eine Linie mit Zahlen, auf der du springst\\
\textbf{der Sprung} & ein Bogen von einer Zahl zu einer anderen Zahl\\
\textbf{die Stellentafel} & Tabelle mit H, Z, E\\
\textbf{zerlegen} & eine Zahl in Teile aufteilen\\
\textbf{der Zehner, der Einer} & 10 und 1\\
\textbf{der Stellenwert} & Hunderter, Zehner, Einer\\
\end{tabular}""", "Der QR-Code öffnet das Konzept „Zerlegen“ in den Seifferts Mathe-Werkzeugen. Dort siehst du jeden Schritt als Bild.")

    # --- Stufe 1
    H.kopf(1, "Zahlen zerlegen", "")
    H.add(erklaer(punkte(1, 7, splitc=3, u=0.6, fuenf=False) + r"""\par\medskip 7 Plättchen: \textbf{3} volle und \textbf{4} leere.\par\medskip
Das \textbf{Ganze} ist 7. Die \textbf{Teile} sind 3 und 4.\par\medskip
Ich schreibe: \textbf{7 = 3 + 4}""", teile("7", "3", "4", w=5.5, h=1.2)))
    H.add(merke("Ich zerlege eine Zahl in zwei Teile. Zusammen sind die Teile wieder das Ganze."))
    J1 = [(8, 5), (6, 2), (9, 4), (10, 4)]
    cells = []
    for i, (g, a) in enumerate(J1):
        leer = ("2",) if i % 2 == 0 else ("1",)
        t1, t2 = (a, g - a) if i % 2 == 0 else (g - a, a)
        cells.append(M(A(i, r"Ergänze den fehlenden Teil.\par\smallskip " + teile(str(g), str(t1), str(t2), w=5.0, leer=leer) + r"\par\smallskip %d = %s + %s" % (g, t1 if i % 2 == 0 else lz(1.0), lz(1.0) if i % 2 == 0 else t2))))
        H.sol(A(i, ""), "%d = %d + %d" % (g, t1, t2))
    H.add(jetztdu("Im Bild fehlt ein Teil. Schreibe ihn in das Bild und in die Rechnung.", cells, "5mm"), r"\newpage")
    U1 = [(7, 2), (9, 6), (10, 3), (6, 4), (8, 1), (10, 8)]
    cells = []
    for i, (g, a) in enumerate(U1):
        cells.append(M(A(i, teile(str(g), str(a), "", w=5.0, leer=("2",)) + r"\par\smallskip %d = %d + %s" % (g, a, lz(1.0)))))
        H.sol(A(i, ""), "%d = %d + %d" % (g, a, g - a))
    cells.append(M(A(6, r"Zerlege 6 auf drei Arten.\par\smallskip 6 = %s + %s\par\smallskip 6 = %s + %s\par\smallskip 6 = %s + %s" % ((lz(1.0),) * 6))))
    H.sol(A(6, ""), "z.\\,B. 6 = 1 + 5, 6 = 2 + 4, 6 = 3 + 3")
    cells.append(M(A(7, r"Zerlege 9 auf drei Arten.\par\smallskip 9 = %s + %s\par\smallskip 9 = %s + %s\par\smallskip 9 = %s + %s" % ((lz(1.0),) * 6))))
    H.sol(A(7, ""), "z.\\,B. 9 = 1 + 8, 9 = 4 + 5, 9 = 6 + 3")
    ueben(H, 1, "Zahlen zerlegen", "Schreibe den fehlenden Teil in das Bild und in die Rechnung.", cells, [str(g - a) for g, a in U1])

    # --- Stufe 2
    H.kopf(2, "Die 10 zerlegen", "")
    H.add(erklaer2(r"""Ein Zehnerstreifen hat 10 Plätze.\par 6 sind voll, 4 sind leer.\par\medskip
\textbf{10 = 6 + 4}\par\medskip
6 und 4 sind \textbf{Zehnerfreunde}: Zusammen sind sie 10.""", punkte(1, 10, splitc=6, u=0.8)))
    H.add(merke("Die Zehnerfreunde muss ich auswendig können:\\par 1 + 9, \\enspace 2 + 8, \\enspace 3 + 7, \\enspace 4 + 6, \\enspace 5 + 5."))
    cells = []
    for i, a in enumerate([7, 3, 5, 8]):
        cells.append(M(A(i, punkte(1, 10, splitc=a, u=0.62) + r"\par\medskip 10 = %d + %s" % (a, lz(1.0)))))
        H.sol(A(i, ""), "10 = %d + %d" % (a, 10 - a))
    H.add(jetztdu("Zähle die vollen Plätze. Wie viele sind leer?", cells, "5mm"), r"\newpage")
    U2 = [2, 9, 4, 6, 1, 7, 3, 8]
    cells = []
    for i, a in enumerate(U2):
        if i < 4:
            cells.append(M(A(i, punkte(1, 10, splitc=a, u=0.6) + r"\par\medskip %d + %s = 10" % (a, lz(1.0)))))
        else:
            cells.append(M(A(i, r"10 $-$ %d = %s, \enspace denn %d + %s = 10" % (a, lz(1.0), a, lz(1.0)))))
        H.sol(A(i, ""), ("%d + %d = 10" if i < 4 else "10 − %d = %d") % (a, 10 - a))
    leer10 = punkte(1, 10, splitc=0, u=0.55)
    cells.append(M(A(8, r"Male in jeden Streifen andere Zehnerfreunde. Schreibe sie auf.\par\medskip " + (leer10 + r"\quad 10 = %s + %s\par\medskip " % (lz(1.0), lz(1.0))) * 3), "0.97"))
    H.sol(A(8, ""), "z.\\,B. 10 = 2 + 8, 10 = 6 + 4, 10 = 9 + 1")
    ueben(H, 2, "Die 10 zerlegen", "Finde den Zehnerfreund. Bei e) bis h) steht die Probe dahinter.", cells, [str(10 - a) for a in U2])

    # --- Stufe 3
    H.kopf(3, "Plus über die 10", "")
    H.add(erklaer2(r"""\textbf{8 + 5}\par\medskip
Erst springe ich bis zur 10: \enspace 8 + \textbf{2} = 10.\par
Von der 5 bleiben noch \textbf{3}: \enspace 10 + 3 = 13.\par\medskip
Ich schreibe: \textbf{8 + 5 = 8 + 2 + 3 = 13}""", zstrahl(5, 15, 1, big=5, W=14, jumps=[(8, 10, "+2", True), (10, 13, "+3", True)], labs="all")))
    H.add(merke("Ich zerlege die zweite Zahl so, dass ich genau bis zur 10 komme."))
    J3 = [(7, 5), (9, 4), (6, 7)]
    cells = []
    for i, (a, b) in enumerate(J3):
        r1 = 10 - a; r2 = b - r1
        cells.append(M(A(i, r"%d + %d = %d + %s + %s = %s" % (a, b, a, lz(0.9), lz(0.9), lz(1.1)) + r"\par\smallskip " + zstrahl(5, 20, 1, big=5, W=14, labs="all")), "0.97"))
        H.sol(A(i, ""), "%d + %d = %d + %d + %d = %d" % (a, b, a, r1, r2, a + b))
    H.add(jetztdu("Zeichne die Sprünge ein. Rechne dann.", cells, "4mm", spalten=1), r"\newpage")
    U3 = [(9, 3), (8, 4), (7, 6), (6, 5), (9, 7)]
    cells = []
    for i, (a, b) in enumerate(U3):
        cells.append(M(A(i, r"%d + %d = %d + %s + %s = %s" % (a, b, a, lz(0.9), lz(0.9), lz(1.1)) + r"\par\smallskip " + zstrahl(5, 20, 1, big=5, W=15, labs="all")), "0.97"))
        H.sol(A(i, ""), "%d + %d = %d + %d + %d = %d" % (a, b, a, 10 - a, b - 10 + a, a + b))
    ueben(H, 3, "Plus über die 10", "Zeichne beide Sprünge am Zahlenstrahl ein. Schreibe sie auch in die Rechnung.", cells, [str(a + b) for a, b in U3], spalten=1)

    # --- Stufe 4
    H.kopf(4, "Minus unter die 10", "")
    H.add(erklaer2(r"""\textbf{13 $-$ 5}\par\medskip
Erst springe ich zurück bis zur 10: \enspace 13 $-$ \textbf{3} = 10.\par
Von der 5 bleiben noch \textbf{2}: \enspace 10 $-$ 2 = 8.\par\medskip
Ich schreibe: \textbf{13 $-$ 5 = 13 $-$ 3 $-$ 2 = 8}""", zstrahl(5, 15, 1, big=5, W=14, jumps=[(13, 10, "$-$3", True), (10, 8, "$-$2", True)], labs="all")))
    H.add(merke("Ich zerlege die zweite Zahl so, dass ich genau bis zur 10 zurückkomme."))
    J4 = [(12, 4), (15, 7), (11, 3)]
    cells = []
    for i, (a, b) in enumerate(J4):
        cells.append(M(A(i, r"%d $-$ %d = %d $-$ %s $-$ %s = %s" % (a, b, a, lz(0.9), lz(0.9), lz(1.1)) + r"\par\smallskip " + zstrahl(5, 20, 1, big=5, W=14, labs="all")), "0.97"))
        H.sol(A(i, ""), "%d − %d = %d − %d − %d = %d" % (a, b, a, a - 10, b - a + 10, a - b))
    H.add(jetztdu("Erst bis zur 10, dann den Rest. Zeichne die Sprünge ein.", cells, "4mm", spalten=1), r"\newpage")
    U4 = [(13, 4), (16, 8), (12, 5), (14, 9), (17, 8)]
    cells = []
    for i, (a, b) in enumerate(U4):
        cells.append(M(A(i, r"%d $-$ %d = %d $-$ %s $-$ %s = %s" % (a, b, a, lz(0.9), lz(0.9), lz(1.1)) + r"\par\smallskip " + zstrahl(5, 20, 1, big=5, W=15, labs="all")), "0.97"))
        H.sol(A(i, ""), "%d − %d = %d − %d − %d = %d" % (a, b, a, a - 10, b - a + 10, a - b))
    ueben(H, 4, "Minus unter die 10", "Zeichne beide Sprünge am Zahlenstrahl ein. Schreibe sie auch in die Rechnung.", cells, [str(a - b) for a, b in U4], spalten=1)

    # --- Stufe 5
    H.kopf(5, "Erst Zehner, dann Einer", "")
    H.add(erklaer2(r"""\textbf{34 + 25}\par\medskip
Ich zerlege 25 in \textbf{20} und \textbf{5}.\par
Erst die Zehner: \enspace 34 + 20 = 54.\par
Dann die Einer: \enspace 54 + 5 = 59.\par\medskip
\textbf{34 + 25 = 34 + 20 + 5 = 59}""", zstrahl(30, 60, 1, big=10, W=14, jumps=[(34, 54, "+20", True), (54, 59, "+5", True)], marks=[(34, "34")])))
    H.add(merke("Die zweite Zahl zerlege ich in Zehner und Einer. Erst rechne ich die Zehner, dann die Einer."))
    J5 = [(23, 45, "+"), (52, 36, "+"), (68, 25, "−"), (47, 32, "−")]
    def z5(a, b, op):
        z, e = b // 10 * 10, b % 10
        if op == "+": return "%d + %d = %d + %d + %d = %d + %d = %d" % (a, b, a, z, e, a + z, e, a + b)
        return "%d − %d = %d − %d − %d = %d − %d = %d" % (a, b, a, z, e, a - z, e, a - b)
    cells = []
    for i, (a, b, op) in enumerate(J5):
        o = "+" if op == "+" else "$-$"
        cells.append(M(A(i, r"%d %s %d = %d %s %s %s %s\par\smallskip\hspace*{1.2cm}= %s %s %s = %s" % (a, o, b, a, o, lz(0.9), o, lz(0.9), lz(0.9), o, lz(0.9), lz(1.0)))))
        H.sol(A(i, ""), z5(a, b, op))
    H.add(jetztdu("Schreibe die Zehner und die Einer einzeln.", cells, "6mm"), r"\newpage")
    U5 = [(26, 43, "+"), (51, 38, "+"), (32, 45, "+"), (79, 34, "−"), (68, 27, "−")]
    cells = []
    for i, (a, b, op) in enumerate(U5):
        o = "+" if op == "+" else "$-$"
        lo = min(a, a + b if op == "+" else a - b) // 10 * 10; hi = lo + 60
        cells.append(M(A(i, r"%d %s %d = %d %s %s %s %s = %s %s %s = %s" % (a, o, b, a, o, lz(0.9), o, lz(0.9), lz(0.9), o, lz(0.9), lz(1.0)) + r"\par\smallskip " + zstrahl(lo, hi, 1, big=10, W=15)), "0.97"))
        H.sol(A(i, ""), z5(a, b, op))
    ueben(H, 5, "Erst Zehner, dann Einer", "Zwei Schritte: erst die Zehner, dann die Einer. Zeichne die Sprünge am Zahlenstrahl.", cells, [str(a + b if op == "+" else a - b) for a, b, op in U5], spalten=1)

    # --- Stufe 6
    H.kopf(6, "Nach Stellenwerten zerlegen", "")
    H.add(erklaer(r"""\textbf{347} sind 3 Hunderter, 4 Zehner und 7 Einer.\par\medskip
\textbf{347 = 300 + 40 + 7}\par\medskip
Nicht 3 + 4 + 7! Die 3 steht für 300.""", buendel(3, 4, 7, u=0.16), lw="0.44"))
    H.add(merke("Jede Ziffer hat einen Stellenwert. Ich schreibe, was sie wirklich wert ist."))
    J6 = [(2, 5, 3), (4, 0, 6), (1, 7, 2)]
    cells = []
    for i, (h, z, e) in enumerate(J6):
        cells.append(M(A(i, buendel(h, z, e, u=0.12) + r"\par\smallskip %s = %s + %s + %s" % (lz(1.2), lz(1.2), lz(1.0), lz(0.8))), "0.97"))
        H.sol(A(i, ""), "%d = %d + %d + %d" % (100 * h + 10 * z + e, 100 * h, 10 * z, e))
    H.add(jetztdu("Welche Zahl ist das? Zerlege sie.", cells, "4mm", spalten=1), r"\newpage")
    U6 = [583, 207, 960, 418, 75, 999]
    cells = []
    for i, n in enumerate(U6):
        if n >= 100:
            cells.append(M(A(i, stelltafel(["H", "Z", "E"], [[" ", " ", " "]], w=1.0) + r"\par\smallskip %d = %s + %s + %s" % (n, lz(1.5), lz(1.3), lz(0.9)))))
            H.sol(A(i, ""), "%d = %d + %d + %d" % (n, n // 100 * 100, n // 10 % 10 * 10, n % 10))
        else:
            cells.append(M(A(i, stelltafel(["Z", "E"], [[" ", " "]], w=1.0) + r"\par\smallskip %d = %s + %s" % (n, lz(1.0), lz(0.8)))))
            H.sol(A(i, ""), "%d = %d + %d" % (n, n // 10 * 10, n % 10))
    U6b = [(600, 30, 5), (400, 0, 9), (800, 70, 0), (200, 50, 1)]
    for j, (h, z, e) in enumerate(U6b):
        cells.append(M(A(6 + j, r"%d + %d + %d = %s" % (h, z, e, lz(1.3)))))
        H.sol(A(6 + j, ""), "%d" % (h + z + e))
    ueben(H, 6, "Nach Stellenwerten zerlegen", "Trage die Ziffern in die Stellentafel ein. Zerlege dann. Auch eine 0 ist eine Stelle.", cells, [str(h + z + e) for h, z, e in U6b])

    # --- Stufe 7
    H.kopf(7, "Zerlegen beim Malnehmen", "")
    H.add(erklaer(r"""\textbf{7 \mal 6} sind 7 Reihen mit je 6 Punkten.\par\medskip
Ich zerlege in 5 Reihen und 2 Reihen:\par
5 \mal 6 = 30 \enspace und \enspace 2 \mal 6 = 12.\par\medskip
\textbf{7 \mal 6 = 5 \mal 6 + 2 \mal 6 = 30 + 12 = 42}""", punkte(7, 6, split=5, u=0.36), lw="0.6"))
    H.add(merke("Schwere Malaufgaben zerlege ich in eine leichte Aufgabe mit 5 oder 10 und den Rest."))
    J7 = [(6, 7), (8, 4), (7, 8)]
    cells = []
    for i, (a, b) in enumerate(J7):
        cells.append(M(A(i, r"%d \mal %d = 5 \mal %d + %s \mal %d\par\smallskip\hspace*{1.1cm}= %s + %s = %s" % (a, b, b, lz(0.8), b, lz(1.0), lz(1.0), lz(1.1)))))
        H.sol(A(i, ""), "%d · %d = 5 · %d + %d · %d = %d + %d = %d" % (a, b, b, a - 5, b, 5 * b, (a - 5) * b, a * b))
    cells.append(M(A(3, r"4 \mal 23 = 4 \mal 20 + 4 \mal 3\par\smallskip\hspace*{1.1cm}= %s + %s = %s" % (lz(1.0), lz(1.0), lz(1.1)))))
    H.sol(A(3, ""), "4 · 23 = 4 · 20 + 4 · 3 = 80 + 12 = 92")
    H.add(jetztdu("Zerlege in zwei leichte Aufgaben.", cells, "6mm"), r"\newpage")
    U7 = [(6, 8), (7, 7), (9, 6), (8, 7)]
    cells = []
    for i, (a, b) in enumerate(U7):
        cells.append(M(A(i, punkte(a, b, split=5, u=0.3) + r"\par\smallskip %d \mal %d = 5 \mal %d + %s \mal %d\par\smallskip\hspace*{1.1cm}= %s + %s = %s" % (a, b, b, lz(0.8), b, lz(1.0), lz(1.0), lz(1.1)))))
        H.sol(A(i, ""), "%d · %d = 5 · %d + %d · %d = %d + %d = %d" % (a, b, b, a - 5, b, 5 * b, (a - 5) * b, a * b))
    U7b = [(3, 24), (4, 47)]
    for j, (a, b) in enumerate(U7b):
        z, e = b // 10 * 10, b % 10
        cells.append(M(A(4 + j, r"%d \mal %d = %d \mal %d + %d \mal %d\par\smallskip\hspace*{1.1cm}= %s + %s = %s" % (a, b, a, z, a, e, lz(1.0), lz(1.0), lz(1.1)))))
        H.sol(A(4 + j, ""), "%d · %d = %d · %d + %d · %d = %d + %d = %d" % (a, b, a, z, a, e, a * z, a * e, a * b))
    ueben(H, 7, "Zerlegen beim Malnehmen", "Schreibe die fehlende Zahl. Rechne beide Teile aus. Rechne sie zusammen.", cells, [str(a * b) for a, b in U7 + U7b])

    selbstcheck(H, [
        ("Zahlen bis 10 zerlegen.", r"9 = 4 + %s" % lz(1.0), "9 = 4 + 5"),
        ("die Zehnerfreunde auswendig.", r"3 + %s = 10" % lz(1.0), "3 + 7 = 10"),
        ("plus über die 10 rechnen.", r"7 + 8\newline = 7 + %s + %s = %s" % (lz(0.8), lz(0.8), lz(0.9)), "7 + 8 = 7 + 3 + 5 = 15"),
        ("minus unter die 10 rechnen.", r"15 $-$ 7\newline = 15 $-$ %s $-$ %s = %s" % (lz(0.8), lz(0.8), lz(0.9)), "15 − 7 = 15 − 5 − 2 = 8"),
        ("erst Zehner, dann Einer rechnen.", r"46 + 37 = 46 + %s + %s\par = %s + %s = %s" % (lz(0.9), lz(0.8), lz(0.9), lz(0.7), lz(0.9)), "46 + 37 = 46 + 30 + 7 = 76 + 7 = 83"),
        ("nach Stellenwerten zerlegen.", r"608 = %s + %s + %s" % (lz(1.0), lz(0.8), lz(0.8)), "608 = 600 + 0 + 8"),
        ("beim Malnehmen zerlegen.", r"6 \mal 7 = 5 \mal 7 + %s \mal 7\par = %s + %s = %s" % (lz(0.8), lz(0.8), lz(0.7), lz(0.9)), "6 · 7 = 5 · 7 + 1 · 7 = 35 + 7 = 42")])
    H.finish()


# ======================================================================= STANDARD
def standard():
    cov = teile("7 \\mal 48", "7 \\mal 40", "7 \\mal 8", w=7.0)
    H = Heft(2, "kze", 2, TIT, "Zerlegen ohne Bild:\\\\halbschriftlich rechnen mit Brücken zum Fachunterricht.", cov,
             "Trainieren ohne Bild \\enspace·\\enspace Brücken zum Fachunterricht \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Die Kinder kennen das Zerlegen mit Bild. Hier trainieren sie halbschriftliches Rechnen ohne Bild. Die Zwischenschritte werden zuerst in einem Gerüst vorgegeben und dann schrittweise ausgeblendet.\par\smallskip
\textbf{Brücken.} Drei Seiten verbinden das Zerlegen mit dem Fachunterricht: schriftliche Addition, Primfaktorzerlegung und Ausmultiplizieren von Termen.\par\smallskip
\textbf{Zwischenschritte.} Auch ohne Gerüst wird jeder Schritt in eine eigene Zeile geschrieben. Ergebnisse ohne Rechenweg zählen nicht als gelöst.\par\smallskip
\textbf{Halbschriftlich, nicht schriftlich.} In den Trainings steht noch kein Normalverfahren. Das kommt erst in Brücke A.""")
    H.kopf("", "Kurz und bündig: Zerlegen", "", art="Vorweg")
    H.add(erklaer(r"""\textbf{Zehnerübergang:} \enspace 47 + 8 = 47 + 3 + 5 = 55\par\smallskip
\textbf{Stellenwerte:} \enspace 438 + 247 = 438 + 200 + 40 + 7\par\smallskip
\textbf{Malnehmen:} \enspace 7 \mal 48 = 7 \mal 40 + 7 \mal 8 = 280 + 56 = 336\par\smallskip
\textbf{Teilen:} \enspace 96 : 4 = 80 : 4 + 16 : 4 = 20 + 4 = 24\par\smallskip
\textbf{Terme:} \enspace 7 \mal (x + 3) = 7x + 21"""))
    H.add(merke("Ich zerlege eine Zahl so, dass die Teile leicht zu rechnen sind. Jeden Teil schreibe ich auf."))
    H.add(qr_box("Der QR-Code öffnet das Konzept „Zerlegen“ in den Seifferts Mathe-Werkzeugen."), r"\newpage")

    # T1 Zehnerübergang bis 100
    H.kopf(1, "Über den Zehner und zurück", "Erst bis zum vollen Zehner, dann der Rest.")
    T1 = [(47, 8, "+"), (68, 5, "+"), (29, 7, "+"), (76, 9, "+"), (53, 6, "−"), (82, 7, "−"), (41, 5, "−"), (95, 8, "−")]
    cells = []
    for i, (a, b, op) in enumerate(T1):
        if op == "+": r1 = (10 - a % 10) % 10; s = "%d + %d = %d + %d + %d = %d" % (a, b, a, r1, b - r1, a + b)
        else: r1 = a % 10; s = "%d − %d = %d − %d − %d = %d" % (a, b, a, r1, b - r1, a - b)
        o = "+" if op == "+" else "$-$"
        cells.append(M(A(i, r"%d %s %d = %d %s %s %s %s = %s" % (a, o, b, a, o, lz(0.8), o, lz(0.8), lz(1.0)) if i < 4 else
                         r"%d %s %d = \linie" % (a, o, b))))
        H.sol(A(i, ""), s)
    H.add(r"\aufg{1}Schreibe die Zerlegung auf. Ab e) ohne Kästchen.\par\medskip" + zellen(cells, "7mm"))
    H.add(r"\par\vspace{8mm}\aufg{2}Finde den Fehler und verbessere: \enspace 56 + 7 = 56 + 4 + 3 = 60 \quad und \quad 72 $-$ 5 = 72 $-$ 2 $-$ 3 = 66" + antwort(2) + r"\newpage")
    H.sol("2)", "56 + 7 = 56 + 4 + 3 = 63 (die 3 wurde vergessen); 72 − 5 = 72 − 2 − 3 = 67 (70 − 3 = 67, nicht 66)")

    # T2 Addieren nach Stellenwerten
    H.kopf(2, "Addieren nach Stellenwerten", "Ich zerlege die zweite Zahl: erst Hunderter, dann Zehner, dann Einer.")
    T2 = [(438, 247), (365, 128), (509, 386), (274, 359)]
    cells = []
    for i, (a, b) in enumerate(T2):
        h, z, e = b // 100 * 100, b // 10 % 10 * 10, b % 10
        cells.append(M(A(i, r"\textbf{%d + %d}\par\smallskip %d + %d = %s\par\smallskip %s + %d = %s\par\smallskip %s + %d = %s" % (a, b, a, h, lz(1.2), lz(1.2), z, lz(1.2), lz(1.2), e, lz(1.2)))))
        H.sol(A(i, ""), "%d + %d = %d; %d + %d = %d; %d + %d = %d" % (a, h, a + h, a + h, z, a + h + z, a + h + z, e, a + b))
    H.add(r"\aufg{1}Rechne mit dem Gerüst.\par\medskip" + zellen(cells, "7mm"))
    T2b = [(456, 238), (617, 275), (348, 467), (195, 406)]
    cells = []
    for j, (a, b) in enumerate(T2b):
        cells.append(M(A(j, r"\textbf{%d + %d}\par\smallskip " % (a, b) + kfeld(2.0, 7.0))))
        h, z, e = b // 100 * 100, b // 10 % 10 * 10, b % 10
        H.sol(A(j, ""), "%d + %d = %d; + %d = %d; + %d = %d" % (a, h, a + h, z, a + h + z, e, a + b))
    H.add(r"\par\vspace{6mm}\aufg{2}Jetzt ohne Gerüst. Schreibe jeden Schritt in eine eigene Zeile.\par\medskip" + zellen(cells, "5mm"))
    H.add(kontrolle([str(a + b) for a, b in T2 + T2b], 2), r"\newpage")

    # T3 Subtrahieren
    H.kopf(3, "Subtrahieren nach Stellenwerten", "Ich zerlege die zweite Zahl. Ich ziehe Schritt für Schritt ab.")
    T3 = [(685, 243), (734, 418), (902, 357), (560, 285)]
    cells = []
    for i, (a, b) in enumerate(T3):
        h, z, e = b // 100 * 100, b // 10 % 10 * 10, b % 10
        cells.append(M(A(i, r"\textbf{%d $-$ %d}\par\smallskip %d $-$ %d = %s\par\smallskip %s $-$ %d = %s\par\smallskip %s $-$ %d = %s" % (a, b, a, h, lz(1.2), lz(1.2), z, lz(1.2), lz(1.2), e, lz(1.2)))))
        H.sol(A(i, ""), "%d − %d = %d; %d − %d = %d; %d − %d = %d" % (a, h, a - h, a - h, z, a - h - z, a - h - z, e, a - b))
    H.add(r"\aufg{1}Rechne mit dem Gerüst.\par\medskip" + zellen(cells, "7mm"))
    T3b = [(847, 326), (613, 248), (700, 365), (925, 487)]
    cells = []
    for j, (a, b) in enumerate(T3b):
        cells.append(M(A(j, r"\textbf{%d $-$ %d}\par\smallskip " % (a, b) + kfeld(2.0, 7.0))))
        h, z, e = b // 100 * 100, b // 10 % 10 * 10, b % 10
        H.sol(A(j, ""), "%d − %d = %d; − %d = %d; − %d = %d" % (a, h, a - h, z, a - h - z, e, a - b))
    H.add(r"\par\vspace{6mm}\aufg{2}Jetzt ohne Gerüst. Schreibe jeden Schritt in eine eigene Zeile.\par\medskip" + zellen(cells, "5mm"))
    H.add(kontrolle([str(a - b) for a, b in T3 + T3b], 3), r"\newpage")

    # T4 Stellenwerte und Kommazahlen
    H.kopf(4, "Große Zahlen und Kommazahlen zerlegen", "Jede Ziffer bekommt ihren Stellenwert. Nach dem Komma: Zehntel, Hundertstel, Tausendstel.")
    T4 = ["4\\,307", "25\\,060", "3,47", "12,05", "0,608"]
    S4 = ["4000 + 300 + 7", "20 000 + 5000 + 60", "3 + 0,4 + 0,07", "10 + 2 + 0,05", "0,6 + 0,008"]
    cells = []
    for i, t in enumerate(T4):
        cells.append(M(A(i, r"%s = \linie" % t), "0.97"))
        H.sol(A(i, ""), S4[i])
    H.add(r"\aufg{1}Zerlege nach Stellenwerten.\par\medskip" + zellen(cells, "6mm", 1))
    T4b = [("5000 + 300 + 20 + 8", "5328"), ("70\\,000 + 400 + 9", "70\\,409"), ("6 + 0,3 + 0,05", "6,35"), ("20 + 0,7 + 0,004", "20,704")]
    cells = []
    for j, (t, r) in enumerate(T4b):
        cells.append(M(A(j, r"%s = %s" % (t, lz(2.0)))))
        H.sol(A(j, ""), r.replace("\\,", " "))
    H.add(r"\par\vspace{6mm}\aufg{2}Setze zusammen.\par\medskip" + zellen(cells, "6mm"))
    H.add(r"\par\vspace{6mm}\aufg{3}Warum ist 3,47 nicht 3 + 4 + 7? Erkläre mit den Stellenwerten." + antwort(2) + r"\newpage")
    H.sol("3)", "Die 4 steht für 4 Zehntel (0,4), die 7 für 7 Hundertstel (0,07). 3 + 4 + 7 = 14 wäre viel zu groß.")

    # T5 Malnehmen
    H.kopf(5, "Malnehmen durch Zerlegen", "Ich zerlege die große Zahl nach Stellenwerten. Ich nehme jeden Teil mal.")
    T5 = [(7, 48), (6, 85), (8, 37), (4, 76)]
    cells = []
    for i, (a, b) in enumerate(T5):
        z, e = b // 10 * 10, b % 10
        cells.append(M(A(i, r"\textbf{%d \mal %d}\par\smallskip %d \mal %d = %s\par\smallskip %d \mal %d = %s\par\smallskip zusammen: %s + %s = %s" % (a, b, a, z, lz(1.2), a, e, lz(1.0), lz(1.2), lz(1.0), lz(1.2)))))
        H.sol(A(i, ""), "%d · %d = %d; %d · %d = %d; %d + %d = %d" % (a, z, a * z, a, e, a * e, a * z, a * e, a * b))
    H.add(r"\aufg{1}Rechne mit dem Gerüst.\par\medskip" + zellen(cells, "7mm"))
    T5b = [(3, 254), (6, 318), (9, 47), (5, 463)]
    cells = []
    for j, (a, b) in enumerate(T5b):
        cells.append(M(A(j, r"\textbf{%d \mal %d}\par\smallskip " % (a, b) + kfeld(2.5, 7.0))))
        parts = [b // 100 * 100, b // 10 % 10 * 10, b % 10]; parts = [p for p in parts if p]
        H.sol(A(j, ""), "; ".join("%d · %d = %d" % (a, p, a * p) for p in parts) + "; zusammen %d" % (a * b))
    H.add(r"\par\vspace{6mm}\aufg{2}Jetzt ohne Gerüst. Schreibe jeden Schritt in eine eigene Zeile.\par\medskip" + zellen(cells, "5mm"))
    H.add(kontrolle([str(a * b) for a, b in T5 + T5b], 5), r"\newpage")

    # T6 Teilen
    H.kopf(6, "Teilen durch Zerlegen", "Ich zerlege die erste Zahl in Teile, die sich leicht teilen lassen.")
    T6 = [(96, 4, 80), (78, 3, 60), (91, 7, 70), (144, 6, 120), (138, 3, 120), (256, 8, 240)]
    cells = []
    for i, (a, m, p) in enumerate(T6):
        if i < 3:
            cells.append(M(A(i, r"%d : %d = %d : %d + %s : %d\par\smallskip\hspace*{1.1cm}= %s + %s = %s" % (a, m, p, m, lz(1.0), m, lz(1.0), lz(0.9), lz(1.0)))))
        else:
            cells.append(M(A(i, r"%d : %d = \linie\par\smallskip\linie" % (a, m))))
        H.sol(A(i, ""), "%d : %d = %d : %d + %d : %d = %d + %d = %d" % (a, m, p, m, a - p, m, p // m, (a - p) // m, a // m))
    H.add(r"\aufg{1}Zerlege in leichte Teile (zum Beispiel 80, 60, 120, 240 aus dem Zehner-Einmaleins).\par\medskip" + zellen(cells, "8mm"))
    H.add(r"\par\vspace{8mm}\aufg{2}Tom und Lea rechnen 84 : 4.\par Tom: \enspace 80 : 4 + 4 : 4 = 20 + 1 = 21\par Lea: \enspace 40 : 4 + 44 : 4 = 10 + 11 = 21\par Beide sind richtig. Welcher Weg ist leichter? Warum?" + antwort(2))
    H.sol("2)", "Beide richtig. Toms Weg ist leichter: 80 : 4 ist leicht, weil 8 : 4 = 2; und 4 : 4 = 1.")
    H.add(kontrolle([str(a // m) for a, m, p in T6], 6), r"\newpage")

    # Brücke A
    H.kopf("A", "Schriftlich addieren", "Das Normalverfahren ist Zerlegen nach Stellenwerten, nur kürzer aufgeschrieben.", art="Brücke")
    H.add(erklaer(r"""\textbf{438 + 247}\par\smallskip
Zerlegt: \enspace (400 + 200) + (30 + 40) + (8 + 7) = 600 + 70 + 15 = 685\par\smallskip
Schriftlich: Ich rechne Stelle für Stelle, \textbf{beginnend bei den Einern}. 8 + 7 = 15: Ich schreibe 5 und merke 1 Zehner (Übertrag).""",
        stelltafel(["", "H", "Z", "E"], [["", "4", "3", "8"], ["+", "2", "4", "7"], ["", "", "\\small 1", ""], ["", "6", "8", "5"]], w=1.0), lw="0.6"))
    TA = [(357, 426), (582, 239), (468, 375), (709, 196)]
    cells = []
    for i, (a, b) in enumerate(TA):
        cells.append(M(A(i, r"\textbf{%d + %d}\par\smallskip Zerlegt: \linie\par\smallskip Schriftlich:\par " % (a, b) + stelltafel(["", "H", "Z", "E"], [[" "] * 4, ["+", " ", " ", " "], [" "] * 4, [" "] * 4], w=1.0))))
        H.sol(A(i, ""), "zerlegt: %d + %d + %d = %d; schriftlich: %d + %d = %d; beide Wege ergeben dasselbe" % ((a // 100 + b // 100) * 100, (a // 10 % 10 + b // 10 % 10) * 10, a % 10 + b % 10, a + b, a, b, a + b))
    H.add(r"\aufg{1}Rechne zerlegt und schriftlich. Vergleiche.\par\medskip" + zellen(cells, "6mm") + r"\newpage")

    # Brücke B
    H.kopf("B", "Primfaktoren", "Eine Zahl wird so lange zerlegt, bis nur noch Primzahlen übrig sind. Hier zerlegen wir mit Mal, nicht mit Plus.", art="Brücke")
    H.add(erklaer(r"""\textbf{60 = 6 \mal 10 = 2 \mal 3 \mal 2 \mal 5}\par\smallskip
Geordnet: \enspace 60 = 2 \mal 2 \mal 3 \mal 5\par\smallskip
2, 3 und 5 sind Primzahlen: Sie haben genau zwei Teiler, 1 und sich selbst. Mit Hochzahl: 60 = 2\textsuperscript{2} \mal 3 \mal 5.""",
        pic(r"""\begin{tikzpicture}[font=\sffamily\bfseries,level distance=11mm,level 1/.style={sibling distance=28mm},level 2/.style={sibling distance=13mm},every node/.style={draw,circle,minimum size=8mm,line width=0.8pt}]
\node {60} child {node {6} child {node {2}} child {node {3}}} child {node {10} child {node {2}} child {node {5}}};
\end{tikzpicture}"""), lw="0.55"))
    TB = [36, 48, 90, 84, 126, 100]
    def pf(n):
        out, d = [], 2
        while n > 1:
            while n % d == 0: out.append(d); n //= d
            d += 1
        return out
    cells = []
    for i, n in enumerate(TB):
        cells.append(M(A(i, r"%d = \linie\par\smallskip " % n + kfeld(3.5, 7.5))))
        H.sol(A(i, ""), "%d = %s" % (n, " · ".join(map(str, pf(n)))))
    H.add(r"\aufg{1}Zerlege in Primfaktoren. Zeichne den Baum ins Rechenfeld.\par\medskip" + zellen(cells, "5mm") + r"\newpage")

    # Brücke C
    H.kopf("C", "Zerlegen bei Termen", "Wie bei 7 \\mal 48 = 7 \\mal 40 + 7 \\mal 8: Jeder Teil in der Klammer wird malgenommen.", art="Brücke")
    H.add(erklaer(r"""\textbf{7 \mal (x + 3) = 7 \mal x + 7 \mal 3 = 7x + 21}\par\smallskip
Das nennt man \textbf{Ausmultiplizieren} (Distributivgesetz). Am Rechteck: Höhe 7, Breite x + 3.""",
        rect([{"lab": "7", "h": 1}], [{"lab": "x", "w": 3, "cells": ["7x"]}, {"lab": "3", "w": 1.4, "cells": ["21"]}], W=5.5, H=1.6, minw=1.2), lw="0.55"))
    TC = [("5", "x + 4", "5x + 20"), ("3", "a + 9", "3a + 27"), ("6", "2x + 5", "12x + 30"), ("4", "x $-$ 3", "4x − 12"), ("x", "x + 2", "x² + 2x"), ("2x", "3 + y", "6x + 2xy")]
    cells = []
    for i, (f, k, r) in enumerate(TC):
        cells.append(M(A(i, r"%s \mal (%s) = %s \mal %s %s %s \mal %s\par\smallskip\hspace*{1.4cm}= \linie" % (f, k, f, lz(0.9), "+" if "+" in k else "$-$", f, lz(0.9)))))
        H.sol(A(i, ""), "%s · (%s) = %s" % (f, k.replace("$-$", "−"), r))
    H.add(r"\aufg{1}Multipliziere aus. Schreibe den Zwischenschritt.\par\medskip" + zellen(cells, "7mm"))
    H.add(r"\par\vspace{6mm}\aufg{2}Rückwärts: Klammere aus. Suche die Zahl, die in beiden Teilen steckt.\par\medskip " + zellen([M(A(0, r"6x + 18 = %s \mal (x + %s)\par\smallskip " % (lz(0.8), lz(0.8)) + kfeld(1.0, 7.0))), M(A(1, r"10a + 15 = 5 \mal (%s + %s)\par\smallskip " % (lz(1.0), lz(0.8)) + kfeld(1.0, 7.0)))], "5mm"))
    H.sol("2a)", "6 · (x + 3)"); H.sol("2b)", "5 · (2a + 3)")
    H.add(r"\newpage")
    H.finish()


# ======================================================================= PLUS
def plus():
    cov = pic(r"""\begin{tikzpicture}[font=\sffamily\bfseries\Large]
\foreach \r/\xs/\vals in {0/0/{15}, 1/-0.9/{7,8}, 2/-1.8/{4,5,6}} {
  \foreach \v [count=\i] in \vals { \draw[line width=1pt] (\xs+\i*1.8-1.8,-\r*1.1) rectangle ++(1.7,1); \node at (\xs+\i*1.8-0.95,-\r*1.1+0.5) {\v}; } }
\end{tikzpicture}""")
    H = Heft(2, "kze", 3, TIT, "Zerlegen erforschen:\\\\Muster finden, begründen, verallgemeinern.", cov,
             "Begründen \\enspace·\\enspace Knobeln \\enspace·\\enspace Verallgemeinern \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Für Kinder, die sicher zerlegen. Sie zählen Zerlegungen systematisch, vergleichen Rechenwege, knobeln an Zahlenmauern und Summen, nutzen Primfaktoren und begründen Rechentricks mit Termen.\par\smallskip
\textbf{Zwischenschritte.} Auch bei Knobelaufgaben wird der Weg aufgeschrieben: Tabelle, Liste oder Skizze. Begründungen enthalten ein \enquote{weil}.\par\smallskip
\textbf{Einsatz.} Drehtür, Forderstunde, Lerntheke, Expertenkinder. Bei offenen Aufgaben stehen im Lösungsteil Beispiele.""")
    # F1
    H.kopf(1, "Wie viele Zerlegungen gibt es?", "Arbeite systematisch: Fange klein an und lasse nichts aus.")
    H.add(r"\aufg{1}Schreibe alle Zerlegungen von 10 in zwei Teile auf (10 = 0 + 10 zählt mit, 3 + 7 und 7 + 3 zählen getrennt). Wie viele sind es?\par\smallskip" + kfeld(3.0) + antwort(1) + r"\par\vspace{4mm}")
    H.sol("1)", "0 + 10, 1 + 9, …, 10 + 0: 11 Zerlegungen")
    H.add(r"\aufg{2}Wie viele Zerlegungen hat 20? Und 100? Finde eine Regel und begründe sie." + antwort(2) + r"\par\vspace{4mm}")
    H.sol("2)", "20 hat 21, 100 hat 101. Regel: Zahl + 1, weil der erste Teil 0, 1, 2, … bis zur Zahl selbst sein kann.")
    H.add(r"\aufg{3}Jetzt zählen 3 + 7 und 7 + 3 nur einmal, und 0 ist verboten. Wie viele Zerlegungen haben 10 und 11? Was ist bei geraden und ungeraden Zahlen anders?\par\smallskip" + kfeld(3.0) + antwort(2) + r"\par\vspace{4mm}")
    H.sol("3)", "10: 1+9, 2+8, 3+7, 4+6, 5+5 = 5 Zerlegungen. 11: 1+10 … 5+6 = 5 Zerlegungen. Gerade Zahl n: n : 2 (mit dem Paar halb + halb), ungerade: (n − 1) : 2.")
    H.add(r"\aufg{4}Zerlege 10 in \textbf{drei} Teile ohne 0, Reihenfolge egal. Finde alle.\par\smallskip" + kfeld(2.5) + r"\newpage")
    H.sol("4)", "1+1+8, 1+2+7, 1+3+6, 1+4+5, 2+2+6, 2+3+5, 2+4+4, 3+3+4: 8 Zerlegungen")
    # F2
    H.kopf(2, "Wege vergleichen", "Es gibt viele richtige Zerlegungen. Welche ist geschickt?")
    H.add(r"""\aufg{1}Drei Kinder rechnen 47 + 38.\par\smallskip
\begin{tabular}{@{}lll@{}}
Ali: 47 + 30 + 8 = 77 + 8 = 85 & Bea: 47 + 40 $-$ 2 = 85 & Can: 45 + 2 + 38 = 45 + 40 = 85\\
\end{tabular}\par\smallskip
Erkläre jeden Weg in einem Satz. Welcher gefällt dir? Warum?""" + antwort(3) + r"\par\vspace{4mm}")
    H.sol("1)", "Ali: erst Zehner, dann Einer. Bea: 38 = 40 − 2, also 40 dazu und 2 weg. Can: 47 = 45 + 2, und 2 + 38 = 40. Jeder Weg ist richtig; geschickt ist, was zu den Zahlen passt.")
    TF2 = [("199 + 246", "200 + 246 − 1 = 445"), ("398 + 405", "400 + 405 − 2 = 803"), ("25 \\mal 36", "25 · 4 · 9 = 100 · 9 = 900"), ("19 \\mal 15", "20 · 15 − 15 = 285"), ("1000 $-$ 637", "999 − 637 + 1 = 363"), ("8 \\mal 125", "8 · 100 + 8 · 25 = 800 + 200 = 1000")]
    cells = []
    for i, (t, s) in enumerate(TF2):
        cells.append(M(A(i, r"\textbf{%s}\par\smallskip " % t + kfeld(1.5, 7.0))))
        H.sol(A(i, "%s" % t.replace("$-$", "−").replace("\\mal", "·")), "= " + s)
    H.add(r"\aufg{2}Rechne geschickt mit einer Zerlegung. Schreibe den Weg auf.\par\medskip" + zellen(cells, "5mm") + r"\newpage")
    # F3 Zahlenmauern
    H.kopf(3, "Zahlenmauern", "In einer Zahlenmauer ist jeder Stein die Summe der beiden Steine darunter.")
    def mauer(rows):
        t = [r"\begin{tikzpicture}[font=\sffamily\bfseries\large]"]
        n = len(rows[-1])
        for r, vals in enumerate(rows):
            k = len(vals); x0 = (n - k) * 0.75
            for i, v in enumerate(vals):
                t.append(r"\draw[line width=0.9pt] (%.2f,%.2f) rectangle ++(1.5,0.8); \node at (%.2f,%.2f) {%s};" % (x0 + i * 1.5, (n - 1 - r) * 0.8, x0 + i * 1.5 + 0.75, (n - 1 - r) * 0.8 + 0.4, v))
        t.append(r"\end{tikzpicture}")
        return pic("\n".join(t))
    M3 = [[["", ], ["", ""], ["4", "7", "2"]], [["30"], ["", ""], ["5", "", "8"]], [["50"], ["", "26"], ["", "", "9"]], [["40"], ["", ""], ["", "", ""], ["1", "2", "3", "4"]]]
    # Lösungen rechnerisch
    def mauer_sol(base):
        rows = [base]
        while len(rows[-1]) > 1: rows.append([rows[-1][i] + rows[-1][i + 1] for i in range(len(rows[-1]) - 1)])
        names = ["oben", "Mitte", "darunter", "unten"] if len(rows) == 4 else ["oben", "Mitte", "unten"]
        return "; ".join("%s %s" % (n, ", ".join(map(str, r))) for n, r in zip(names, reversed(rows)))
    # b) unten 5, ?, 8, oben 30: 5+2u+8 = 30 → u = 8.5 nicht ganzzahlig → oben 31
    M3[1][0] = ["31"]
    cells = [M(A(0, mauer(M3[0]))), M(A(1, mauer(M3[1]))), M(A(2, mauer(M3[2]))), M(A(3, r"Ergänze die Zahlenmauer.\par " + mauer(M3[3])))]
    H.sol("a)", mauer_sol([4, 7, 2])); H.sol("b)", mauer_sol([5, 9, 8]) + " (unten Mitte 9, weil 5 + 2 · □ + 8 = 31)")
    H.sol("c)", mauer_sol([7, 17, 9]) + " (26 = □ + 9, also 17; dann 50 − 26 = 24 = □ + 17, also 7)")
    H.sol("d)", mauer_sol([1, 2, 3, 4]) + "; oben 20, nicht 40: 40 ist falsch vorgegeben, darum oben neu rechnen")
    M3[3][0] = [""]
    cells[3] = M(A(3, r"Ergänze die Zahlenmauer.\par " + mauer(M3[3])))
    H.L["Forschen 3"][-1] = (H.lab, "d)", mauer_sol([1, 2, 3, 4]))
    H.add(r"\aufg{1}Ergänze die Zahlenmauern.\par\medskip" + zellen(cells, "6mm"))
    H.add(r"\par\vspace{6mm}\aufg{2}In einer Mauer mit drei Steinen unten steht oben 20. Unten links steht 3, unten rechts steht 5. Welche Zahl steht unten in der Mitte? Begründe: Warum zählt der mittlere Stein doppelt?\par\smallskip" + kfeld(2.0) + antwort(2) + r"\newpage")
    H.sol("2)", "6, denn oben = links + 2 · Mitte + rechts: 3 + 2 · 6 + 5 = 20. Der mittlere Stein steckt in beiden Steinen der zweiten Reihe.")
    # F4 Summen aufeinanderfolgender Zahlen
    H.kopf(4, "Treppenzahlen", "Manche Zahlen kann man als Summe aufeinanderfolgender Zahlen schreiben: 9 = 4 + 5 = 2 + 3 + 4.")
    H.add(r"\aufg{1}Suche für jede Zahl von 1 bis 20 eine Treppe (mindestens zwei Zahlen, ab 1). Bei einigen Zahlen gibt es keine. Schreibe sie ins Rechenfeld.\par\smallskip" + kfeld(6.0) + r"\par\vspace{3mm}")
    def trep(n):
        out = []
        for a in range(1, n):
            s, b = 0, a
            while s < n: s += b; b += 1
            if s == n and b - a >= 2: out.append(" + ".join(map(str, range(a, b))))
        return out
    H.sol("1)", "; ".join("%d = %s" % (n, trep(n)[0]) for n in range(1, 21) if trep(n)) + ". Keine Treppe: " + ", ".join(str(n) for n in range(1, 21) if not trep(n)))
    H.add(r"\aufg{2}Welche Zahlen haben keine Treppe? Was fällt dir auf? Stelle eine Vermutung auf." + antwort(2) + r"\par\vspace{4mm}")
    H.sol("2)", "1, 2, 4, 8, 16: die Zahlen der Verdopplungsreihe (Zweierpotenzen).")
    H.add(r"\aufg{3}Jede ungerade Zahl ab 3 hat eine Treppe aus zwei Zahlen. Begründe." + antwort(2) + r"\par\vspace{4mm}")
    H.sol("3)", "Eine ungerade Zahl ist n + (n + 1) mit n = (Zahl − 1) : 2, z.\\,B. 13 = 6 + 7.")
    H.add(r"\aufg{4}Jede Treppe aus drei Zahlen ist durch 3 teilbar. Begründe mit (n $-$ 1) + n + (n + 1)." + antwort(2) + r"\newpage")
    H.sol("4)", "(n − 1) + n + (n + 1) = 3n, also immer ein Vielfaches von 3.")
    # F5 Primfaktoren
    H.kopf(5, "Primfaktoren nutzen", "Die Primfaktorzerlegung verrät viel über eine Zahl.")
    def pf(n):
        out, d = [], 2
        while n > 1:
            while n % d == 0: out.append(d); n //= d
            d += 1
        return out
    H.add(r"\aufg{1}Zerlege 72 und 120 in Primfaktoren. Lies daraus den größten gemeinsamen Teiler (ggT) und das kleinste gemeinsame Vielfache (kgV) ab.\par\smallskip" + kfeld(3.0) + antwort(2) + r"\par\vspace{4mm}")
    H.sol("1)", "72 = 2 · 2 · 2 · 3 · 3; 120 = 2 · 2 · 2 · 3 · 5; ggT = 2 · 2 · 2 · 3 = 24; kgV = 2 · 2 · 2 · 3 · 3 · 5 = 360")
    H.add(r"\aufg{2}Wie viele Teiler hat 36 = 2 \mal 2 \mal 3 \mal 3? Schreibe alle auf. Wie kann man die Anzahl aus den Primfaktoren ablesen?\par\smallskip" + kfeld(2.5) + antwort(2) + r"\par\vspace{4mm}")
    H.sol("2)", "1, 2, 3, 4, 6, 9, 12, 18, 36: 9 Teiler. Für die 2 gibt es 3 Möglichkeiten (keine, eine, zwei), für die 3 auch: 3 · 3 = 9.")
    H.add(r"\aufg{3}Finde die kleinste Zahl mit genau 6 Teilern. Begründe.\par\smallskip" + kfeld(2.0) + antwort(1) + r"\newpage")
    sm = min(n for n in range(1, 100) if sum(1 for d in range(1, n + 1) if n % d == 0) == 6)
    H.sol("3)", "%d = 2 · 2 · 3: Teiler 1, 2, 3, 4, 6, 12. (32 = 2·2·2·2·2 hat auch 6 Teiler, ist aber größer.)" % sm)
    # F6 Terme
    H.kopf(6, "Rechentricks begründen", "Ein Trick ist erst dann sicher, wenn er für alle Zahlen gilt. Das zeigst du mit einem Term.")
    H.add(r"\aufg{1}Begründe: 99 \mal n = 100 \mal n $-$ n. Rechne damit 99 \mal 37 und 99 \mal 48.\par\smallskip" + kfeld(2.0) + antwort(1) + r"\par\vspace{4mm}")
    H.sol("1)", "99 · n = (100 − 1) · n = 100 · n − n. 99 · 37 = 3700 − 37 = 3663; 99 · 48 = 4800 − 48 = 4752")
    H.add(r"\aufg{2}Begründe am Rechteck: (a + b)\textsuperscript{2} = a\textsuperscript{2} + 2ab + b\textsuperscript{2}. Rechne damit 31\textsuperscript{2} und 52\textsuperscript{2} im Kopf.\par\smallskip" + kfeld(3.0) + antwort(1) + r"\par\vspace{4mm}")
    H.sol("2)", "Quadrat mit Seite a + b in vier Teile zerlegen: a², ab, ab, b². 31² = 900 + 60 + 1 = 961; 52² = 2500 + 200 + 4 = 2704")
    H.add(r"\aufg{3}Zahlen, die auf 5 enden, quadriert: 25\textsuperscript{2} = 625, 35\textsuperscript{2} = 1225, 45\textsuperscript{2} = 2025. Finde die Regel und begründe sie mit (10n + 5)\textsuperscript{2}.\par\smallskip" + kfeld(3.0) + antwort(2) + r"\newpage")
    H.sol("3)", "Regel: n · (n + 1), dahinter 25. (10n + 5)² = 100n² + 100n + 25 = 100 · n · (n + 1) + 25.")
    # F7 offen
    H.kopf(7, "Offene Aufgaben", "Hier gibt es mehrere richtige Lösungen. Schreibe deine Überlegungen auf.")
    H.add(r"\aufg{1}Zerlege 100 in vier Zahlen, deren Produkt möglichst groß ist.\par\smallskip" + kfeld(3.5) + antwort(1) + r"\par\vspace{4mm}")
    H.sol("1)", "25 + 25 + 25 + 25: Produkt 390 625. Je gleicher die Teile, desto größer das Produkt.")
    H.add(r"\aufg{2}Erfinde eine Aufgabe, bei der Zerlegen nach Stellenwerten ungeschickt und ein anderer Weg geschickt ist. Löse sie auf beide Arten.\par\smallskip" + kfeld(4.0) + r"\par\vspace{4mm}")
    H.sol("2)", "z.\\,B. 298 + 467: Stellenwerte 298 + 400 + 60 + 7; geschickter 300 + 467 − 2 = 765")
    H.add(r"\aufg{3}Kann man jede Zahl ab 2 als Summe von höchstens drei Primzahlen schreiben? Probiere bis 30.\par\smallskip" + kfeld(4.0) + r"\newpage")
    H.sol("3)", "Bis 30 klappt es, z.\\,B. 27 = 23 + 2 + 2, 30 = 13 + 17. (Verwandt mit der Goldbach-Vermutung: Jede gerade Zahl ab 4 ist Summe zweier Primzahlen. Sie ist bis heute unbewiesen.)")
    H.finish()


{1: basis, 2: standard, 3: plus}[LV]()
