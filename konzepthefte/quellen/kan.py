# Konzeptheft 7: Anteil am Streifen – Basis, Standard, Plus
from heftlib import *
from fractions import Fraction as Fr

LV = int(os.environ.get("LEVEL", "1"))
TIT = "Anteil am Streifen"
BX = r"\boxed{\rule{0pt}{1.1em}\hspace{1.1em}}"
def F(p, q): return r"\(\dfrac{%s}{%s}\)" % (BX if p == r"\square" else p, BX if q == r"\square" else q)
def FF(f): return F(f.numerator, f.denominator)
def fs(f): return "%d/%d" % (f.numerator, f.denominator)


def basis():
    H = Heft(7, "kan", 1, TIT, "Ein Bruch ist ein Teil vom Ganzen:\\\\Streifen teilen, schraffieren, vergleichen.", streifen(4, 3, W=9, h=1.2, lab=F(3, 4), teil=F(1, 4)),
             "Verstehen mit Bild \\enspace·\\enspace Üben mit Bild \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Brüche werden am Streifen verstanden: Das Ganze wird in gleich große Teile geteilt, einige werden genommen. Daraus folgen Zähler und Nenner, Anteile von Mengen, Verfeinern, Vergleichen und Zehntel als Kommazahl.\par\smallskip
\textbf{Bild.} Der Streifen ist immer gleich lang. Schraffierte Teile sind genommen. Papierstreifen zum Falten passen dazu.\par\smallskip
\textbf{Zwischenschritte.} Erst wird der Nenner bestimmt (In wie viele Teile?), dann der Zähler (Wie viele genommen?).\par\smallskip
\textbf{Häufige Fehler.} Ungleich große Teile werden mitgezählt. Bei Vergleichen wird \(\frac{1}{8}\) für größer gehalten als \(\frac{1}{4}\), weil 8 größer ist.""")
    legende(H, r"""\begin{tabular}{@{}ll@{}}
\textbf{das Ganze} & der ganze Streifen\\
\textbf{der Bruch} & ein Teil vom Ganzen, zum Beispiel \(\frac{3}{4}\)\\
\textbf{der Nenner} & unten: in wie viele gleich große Teile geteilt ist\\
\textbf{der Zähler} & oben: wie viele Teile genommen sind\\
\textbf{verfeinern} & jeden Teil noch einmal teilen\\
\textbf{schraffieren} & mit Strichen ausmalen\\
\textbf{das Zehntel, die Kommazahl} & \(\frac{1}{10}\) = 0,1\\
\end{tabular}""", "Der QR-Code öffnet das Konzept „Anteil am Streifen“ in den Seifferts Mathe-Werkzeugen.")

    H.kopf(1, "Gleich große Teile", "")
    H.add(erklaer2(r"""Ich teile einen Streifen in \textbf{gleich große} Teile.\par
2 Teile: Halbe. \enspace 4 Teile: Viertel. \enspace 8 Teile: Achtel.\par\medskip
Je mehr Teile, desto \textbf{kleiner} ist jedes Teil.""", streifen(2, 1, W=12, teil=F(1, 2)) + r"\par\smallskip" + streifen(4, 1, W=12, teil=F(1, 4)) + r"\par\smallskip" + streifen(8, 1, W=12, teil=F(1, 8))))
    H.add(merke("Bei einem Bruch sind alle Teile gleich groß. Mehr Teile heißt: kleinere Teile."))
    cells = []
    for i, n in enumerate([3, 5, 6, 10]):
        cells.append(M(A(i, streifen(n, 1, W=7.4) + r"\par\smallskip %s Teile. Ein Teil ist %s." % (lz(0.8), F(r"\square", r"\square")))))
        H.sol(A(i, ""), "%d Teile; 1/%d" % (n, n))
    H.add(jetztdu("In wie viele Teile ist der Streifen geteilt? Wie heißt ein Teil?", cells, "6mm"), r"\newpage")
    cells = []
    U = [2, 4, 3, 6]
    for i, n in enumerate(U):
        cells.append(M(A(i, r"Zerlege den Streifen in %d gleich große Teile. Schraffiere %s.\par\smallskip " % (n, F(1, n)) + streifen(1, 0, W=6.0))))
        H.sol(A(i, ""), "%d Teile, jeder %s cm breit, einer schraffiert" % (n, de(6 / n)))
    un = pic(r"\begin{tikzpicture}\draw[line width=1pt] (0,0) rectangle (6,0.9); \draw[line width=0.7pt] (1,0) -- (1,0.9) (3.5,0) -- (3.5,0.9) (4.5,0) -- (4.5,0.9); \fill[pattern=north east lines,pattern color=flaecheD!70] (0,0) rectangle (1,0.9);\end{tikzpicture}")
    cells.append(M(A(4, r"Ist das schraffierte Teil ein Viertel? Kreuze an und begründe.\par\smallskip " + un + r"\par\smallskip \tikz\draw (0,0) rectangle (0.35,0.35);\ ja \enspace \tikz\draw (0,0) rectangle (0.35,0.35);\ nein, weil \linie")))
    H.sol(A(4, ""), "nein, die 4 Teile sind nicht gleich groß")
    cells.append(M(A(5, r"Was ist größer: \(\frac{1}{4}\) oder \(\frac{1}{8}\)? Warum?\par\medskip Größer ist \luecke[1cm], weil \linie\par\medskip \linie")))
    H.sol(A(5, ""), "1/4, weil der Streifen nur in 4 Teile geteilt ist; die Teile sind größer.")
    ueben(H, 1, "Gleich große Teile", "Miss mit dem Lineal: Der Streifen ist 6 cm lang.", cells, [])

    H.kopf(2, "Zähler und Nenner", "")
    H.add(erklaer2(r"""Der Streifen hat \textbf{4} gleiche Teile. \textbf{3} sind schraffiert.\par\medskip
Ich schreibe \textbf{\(\frac{3}{4}\)}: drei Viertel.\par
Unten der \textbf{Nenner} (4 Teile), oben der \textbf{Zähler} (3 genommen).""", streifen(4, 3, W=12, lab=F(3, 4))))
    H.add(merke("Der Nenner sagt, in wie viele gleiche Teile der Streifen geteilt ist. Der Zähler sagt, wie viele Teile genommen sind."))
    J = [(5, 2), (8, 5), (3, 2), (10, 7)]
    cells = []
    for i, (n, m) in enumerate(J):
        cells.append(M(A(i, streifen(n, m, W=7.4) + r"\par\smallskip Nenner %s, Zähler %s: \enspace %s" % (lz(0.7), lz(0.7), F(r"\square", r"\square")))))
        H.sol(A(i, ""), "%d/%d" % (m, n))
    H.add(jetztdu("Welcher Bruch ist schraffiert?", cells, "6mm"), r"\newpage")
    U = [(4, 1), (6, 5), (8, 3), (5, 4), (2, 1), (10, 3)]
    cells = []
    for i, (n, m) in enumerate(U):
        if i < 3: cells.append(M(A(i, streifen(n, m, W=7.4) + r"\par\smallskip Bruch: %s" % F(r"\square", r"\square"))))
        else: cells.append(M(A(i, r"Schraffiere %s.\par\smallskip " % F(m, n) + streifen(n, 0, W=7.4))))
        H.sol(A(i, ""), "%d/%d" % (m, n))
    ueben(H, 2, "Zähler und Nenner", "a) bis c): Schreibe den Bruch. d) bis f): Schraffiere.", cells, ["1/4", "5/6", "3/8"])

    H.kopf(3, "Anteil von einer Menge", "")
    H.add(erklaer2(r"""\textbf{\(\frac{1}{4}\) von 12 Plättchen}: Ich lege die 12 Plättchen in 4 gleiche Gruppen. Eine Gruppe hat \mbox{\textbf{3} Plättchen}.\par
\textbf{\(\frac{3}{4}\) von 12}: drei Gruppen, 3 + 3 + 3 = \textbf{9}.""", punkte(4, 3, u=0.6, split=None) + r"\qquad" + streifen(4, 3, W=6, teil="3")))
    H.add(merke("Ich teile durch den Nenner und nehme mal den Zähler: \\(\\frac{3}{4}\\) von 12:\\par 12 : 4 = 3, \\enspace dann 3 \\mal 3 = 9."))
    J = [(3, 1, 15), (4, 3, 20), (5, 2, 10), (6, 5, 18)]
    cells = []
    for i, (n, m, a) in enumerate(J):
        cells.append(M(A(i, r"%s von %d: \enspace %d : %d = %s, \enspace %s \mal %d = %s" % (F(m, n), a, a, n, lz(0.8), lz(0.8), m, lz(0.9)) + r"\par\smallskip " + streifen(n, m, W=7.0))))
        H.sol(A(i, ""), "%d : %d = %d; %d · %d = %d" % (a, n, a // n, a // n, m, a // n * m))
    H.add(jetztdu("Teile zuerst. Nimm dann mal. Schreibe in jedes Teil des Streifens, wie viele es sind.", cells, "6mm"), r"\newpage")
    U = [(2, 1, 16), (4, 1, 24), (3, 2, 12), (5, 3, 25), (8, 3, 16), (10, 7, 30)]
    cells = []
    for i, (n, m, a) in enumerate(U):
        cells.append(M(A(i, r"%s von %d: \enspace %d : %d = %s, \enspace %s \mal %d = %s" % (F(m, n), a, a, n, lz(0.8), lz(0.8), m, lz(0.9)) + r"\par\smallskip " + streifen(n, m, W=7.0))))
        H.sol(A(i, ""), "%d : %d = %d; %d · %d = %d" % (a, n, a // n, a // n, m, a // n * m))
    ueben(H, 3, "Anteil von einer Menge", "Teile durch den Nenner. Nimm das Ergebnis mal den Zähler.", cells, [str(a // n * m) for n, m, a in U])

    H.kopf(4, "Verfeinern: gleich viel", "")
    H.add(erklaer2(r"""Ich teile jedes Viertel noch einmal in 2 Teile. Aus Vierteln werden Achtel.\par
Es ist \textbf{gleich viel} schraffiert: \enspace \textbf{\(\frac{3}{4}\) = \(\frac{6}{8}\)}""", streifen(4, 3, W=12, lab=F(3, 4)) + r"\par\smallskip" + streifen(8, 6, W=12, lab=F(6, 8))))
    H.add(merke("Verfeinern: Zähler und Nenner werden mit der gleichen Zahl malgenommen. Der Anteil bleibt gleich."))
    J = [(1, 2, 4), (2, 3, 6), (1, 4, 8), (3, 5, 10)]
    cells = []
    for i, (m, n, n2) in enumerate(J):
        cells.append(M(A(i, streifen(n, m, W=7.2) + r"\par\smallskip" + streifen(n2, 0, W=7.2) + r"\par\smallskip %s = %s" % (F(m, n), F(r"\square", n2)))))
        H.sol(A(i, ""), "%d/%d = %d/%d" % (m, n, m * n2 // n, n2))
    H.add(jetztdu("Schraffiere unten gleich viel. Schreibe den neuen Bruch.", cells, "5mm"), r"\newpage")
    U = [(1, 2, 6), (2, 5, 10), (3, 4, 12), (1, 3, 9), (5, 6, 12), (4, 5, 10)]
    cells = []
    for i, (m, n, n2) in enumerate(U):
        cells.append(M(A(i, streifen(n, m, W=7.2) + r"\par\smallskip" + streifen(n2, 0, W=7.2) + r"\par\smallskip %s = %s \enspace (mal %s)" % (F(m, n), F(r"\square", n2), lz(0.7)))))
        H.sol(A(i, ""), "%d/%d = %d/%d (mal %d)" % (m, n, m * n2 // n, n2, n2 // n))
    ueben(H, 4, "Verfeinern", "Schraffiere unten gleich viel. Mit welcher Zahl wurde malgenommen?", cells, ["%d/%d" % (m * n2 // n, n2) for m, n, n2 in U])

    H.kopf(5, "Brüche vergleichen", "")
    H.add(erklaer2(r"""\textbf{\(\frac{3}{8}\) oder \(\frac{5}{8}\)?} Gleicher Nenner: gleich große Teile. 5 Teile sind mehr als 3. \enspace \(\frac{5}{8}\) > \(\frac{3}{8}\).\par
\textbf{\(\frac{1}{2}\) oder \(\frac{3}{8}\)?} Ich verfeinere: \(\frac{1}{2}\) = \(\frac{4}{8}\). \enspace \(\frac{4}{8}\) > \(\frac{3}{8}\).""", streifen(8, 3, W=12, lab=F(3, 8)) + r"\par\smallskip" + streifen(8, 5, W=12, lab=F(5, 8)) + r"\par\smallskip" + streifen(2, 1, W=12, lab=F(1, 2))))
    H.add(merke("Gleicher Nenner: Der größere Zähler macht den größeren Bruch.\\par Gleicher Zähler: Der kleinere Nenner macht den größeren Bruch. Drittel sind größer als Fünftel, also sind 2 Drittel mehr als 2 Fünftel.\\par Sonst verfeinere ich erst auf den gleichen Nenner."))
    J = [((2, 5), (4, 5)), ((1, 8), (1, 4)), ((3, 4), (5, 8))]
    cells = []
    for i, ((a, b), (c, d)) in enumerate(J):
        r = Fr(a, b) - Fr(c, d); z = ">" if r > 0 else "<" if r < 0 else "="
        cells.append(M(A(i, streifen(b, a, W=6.5) + r"\par\smallskip" + streifen(d, c, W=6.5) + r"\par\smallskip %s \enspace %s \enspace %s" % (F(a, b), lz(0.7), F(c, d)))))
        H.sol(A(i, ""), "%d/%d %s %d/%d" % (a, b, z, c, d))
    H.add(jetztdu("Setze <, > oder = ein. Die Spitze zeigt zum kleineren Bruch.", cells, "5mm"), r"\newpage")
    U = [((1, 4), (3, 4)), ((1, 3), (1, 5)), ((1, 2), (5, 8)), ((2, 3), (4, 6)), ((3, 5), (7, 10)), ((2, 6), (2, 3))]
    cells = []
    for i, ((a, b), (c, d)) in enumerate(U):
        r = Fr(a, b) - Fr(c, d); z = ">" if r > 0 else "<" if r < 0 else "="
        cells.append(M(A(i, streifen(b, a, W=7.0) + r"\par\smallskip" + streifen(d, 0, W=7.0) + r"\par\smallskip %s \enspace %s \enspace %s" % (F(a, b), lz(0.7), F(c, d)))))
        H.sol(A(i, ""), "%d/%d %s %d/%d" % (a, b, z, c, d))
    ueben(H, 5, "Brüche vergleichen", "Schraffiere unten den zweiten Bruch. Setze <, > oder = ein. In der Kontrolle steht der größere Bruch (oder: gleich).", cells, [("gleich" if Fr(a, b) == Fr(c, d) else "%d/%d" % max((a, b), (c, d), key=lambda t: Fr(*t))) for (a, b), (c, d) in U])

    H.kopf(6, "Zehntel als Kommazahl", "")
    H.add(erklaer2(r"""Der Streifen hat 10 Teile. 3 sind schraffiert: \textbf{\(\frac{3}{10}\)}.\par
Zehntel kann ich auch als Kommazahl schreiben: \textbf{\(\frac{3}{10}\) = 0,3}.\par
Auch \(\frac{1}{2}\) = \(\frac{5}{10}\) = 0,5.""", streifen(10, 3, W=12, lab="0,3")))
    H.add(merke("Zehntel schreibe ich mit Komma: Die erste Stelle nach dem Komma sind die Zehntel."))
    cells = []
    for i, m in enumerate([7, 4, 9, 1]):
        cells.append(M(A(i, streifen(10, m, W=7.0) + r"\par\smallskip %s = %s" % (F(r"\square", 10), lz(1.0)))))
        H.sol(A(i, ""), "%d/10 = 0,%d" % (m, m))
    H.add(jetztdu("Schreibe als Bruch und als Kommazahl.", cells, "6mm"), r"\newpage")
    U = [("0,6", 6), ("0,2", 2), (F(1, 2), 5), (F(4, 5), 8), ("0,8", 8), (F(1, 5), 2)]
    cells = []
    for i, (t, m) in enumerate(U):
        cells.append(M(A(i, r"Schraffiere %s. \enspace %s = %s = %s\par\smallskip " % (t, t, F(r"\square", 10), lz(1.0)) + streifen(10, 0, W=7.0))))
        H.sol(A(i, ""), "%d/10 = 0,%d" % (m, m))
    ueben(H, 6, "Zehntel als Kommazahl", "Schraffiere. Schreibe dann als Zehntel und als Kommazahl.", cells, ["0,6", "0,2", "0,5", "0,8", "0,8", "0,2"])

    selbstcheck(H, [
        ("gleich große Teile erkennen.", r"Ein Achtel ist %s als ein Viertel." % lz(1.4), "kleiner"),
        ("Brüche am Streifen ablesen.", r"5 von 6 Teilen: %s" % F(r"\square", r"\square"), "5/6"),
        ("Anteile von Mengen berechnen.", r"%s von 20 = %s" % (F(3, 4), lz(0.8)), "15"),
        ("verfeinern.", r"%s = %s" % (F(2, 3), F(r"\square", 12)), "8/12"),
        ("Brüche vergleichen.", r"%s \enspace %s \enspace %s" % (F(3, 4), lz(0.6), F(5, 8)), "3/4 > 5/8"),
        ("Zehntel als Kommazahl schreiben.", r"%s = %s" % (F(7, 10), lz(0.9)), "0,7")])
    H.finish()


def standard():
    H = Heft(7, "kan", 2, TIT, "Brüche ohne Bild:\\\\erweitern, kürzen, rechnen, Prozent.", streifen(4, 3, W=9, h=1.0, lab="75 \\%"),
             "Trainieren ohne Bild \\enspace·\\enspace Brücken zum Fachunterricht \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Erweitern, Kürzen, Vergleichen, Addieren und Subtrahieren, Anteile von Größen und der Wechsel zwischen Bruch, Dezimalzahl und Prozent werden ohne Streifen trainiert. Die Brücken führen zur Prozentrechnung und zur Wahrscheinlichkeit.\par\smallskip
\textbf{Zwischenschritte.} Beim Erweitern und Kürzen steht die Zahl am Pfeil. Beim Rechnen wird zuerst der gemeinsame Nenner aufgeschrieben.""")
    H.kopf("", "Kurz und bündig: Brüche", "", art="Vorweg")
    H.add(erklaer(r"""Erweitern heißt: den Streifen verfeinern. Kürzen heißt: Teile zusammenfassen.\par\smallskip
\textbf{Erweitern:} \(\frac{3}{4}\) = \(\frac{3 \cdot 2}{4 \cdot 2}\) = \(\frac{6}{8}\) \qquad \textbf{Kürzen:} \(\frac{12}{18}\) = \(\frac{12 : 6}{18 : 6}\) = \(\frac{2}{3}\)\par\smallskip
\textbf{Plus und Minus:} gleicher Nenner zuerst: \(\frac{1}{4}\) + \(\frac{1}{6}\) = \(\frac{3}{12}\) + \(\frac{2}{12}\) = \(\frac{5}{12}\)\par\smallskip
\textbf{Anteil:} \(\frac{3}{4}\) von 2 h = 120 min : 4 \mal 3 = 90 min\par\smallskip
\textbf{Wechseln:} \(\frac{3}{4}\) = \(\frac{75}{100}\) = 0,75 = 75 \%"""))
    H.add(merke("Ich ändere den Anteil nie: Beim Erweitern und Kürzen mache ich oben und unten dasselbe."))
    H.add(qr_box("Der QR-Code öffnet das Konzept „Anteil am Streifen“ in den Seifferts Mathe-Werkzeugen."), r"\newpage")

    H.kopf(1, "Erweitern und Kürzen", "Schreibe die Zahl, mit der du erweiterst oder kürzt, dazu.")
    T1 = [((2, 3), 12), ((5, 6), 18), ((3, 8), 24), ((7, 10), 100)]
    cells = []
    for i, ((a, b), n) in enumerate(T1):
        k = n // b
        cells.append(M(A(i, r"%s = %s, \enspace erweitert mit %s" % (F(a, b), F(r"\square", n), lz(0.7)))))
        H.sol(A(i, ""), "%d/%d = %d/%d, mit %d" % (a, b, a * k, n, k))
    T1b = [(12, 18), (15, 25), (24, 36), (45, 60), (28, 42), (35, 100)]
    for j, (a, b) in enumerate(T1b):
        f = Fr(a, b); k = a // f.numerator
        cells.append(M(A(4 + j, r"%s = %s, \enspace gekürzt mit %s" % (F(a, b), F(r"\square", r"\square"), lz(0.7)))))
        H.sol(A(4 + j, ""), "%d/%d = %s, mit %d" % (a, b, fs(f), k))
    H.add(r"\aufg{1}Ergänze den fehlenden Zähler oder Nenner. Schreibe dazu, womit du erweitert oder gekürzt hast.\par\medskip" + zellen(cells, "8mm"))
    H.add(kontrolle(["mit %d" % (n // b) for (a, b), n in T1] + [fs(Fr(a, b)) for a, b in T1b], 71), r"\newpage")

    H.kopf(2, "Brüche vergleichen und ordnen", "Erst auf den gleichen Nenner bringen. Schreibe die erweiterten Brüche auf.")
    T2 = [((3, 4), (5, 6)), ((2, 5), (3, 8)), ((7, 12), (5, 9)), ((4, 7), (3, 5)), ((11, 15), (7, 10)), ((5, 8), (13, 20))]
    import math
    cells = []
    for i, ((a, b), (c, d)) in enumerate(T2):
        n = b * d // math.gcd(b, d); r = Fr(a, b) - Fr(c, d); z = ">" if r > 0 else "<"
        cells.append(M(A(i, r"%s \enspace und \enspace %s:\par\smallskip %s \enspace %s \enspace %s" % (F(a, b), F(c, d), F(r"\square", r"\square"), lz(0.7), F(r"\square", r"\square")))))
        H.sol(A(i, ""), "%d/%d %s %d/%d, also %d/%d %s %d/%d" % (a * n // b, n, z, c * n // d, n, a, b, z, c, d))
    H.add(r"\aufg{1}Bringe auf einen gemeinsamen Nenner. Setze <, > oder = ein.\par\medskip" + zellen(cells, "8mm"))
    H.add(r"\par\vspace{6mm}\aufg{g)} Ordne von klein nach groß: %s \enspace %s \enspace %s \enspace %s\par\smallskip\linie" % (F(2, 3), F(3, 5), F(7, 10), F(1, 2)))
    H.sol("g)", "1/2 < 3/5 < 2/3 < 7/10 (Hauptnenner 30: 15, 18, 20, 21)")
    H.add(r"\newpage")

    H.kopf(3, "Plus und Minus", "Ich bringe die Brüche zuerst auf einen gemeinsamen Nenner. Dann rechne ich die Zähler. Am Ende kürze ich.")
    T3 = [((1, 4), "+", (1, 6)), ((2, 3), "+", (1, 5)), ((5, 6), "−", (1, 4)), ((7, 8), "−", (1, 2)), ((3, 10), "+", (2, 5)), ((1, 2), "+", (3, 4)), ((5, 12), "+", (1, 4)), ((9, 10), "−", (2, 3))]
    cells = []
    for i, (p, op, q) in enumerate(T3):
        r = Fr(*p) + Fr(*q) if op == "+" else Fr(*p) - Fr(*q)
        n = p[1] * q[1] // math.gcd(p[1], q[1])
        cells.append(M(A(i, r"%s %s %s = %s %s %s = %s" % (F(*p), op.replace("−", "$-$"), F(*q), F(r"\square", r"\square"), op.replace("−", "$-$"), F(r"\square", r"\square"), lz(1.2)))))
        H.sol(A(i, ""), "%d/%d %s %d/%d = %d/%d%s" % (p[0] * n // p[1], n, op, q[0] * n // q[1], n, (p[0] * n // p[1] + (1 if op == "+" else -1) * q[0] * n // q[1]), n, (" = " + fs(r)) if r.denominator != n else ""))
    H.add(zellen(cells, "9mm"))
    H.add(r"\par\vspace{5mm}\aufg{2}\textbf{Fehler finden:} Ali rechnet %s + %s = %s. Erkläre am Streifen, warum das falsch ist. Rechne richtig." % (F(1, 4), F(1, 6), F(2, 10)) + antwort(2))
    H.sol("2)", "Er addiert Zähler und Nenner. 2/10 ist sogar kleiner als 1/4. Richtig: 3/12 + 2/12 = 5/12")
    H.add(kontrolle([fs(Fr(*p) + Fr(*q) if op == "+" else Fr(*p) - Fr(*q)) for p, op, q in T3], 73), r"\newpage")

    H.kopf(4, "Anteile von Größen", "Erst in eine kleinere Einheit umrechnen, wenn es nicht aufgeht. Dann durch den Nenner, mal den Zähler.")
    T4 = [("3/4 von 2 h", "120 min : 4 · 3 = 90 min"), ("2/5 von 1 kg", "1000 g : 5 · 2 = 400 g"), ("5/8 von 40 €", "40 € : 8 · 5 = 25 €"), ("3/10 von 1 km", "1000 m : 10 · 3 = 300 m"),
          ("1/3 von 1 Tag", "24 h : 3 = 8 h"), ("7/20 von 5 m", "500 cm : 20 · 7 = 175 cm")]
    cells = []
    for i, (t, s) in enumerate(T4):
        a, rest = t.split(" von ")
        p, q = a.split("/")
        cells.append(M(A(i, r"%s von %s\par\smallskip = \linie\par\smallskip = \linie" % (F(p, q), rest))))
        H.sol(A(i, ""), s)
    H.add(zellen(cells, "8mm"))
    H.add(r"\par\vspace{6mm}\aufg{g)} Von 28 Kindern einer Klasse kommen \(\frac{3}{7}\) mit dem Rad. Wie viele sind das? Wie viele kommen nicht mit dem Rad?" + antwort(1) + r"\newpage")
    H.sol("g)", "28 : 7 · 3 = 12 mit dem Rad; 16 nicht")

    H.kopf(5, "Bruch, Dezimalzahl, Prozent", "Erweitere auf Hundertstel. Dann kannst du alles ablesen.")
    full = [("3/4", "75/100", "0,75", "75 %"), ("2/5", "40/100", "0,4", "40 %"), ("7/20", "35/100", "0,35", "35 %"), ("1/8", "125/1000", "0,125", "12,5 %"), ("3/5", "60/100", "0,6", "60 %"), ("3/20", "15/100", "0,15", "15 %"), ("9/25", "36/100", "0,36", "36 %"), ("1/20", "5/100", "0,05", "5 %")]
    giv = [None, 0, 0, 0, 2, 3, 0, 2]
    rows = []
    for i, r in enumerate(full):
        rows.append([(brueche(x).replace("%", "\\%") if (giv[i] is None or k == giv[i]) else " ") for k, x in enumerate(r)])
    H.add(r"\aufg{1}Fülle die Tabelle aus. Die erste Zeile ist ein Beispiel.\par\medskip" + stelltafel(["Bruch", "Hundertstel (Tausendstel)", "Dezimalzahl", "Prozent"], rows, w=3.4))
    for i, r in enumerate(full[1:]): H.sol("%d. Zeile" % (i + 2), " = ".join(r))
    H.add(r"\newpage")

    H.kopf("A", "Prozentrechnung am Streifen", "Der ganze Streifen ist der Grundwert (100 \\%). Ein Teil davon ist der Prozentwert.", art="Brücke")
    H.add(erklaer2(r"""\textbf{30 \% von 250 €}: 10 \% sind 250 € : 10 = 25 €. \enspace 30 \% sind 3 \mal 25 € = \textbf{75 €}.""", streifen(10, 3, W=13, lab="30 \\%", teil="25 €")))
    TA = [("20 % von 80 €", "10 % = 8 €; 20 % = 8 € · 2 = 16 €"), ("15 % von 300 g", "30 g + 15 g = 45 g"), ("75 % von 48 Kindern", "48 : 4 · 3 = 36 Kinder"), ("5 % von 1200 €", "10 % = 120 €; 5 % = 120 € : 2 = 60 €"),
          ("Wie viel Prozent sind 18 von 60?", "18/60 = 30/100 = 30 %"), ("12 € sind 40 %. Wie viel sind 100 %?", "10 % = 3 €, 100 % = 30 €")]
    cells = []
    for i, (t, s) in enumerate(TA):
        cells.append(M(A(i, r"%s\par\smallskip " % t.replace("%", "\\%") + kfeld(1.5, 7.0))))
        H.sol(A(i, ""), s)
    H.add(r"\aufg{1}Rechne mit dem Streifen. Schreibe die Zwischenschritte auf.\par\medskip" + zellen(cells, "6mm") + r"\newpage")

    H.kopf("B", "Wahrscheinlichkeit", "Bei gleich wahrscheinlichen Ergebnissen gilt: günstige Ergebnisse durch alle Ergebnisse.", art="Brücke")
    H.add(erklaer2(r"""Ein Glücksrad hat 8 gleiche Felder, 3 sind rot. P(rot) heißt: Wahrscheinlichkeit für Rot.\par P(rot) = \(\frac{3}{8}\) = 0,375 = 37,5 \%.""", streifen(8, 3, W=12, lab="rot")))
    TB = [("Würfel: eine 6", "1/6"), ("Würfel: eine gerade Zahl", "3/6 = 1/2"), ("Würfel: mehr als 4", "2/6 = 1/3"), ("Münze: Kopf", "1/2"),
          ("Beutel mit 5 roten und 15 blauen Kugeln: rot", "5/20 = 1/4 = 25 %"), ("Karten 1 bis 20: Vielfaches von 3", "6/20 = 3/10 = 30 %")]
    cells = []
    for i, (t, s) in enumerate(TB):
        cells.append(M(A(i, r"%s:\par\smallskip P = %s = %s" % (t, F(r"\square", r"\square"), lz(1.4)))))
        H.sol(A(i, ""), s)
    H.add(r"\aufg{1}Gib die Wahrscheinlichkeit als gekürzten Bruch an.\par\medskip" + zellen(cells, "8mm"))
    H.add(r"\par\vspace{6mm}\aufg{2}Ali sagt: \enquote{Beim Würfeln ist eine 6 seltener als eine 1.} Stimmt das? Begründe." + antwort(2) + r"\newpage")
    H.sol("2)", "Nein, jede Zahl hat die Wahrscheinlichkeit 1/6.")
    H.finish()


def plus():
    H = Heft(7, "kan", 3, TIT, "Brüche erforschen:\\\\Stammbrüche, Teile von Teilen, Perioden.", r"\begin{tabular}{@{}c@{}}" + streifen(2, 1, W=9, h=0.8) + r"\\[2mm]" + streifen(4, 1, W=9, h=0.8) + r"\\[2mm]" + streifen(8, 1, W=9, h=0.8) + r"\end{tabular}",
             "Stammbrüche \\enspace·\\enspace Teile von Teilen \\enspace·\\enspace Perioden \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Für Kinder, die sicher mit Brüchen umgehen. Sie zerlegen in Stammbrüche wie die alten Ägypter, nehmen Teile von Teilen, untersuchen unendliche Summen, Perioden und Prozentrechnung über mehrere Jahre.\par\smallskip
\textbf{Zwischenschritte.} Jede Lösung mit Skizze am Streifen oder Rechnung.""")
    H.kopf(1, "Ägyptische Brüche", "Die Ägypter schrieben Brüche als Summe verschiedener Stammbrüche: \\(\\frac{3}{4}\\) = \\(\\frac{1}{2}\\) + \\(\\frac{1}{4}\\).")
    T1 = [((5, 6), "1/2 + 1/3"), ((7, 8), "1/2 + 1/4 + 1/8"), ((2, 3), "1/2 + 1/6"), ((7, 12), "1/3 + 1/4"), ((3, 5), "1/2 + 1/10"), ((5, 8), "1/2 + 1/8")]
    cells = []
    for i, ((a, b), s) in enumerate(T1):
        nn = b if b % 2 == 0 else 2 * b
        cells.append(M(A(i, r"%s = \linie\par\smallskip " % F(a, b) + streifen(nn, a * nn // b, W=7.0))))
        H.sol(A(i, ""), "%d/%d = %s" % (a, b, s))
    H.add(r"\aufg{1}Zerlege in verschiedene Stammbrüche (Zähler 1). Nutze den Streifen.\par\medskip" + zellen(cells, "6mm"))
    H.add(r"\par\vspace{5mm}\aufg{2}Gieriger Weg: Nimm immer den größten Stammbruch, der noch passt. Probiere mit \(\frac{4}{5}\)." + antwort(1) + r"\newpage")
    H.sol("2)", "4/5 = 1/2 + 3/10 = 1/2 + 1/4 + 1/20")
    H.kopf(2, "Teile von Teilen", "\\(\\frac{1}{2}\\) von \\(\\frac{1}{3}\\): Ich halbiere ein Drittel. Das ist \\(\\frac{1}{6}\\).")
    T2 = [((1, 2), (1, 4)), ((1, 3), (3, 4)), ((2, 3), (3, 5)), ((3, 4), (4, 9))]
    cells = []
    for i, ((a, b), (c, d)) in enumerate(T2):
        r = Fr(a * c, b * d)
        cells.append(M(A(i, r"%s von %s = %s\par\smallskip " % (F(a, b), F(c, d), lz(1.2)) + kfeld(2.0, 7.0))))
        H.sol(A(i, ""), "%d/%d = %s" % (a * c, b * d, fs(r)))
    H.add(r"\aufg{1}Zeichne und rechne.\par\medskip" + zellen(cells, "6mm"))
    H.add(r"\par\vspace{5mm}\aufg{2}Ein Kuchen: Ali isst die Hälfte. Bea isst die Hälfte vom Rest. Can isst die Hälfte vom neuen Rest, und so weiter. Wie viel bleibt nach 5 Kindern? Wird der Kuchen jemals ganz aufgegessen?\par\smallskip" + streifen(32, 0, W=15) + r"\par\smallskip" + kfeld(2.0) + antwort(2) + r"\newpage")
    H.sol("2)", "Es bleibt 1/32. Nie ganz: Der Rest wird immer halbiert, aber nie 0. Zusammen nähern sich 1/2 + 1/4 + 1/8 + … immer mehr der 1.")
    H.kopf(3, "Perioden", "Manche Brüche haben als Dezimalzahl Ziffern, die sich ohne Ende wiederholen: 0,3333\\dots{} Diese Ziffern heißen Periode.")
    T3 = [(1, 3), (2, 3), (1, 9), (4, 9), (1, 11), (1, 7)]
    def dec(a, b, n=12):
        digs, seen, r = [], {}, a % b
        while r and r not in seen:
            seen[r] = len(digs); r *= 10; digs.append(str(r // b)); r %= b
        if not r: return str(a // b) + "," + "".join(digs)
        k = seen[r]
        return r"%d,%s\(\overline{%s}\)" % (a // b, "".join(digs[:k]), "".join(digs[k:]))
    cells = []
    for i, (a, b) in enumerate(T3):
        cells.append(M(A(i, r"%s = \linie" % F(a, b))))
        H.sol(A(i, ""), dec(a, b))
    H.add(r"\aufg{1}Teile schriftlich (von links nach rechts) und finde die Periode.\par\medskip" + zellen(cells, "7mm") + r"\par\smallskip" + kfeld(3.5))
    H.add(r"\par\vspace{4mm}\aufg{2}Warum muss sich bei \(\frac{1}{7}\) nach spätestens 6 Stellen etwas wiederholen? Tipp: Welche Reste sind möglich?" + antwort(2) + r"\par\vspace{3mm}")
    H.sol("2)", "Beim Teilen durch 7 gibt es nur die Reste 1 bis 6. Kommt ein Rest zum zweiten Mal, wiederholt sich alles.")
    H.add(r"\aufg{3}Welche Brüche haben ein Ende (abbrechende Dezimalzahl)? Untersuche Nenner 2, 4, 5, 8, 10, 3, 6, 12." + antwort(2) + r"\newpage")
    H.sol("3)", "Nur Nenner, die (gekürzt) aus den Faktoren 2 und 5 bestehen: 2, 4, 5, 8, 10. Bei 3, 6, 12 entsteht meist eine Periode; sie fehlt nur, wenn sich der Faktor 3 wegkürzt (z.\\,B. 3/6 = 1/2 = 0,5).")
    H.kopf(4, "Prozente über Jahre", "Wächst ein Betrag jedes Jahr um 10 \\%, wächst auch der Zuwachs.")
    H.add(r"\aufg{1}1000 € wachsen jedes Jahr um 10 \%. Fülle die Tabelle für 5 Jahre aus. Ist es nach 5 Jahren mehr oder weniger als 1500 €?\par\smallskip" + stelltafel(["Jahr", "0", "1", "2", "3", "4", "5"], [["Betrag", "1000 €", " ", " ", " ", " ", " "]], w=1.8) + r"\par\smallskip" + kfeld(2.0) + antwort(1) + r"\par\vspace{3mm}")
    H.sol("1)", "1100; 1210; 1331; 1464,10; 1610,51 €: mehr als 1500 €, weil auch der Zuwachs wächst.")
    H.add(r"\aufg{2}Ein Preis sinkt dreimal um 10 \%. Ist er dann um 30 \% gesunken? Rechne mit 100 €." + antwort(2) + r"\par\vspace{3mm}")
    H.sol("2)", "100 → 90 → 81 → 72,90 €: nur um 27,1 % gesunken.")
    H.add(r"\aufg{3}Nach wie vielen Jahren hat sich ein Betrag bei 7 \% Zinsen verdoppelt? Probiere.\par\smallskip" + kfeld(3.0) + antwort(1) + r"\newpage")
    H.sol("3)", "Nach etwa 10 Jahren (1,07 hoch 10 ≈ 1,97; 1,07 hoch 11 ≈ 2,10). Faustregel: 70 : 7 = 10.")
    H.kopf(5, "Offene Aufgaben", "Mehrere Lösungen sind möglich.")
    H.add(r"\aufg{1}Teile ein Rechteck aus 24 Kästchen so in Teile, dass \(\frac{1}{2}\), \(\frac{1}{3}\), \(\frac{1}{8}\) und ein Rest zu sehen sind. Welcher Bruch ist der Rest?\par\smallskip" + kfeld(4.0) + antwort(1) + r"\par\vspace{3mm}")
    H.sol("1)", "12 + 8 + 3 = 23 Kästchen, Rest 1 Kästchen = 1/24")
    H.add(r"\aufg{2}Erfinde eine Geschichte, in der man \(\frac{3}{4}\) von \(\frac{2}{3}\) braucht. Löse sie.\par\smallskip" + kfeld(4.0) + r"\newpage")
    H.sol("2)", "z.\\,B. 2/3 der Pizza sind übrig, ich esse 3/4 davon: 1/2 der Pizza")
    H.finish()


{1: basis, 2: standard, 3: plus}[LV]()
