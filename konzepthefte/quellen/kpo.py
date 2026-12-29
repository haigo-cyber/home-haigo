# Konzeptheft 10: Potenzieren – Basis, Standard, Plus
from heftlib import *

LV = int(os.environ.get("LEVEL", "1"))
TIT = "Potenzieren"


# ------------------------------------------------------------------ Schreibweise
def mz(s): return str(s).replace(",", "{,}").replace("-", "−")
def PO(b, n):
    """Potenz im Text: Basis b, Hochzahl n"""
    b = mz(b)
    if b.startswith("−") or "/" in b and not b.startswith("("): b = "(" + b + ")"
    return r"\(%s^{%s}\)" % (b, mz(n))
def F(p, q): return r"\(\tfrac{%s}{%s}\)" % (p, q)
def de2(x):
    s = ("%.6f" % x).rstrip("0").rstrip(".")
    a, _, b = s.partition(".")
    a = "{:,}".format(int(a)).replace(",", r"\,") if len(a) > 4 else a
    return a + ("," + b if b else "")


SUPS = {"⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "⁻": "−", "ⁿ": "n"}
def hoch(t):
    t = re.sub("[" + "".join(SUPS) + "]+", lambda m: r"\textsuperscript{" + "".join(SUPS[c] for c in m.group(0)) + "}", t)
    return re.sub(r"√(\d+)", r"\\(\\sqrt{\1}\\)", t)
_sol = Heft.sol
Heft.sol = lambda s, a, text: _sol(s, hoch(a), hoch(text))


# ------------------------------------------------------------------ Bilder (nur Linien und helle Flächen, kopierfest)
def kette(b, n, pot=True, u=0.95, leer=False, fs=r"\Large"):
    """n gleiche Faktoren b als Kästchenreihe, Klammer 'n Faktoren', rechts = b^n"""
    t = [r"\begin{tikzpicture}[font=\sffamily\bfseries]"]
    gap = 0.55; x = 0
    for i in range(n):
        t.append(r"\filldraw[fill=stueckA,draw=black,line width=1pt,rounded corners=1.5pt] (%.2f,0) rectangle ++(%.2f,%.2f);" % (x, u, u))
        t.append(r"\node at (%.2f,%.2f) {%s %s};" % (x + u / 2, u / 2, fs, mz(b)))
        if i < n - 1: t.append(r"\node at (%.2f,%.2f) {%s ·};" % (x + u + gap / 2, u / 2, fs))
        x += u + gap
    x -= gap
    t.append(r"\draw[hoeheD,line width=1.2pt] (0,-0.15) -- (0,-0.3) -- (%.2f,-0.3) -- (%.2f,-0.15);" % (x, x))
    t.append(r"\node[text=hoeheD,anchor=north] at (%.2f,-0.35) {%s};" % (x / 2, r"\large %s Faktoren" % (r"\luecke[0.75cm]" if leer else n)))
    if pot:
        val = r"\tikz\draw[black!80,rounded corners=1pt,line width=0.6pt] (0,0) rectangle (1.2,0.75);" if leer else r"\(%s^{%s}\)" % (mz(b), n)
        t.append(r"\node[anchor=west] at (%.2f,%.2f) {%s = %s};" % (x + 0.2, u / 2, fs, val))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def quadrat(n, u=0.45, lab=True, flab=None, fill="stueckA"):
    t = [r"\begin{tikzpicture}[font=\sffamily\bfseries]"]
    t.append(r"\filldraw[fill=%s,draw=black,line width=1pt] (0,0) rectangle (%.3f,%.3f);" % (fill, n * u, n * u))
    if n > 1: t.append(r"\draw[black!65,line width=0.5pt,step=%.3f] (0,0) grid (%.3f,%.3f);" % (u, n * u, n * u))
    t.append(r"\draw[black,line width=1.1pt] (0,0) rectangle (%.3f,%.3f);" % (n * u, n * u))
    if lab:
        t.append(r"\node[text=breiteD] at (%.3f,%.3f) {\large %s};" % (n * u / 2, n * u + 0.35, n))
        t.append(r"\node[text=hoeheD,anchor=east] at (-0.12,%.3f) {\large %s};" % (n * u / 2, n))
    if flab: t.append(r"\node[fill=white,draw=black,inner sep=2.5pt,rounded corners=1pt] at (%.3f,%.3f) {\large %s};" % (n * u / 2, n * u / 2, flab))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def winkel(n, u=0.5):
    """Quadrat aus Winkeln: 1 + 3 + 5 + ... (abwechselnd hell und schraffiert)"""
    t = [r"\begin{tikzpicture}[font=\sffamily\bfseries]"]
    for k in range(n, 0, -1):
        st = r"fill=stueckC" if k % 2 else r"pattern=north east lines,pattern color=black!45"
        t.append(r"\fill[white] (0,0) rectangle (%.3f,%.3f);" % (k * u, k * u))
        t.append(r"\path[%s] (0,0) rectangle (%.3f,%.3f);" % (st, k * u, k * u))
        t.append(r"\draw[black,line width=1pt] (0,0) rectangle (%.3f,%.3f);" % (k * u, k * u))
    t.append(r"\draw[black!55,line width=0.4pt,step=%.3f] (0,0) grid (%.3f,%.3f);" % (u, n * u, n * u))
    for k in range(1, n + 1):
        t.append(r"\node[fill=white,draw=black!60,inner sep=1pt,font=\sffamily\bfseries\small] at (%.3f,%.3f) {%d};" % ((k - 0.5) * u, (k - 0.5) * u, 2 * k - 1))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def wuerfel(n, u=0.5, lab=True, grid=True):
    """Würfel aus n·n·n kleinen Würfeln, Schrägbild (Tiefe nach rechts oben)"""
    dx, dy = 0.5 * u, 0.4 * u
    L = n * u
    t = [r"\begin{tikzpicture}[font=\sffamily\bfseries]"]
    t.append(r"\filldraw[fill=stueckA,draw=black,line width=1pt] (0,0) rectangle (%.3f,%.3f);" % (L, L))
    t.append(r"\filldraw[fill=stueckC,draw=black,line width=1pt] (0,%.3f) -- ++(%.3f,%.3f) -- ++(%.3f,0) -- ++(%.3f,%.3f) -- cycle;" % (L, n * dx, n * dy, L, -n * dx, -n * dy))
    t.append(r"\filldraw[fill=stueckB,draw=black,line width=1pt] (%.3f,0) -- ++(%.3f,%.3f) -- ++(0,%.3f) -- ++(%.3f,%.3f) -- cycle;" % (L, n * dx, n * dy, L, -n * dx, -n * dy))
    if grid and n > 1:
        w = "0.35pt" if n >= 8 else "0.5pt"
        for i in range(1, n):
            t.append(r"\draw[black!60,line width=%s] (%.3f,0) -- (%.3f,%.3f) -- ++(%.3f,%.3f);" % (w, i * u, i * u, L, n * dx, n * dy))
            t.append(r"\draw[black!60,line width=%s] (0,%.3f) -- (%.3f,%.3f) -- ++(%.3f,%.3f);" % (w, i * u, L, i * u, n * dx, n * dy))
            t.append(r"\draw[black!60,line width=%s] (%.3f,%.3f) -- ++(%.3f,0) -- ++(0,%.3f);" % (w, i * dx, L + i * dy, L, -L))
    if lab:
        t.append(r"\node[text=breiteD] at (%.3f,-0.3) {\large %s};" % (L / 2, n))
        t.append(r"\node[text=hoeheD,anchor=east] at (-0.12,%.3f) {\large %s};" % (L / 2, n))
        t.append(r"\node[text=flaecheD,anchor=north west] at (%.3f,%.3f) {\large %s};" % (L + n * dx / 2 + 0.08, n * dy / 2, n))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def baum(n, W=9.0, h=1.0, rechts=True, b=2):
    """Verdopplungsbaum (b=2) oder Verdreifachungsbaum (b=3): Stufe k hat b^k Punkte"""
    t = [r"\begin{tikzpicture}[font=\sffamily\bfseries]"]
    pos = []
    for k in range(n + 1):
        m = b ** k
        pos.append([(W * (i + 0.5) / m, -k * h) for i in range(m)])
    for k in range(1, n + 1):
        for i, (x, y) in enumerate(pos[k]):
            px, py = pos[k - 1][i // b]
            t.append(r"\draw[black!70,line width=0.8pt] (%.3f,%.3f) -- (%.3f,%.3f);" % (px, py, x, y))
    for k in range(n + 1):
        r_ = 0.14 if b ** k <= 16 else 0.09
        for (x, y) in pos[k]:
            t.append(r"\filldraw[fill=stueckC,draw=black,line width=0.7pt] (%.3f,%.3f) circle (%.2f);" % (x, y, r_))
        if rechts:
            t.append(r"\node[anchor=west] at (%.3f,%.3f) {\(%d^{%d}\) = %d};" % (W + 0.3, -k * h, b, k, b ** k))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def faltblatt(k, W=4.2, H=3.0, lab=True):
    """Blatt nach k-mal Falten: 2^k gleiche Felder"""
    c = 2 ** ((k + 1) // 2); r = 2 ** (k // 2)
    t = [r"\begin{tikzpicture}[font=\sffamily\bfseries]"]
    t.append(r"\filldraw[fill=white,draw=black,line width=1pt] (0,0) rectangle (%.2f,%.2f);" % (W, H))
    for i in range(1, c): t.append(r"\draw[black!70,line width=0.7pt,dashed] (%.3f,0) -- (%.3f,%.2f);" % (i * W / c, i * W / c, H))
    for j in range(1, r): t.append(r"\draw[black!70,line width=0.7pt,dashed] (0,%.3f) -- (%.2f,%.3f);" % (j * H / r, W, j * H / r))
    if lab: t.append(r"\node[anchor=north] at (%.2f,-0.1) {%d-mal gefaltet};" % (W / 2, k))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def zehner(k_max=3, u=0.2, leer=False):
    """Einer, Stange, Platte, Block mit 10^0 bis 10^3"""
    t = [r"\begin{tikzpicture}[font=\sffamily\bfseries]"]
    x = 0; labs = []
    t.append(r"\filldraw[fill=stueckC,draw=black,line width=0.9pt] (0,0) rectangle ++(%.2f,%.2f);" % (u, u)); labs.append((u / 2, "1", 0)); x = u + (1.3 if leer else 0.8)
    if k_max >= 1:
        t.append(r"\filldraw[fill=stueckC,draw=black,line width=0.9pt] (%.2f,0) rectangle ++(%.2f,%.2f);" % (x, u, 10 * u))
        t.append(r"\draw[black!60,line width=0.35pt,step=%.2f,shift={(%.2f,0)}] (0,0) grid (%.2f,%.2f);" % (u, x, u, 10 * u)); labs.append((x + u / 2, "10", 1)); x += u + (1.3 if leer else 0.9)
    if k_max >= 2:
        t.append(r"\filldraw[fill=stueckC,draw=black,line width=0.9pt] (%.2f,0) rectangle ++(%.2f,%.2f);" % (x, 10 * u, 10 * u))
        t.append(r"\draw[black!60,line width=0.35pt,step=%.2f,shift={(%.2f,0)}] (0,0) grid (%.2f,%.2f);" % (u, x, 10 * u, 10 * u)); labs.append((x + 5 * u, "100", 2)); x += 10 * u + 0.9
    if k_max >= 3:
        L = 10 * u; dx, dy = 0.5 * u, 0.4 * u
        t.append(r"\begin{scope}[shift={(%.2f,0)}]" % x)
        t.append(r"\filldraw[fill=stueckC,draw=black,line width=0.9pt] (0,0) rectangle (%.3f,%.3f);" % (L, L))
        t.append(r"\filldraw[fill=stueckA,draw=black,line width=0.9pt] (0,%.3f) -- ++(%.3f,%.3f) -- ++(%.3f,0) -- ++(%.3f,%.3f) -- cycle;" % (L, 10 * dx, 10 * dy, L, -10 * dx, -10 * dy))
        t.append(r"\filldraw[fill=stueckB,draw=black,line width=0.9pt] (%.3f,0) -- ++(%.3f,%.3f) -- ++(0,%.3f) -- ++(%.3f,%.3f) -- cycle;" % (L, 10 * dx, 10 * dy, L, -10 * dx, -10 * dy))
        for i in range(1, 10):
            t.append(r"\draw[black!55,line width=0.3pt] (%.3f,0) -- (%.3f,%.3f) -- ++(%.3f,%.3f);" % (i * u, i * u, L, 10 * dx, 10 * dy))
            t.append(r"\draw[black!55,line width=0.3pt] (0,%.3f) -- (%.3f,%.3f) -- ++(%.3f,%.3f);" % (i * u, L, i * u, 10 * dx, 10 * dy))
            t.append(r"\draw[black!55,line width=0.3pt] (%.3f,%.3f) -- ++(%.3f,0) -- ++(0,%.3f);" % (i * dx, L + i * dy, L, -L))
        t.append(r"\end{scope}")
        labs.append((x + L / 2 + 5 * dx, "1000", 3))
    for (xx, v, k) in labs:
        t.append(r"\node[anchor=north] at (%.2f,-0.15) {\large %s};" % (xx, v))
        t.append(r"\node[anchor=north,text=hoeheD] at (%.2f,-0.75) {\large %s};" % (xx, r"\tikz\draw[black!80,rounded corners=1pt,line width=0.6pt] (0,0) rectangle (1.1,0.65);" if leer else r"\(10^{%d}\)" % k))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def teiltreppe(b=2, von=3, bis=-2, leer=()):
    """Tabelle: Potenzen von b, nach rechts jeweils : b"""
    from fractions import Fraction
    ks = list(range(von, bis - 1, -1))
    def val(k):
        v = Fraction(b) ** k
        return str(v.numerator) if v.denominator == 1 else r"\(\tfrac{1}{%d}\)" % v.denominator
    spec = "|l|" + "c|" * len(ks)
    t = [r"{\renewcommand{\arraystretch}{1.7}\begin{tabular}{%s}\hline" % spec]
    t.append(r"\textbf{Potenz} & " + " & ".join(r"\(%d^{%s}\)" % (b, mz(k)) for k in ks) + r"\\\hline")
    t.append(r"\textbf{Wert} & " + " & ".join((r"\phantom{000}" if k in leer else val(k)) for k in ks) + r"\\\hline")
    t.append(r"\end{tabular}}")
    arrows = r"\par\smallskip{\small\color{hoeheD}\textbf{Nach rechts: immer : %d. \enspace Nach links: immer \mal{} %d.}}" % (b, b)
    return r"\adjustbox{max width=\linewidth}{" + "\n".join(t) + "}" + arrows


def tab(kopf, rows, w=1.5):
    return stelltafel(kopf, rows, w=w)


# ------------------------------------------------------------------ BASIS
def basis():
    H = Heft(10, "kpo", 1, TIT, "Gleiche Faktoren kurz geschrieben:\\\\Quadrat, Würfel, Verdoppeln, Zehnerpotenzen.",
             quadrat(3, u=0.7) + r"\hspace{1.4cm}" + wuerfel(3, u=0.7),
             "Verstehen mit Bild \\enspace·\\enspace Üben mit Bild \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Potenzieren ist wiederholtes Malnehmen mit demselben Faktor. Das Konzept trägt von den Quadrat- und Kubikzahlen (Klasse 5) über Zehnerpotenzen und große Zahlen bis zu Potenzgesetzen, Wurzeln und exponentiellem Wachstum (Klasse 7 bis 10).\par\smallskip
\textbf{Bilder.} Vier Bilder tragen das Heft: die \enquote{Faktorkette} (gleiche Kästchen nebeneinander), das Quadrat (\(n^2\) = Seite mal Seite), der Würfel (\(n^3\) = Breite mal Höhe mal Tiefe) und der Verdopplungsbaum. Die Zehnerpotenzen knüpfen an das Stellenwertmaterial an (Einer, Stange, Platte, Block).\par\smallskip
\textbf{Zwischenschritte.} Jede Potenz wird zuerst als Produkt ausgeschrieben, dann schrittweise ausgerechnet: \(2^4\) = 2 \mal 2 \mal 2 \mal 2 = 4 \mal 2 \mal 2 = 8 \mal 2 = 16.\par\smallskip
\textbf{Häufige Fehler.} \(2^3\) wird als 2 \mal 3 = 6 gerechnet (Basis mal Hochzahl). \(3^2\) und \(2^3\) werden verwechselt. Bei \(10^3\) werden 30 oder 300 geschrieben statt einer 1 mit drei Nullen.""")
    legende(H, r"""\begin{tabular}{@{}ll@{}}
\textbf{der Faktor} & eine Zahl, die man malnimmt\\
\textbf{die Potenz} & kurze Schreibweise für gleiche Faktoren, z.\,B. \(2^3\)\\
\textbf{die Basis} & die große Zahl unten: Sie wird malgenommen\\
\textbf{die Hochzahl} & die kleine Zahl oben (auch Exponent): Sie sagt, wie oft\\
\textbf{die Quadratzahl} & Zahl mal sich selbst, z.\,B. \(5^2\) = 25\\
\textbf{die Kubikzahl} & Zahl dreimal malgenommen, z.\,B. \(2^3\) = 8\\
\end{tabular}\par\medskip
Lies \(2^3\) als \enquote{2 hoch 3}. Bei \(5^2\) sagt man auch \enquote{5 Quadrat}.""", "Der QR-Code öffnet das Konzept „Potenzieren“ in den Seifferts Mathe-Werkzeugen.")

    # Stufe 1
    H.kopf(1, "Gleiche Faktoren kurz schreiben", "")
    H.add(erklaer(r"""Mia rechnet 2 \mal 2 \mal 2.\par Das sind drei gleiche Faktoren. Faktoren sind die Zahlen, die ich malnehme.\par\medskip
Kurz schreibe ich: \textbf{\(2^3\)}.\par
Die 2 heißt \textbf{Basis}. Die kleine 3 heißt \textbf{Hochzahl}. Sie sagt, wie oft die 2 als Faktor dasteht.\par\medskip
\(2^3\) = 2 \mal 2 \mal 2 = 4 \mal 2 = \textbf{8}""", kette(2, 3), lw="0.5"))
    H.add(merke(r"Die Hochzahl sagt, wie oft ich die Basis malnehme. \(2^3\) = 2 \mal 2 \mal 2 = 8. \enspace Vorsicht: nicht 2 \mal 3!"))
    cells = [M(A(0, kette(5, 4, leer=True, u=0.8))),
             M(A(1, kette(3, 2, leer=True, u=0.8))),
             M(A(2, r"Schreibe als Malaufgabe. Rechne:\par\medskip %s = %s \mal %s \mal %s \mal %s = %s" % (PO(2, 4), r"\luecke[0.6cm]", r"\luecke[0.6cm]", r"\luecke[0.6cm]", r"\luecke[0.6cm]", r"\luecke[0.9cm]"))),
             M(A(3, r"Schreibe als Malaufgabe. Rechne:\par\medskip %s = %s \mal %s \mal %s = %s" % (PO(4, 3), r"\luecke[0.6cm]", r"\luecke[0.6cm]", r"\luecke[0.6cm]", r"\luecke[0.9cm]")))]
    H.sol(A(0, ""), "4 Faktoren; 5 · 5 · 5 · 5 = 5⁴")
    H.sol(A(1, ""), "2 Faktoren; 3 · 3 = 3²")
    H.sol(A(2, ""), "2⁴ = 2 · 2 · 2 · 2 = 16")
    H.sol(A(3, ""), "4³ = 4 · 4 · 4 = 64")
    H.add(jetztdu("Zähle die Faktoren. Schreibe kurz als Potenz.", cells, "6mm"), r"\newpage")
    U = [(6, 3), (10, 4), (9, 2), (7, 5), (1, 6), (8, 2)]
    cells = []
    for i, (b, n) in enumerate(U):
        cells.append(M(A(i, kette(b, n, leer=True, u=0.7, fs=r"\large"))))
        H.sol(A(i, ""), "%d Faktoren: %d^%d" % (n, b, n))
    ueben(H, 1, "Gleiche Faktoren kurz schreiben", "Zähle die Faktoren. Trage die Anzahl unter die Klammer ein. Schreibe die Potenz.",
          cells, [PO(b, n) for b, n in U])
    # Lösungen schöner
    lst = H.L[H.cur]
    for k, (b, n) in enumerate(U): lab, a, s = lst[-6 + k]; lst[-6 + k] = (lab, a, "%d Faktoren: %s" % (n, PO(b, n)))

    # Stufe 2
    H.kopf(2, "Quadratzahlen am Quadrat", "")
    H.add(erklaer(r"""Das Quadrat ist 3 Kästchen breit und 3 Kästchen hoch.\par
Es hat 3 \mal 3 = \textbf{9} Kästchen.\par\medskip
Darum schreibe ich \textbf{\(3^2\) = 9} und sage \enquote{3 Quadrat} oder \enquote{3 hoch 2}.\par\medskip
9 ist eine \textbf{Quadratzahl}.""", quadrat(3, u=0.9), lw="0.6"))
    H.add(merke(r"\(n^2\) = n \mal n: Seite mal Seite. Die Anzahl der Kästchen im Quadrat ist die Quadratzahl."))
    cells = []
    for i, n in enumerate([2, 4, 5, 6]):
        cells.append(M(A(i, quadrat(n, u=0.38) + r"\par\smallskip %s = %d \mal %d = %s" % (PO(n, 2), n, n, lz(0.9)))))
        H.sol(A(i, ""), "%d² = %d · %d = %d" % (n, n, n, n * n))
    H.add(jetztdu("Wie viele Kästchen hat das Quadrat?", cells, "5mm"), r"\newpage")
    U = [1, 7, 8, 9, 10, 11]
    cells = []
    for i, n in enumerate(U):
        cells.append(M(A(i, quadrat(n, u=0.24 if n > 1 else 0.4) + r"\par\smallskip %s = %s \mal %s = %s" % (PO(n, 2), lz(0.6), lz(0.6), lz(1.0)))))
        H.sol(A(i, ""), "%d · %d = %d" % (n, n, n * n))
    ueben(H, 2, "Quadratzahlen", "Rechne Seite mal Seite. Tipp für f): erst 10 \\mal 11, dann noch 11 dazu.", cells, [str(n * n) for n in U])

    # Stufe 3
    H.kopf(3, "Kubikzahlen am Würfel", "")
    H.add(erklaer(r"""Der Würfel ist 2 breit, 2 hoch und 2 tief.\par
Eine Schicht hat 2 \mal 2 = 4 kleine Würfel.\par
Es gibt 2 Schichten: 4 \mal 2 = \textbf{8}.\par\medskip
\textbf{\(2^3\) = 2 \mal 2 \mal 2 = 8}.\par
8 ist eine \textbf{Kubikzahl}. Ich sage \enquote{2 hoch 3}.""", wuerfel(2, u=1.1), lw="0.6"))
    H.add(merke(r"\(n^3\) = n \mal n \mal n: Breite mal Höhe mal Tiefe. Erst eine Schicht ausrechnen, dann mal die Anzahl der Schichten."))
    cells = []
    for i, n in enumerate([1, 3, 4, 5]):
        cells.append(M(A(i, wuerfel(n, u=0.42 if n > 1 else 0.6) + r"\par\smallskip Eine Schicht: %s \enspace Schichten: %s\par\smallskip %s = %s" % (lz(0.8), lz(0.6), PO(n, 3), lz(1.0)))))
        H.sol(A(i, ""), "Schicht %d, %d Schichten: %d³ = %d" % (n * n, n, n, n ** 3))
    H.add(jetztdu("Wie viele kleine Würfel sind es?", cells, "5mm"), r"\newpage")
    cells = [M(A(0, wuerfel(6, u=0.3) + r"\par\smallskip %s = %s \mal 6 = %s" % (PO(6, 3), lz(0.8), lz(1.0)))),
             M(A(1, wuerfel(10, u=0.22) + r"\par\smallskip %s = %s \mal 10 = %s" % (PO(10, 3), lz(0.8), lz(1.2)))),
             M(A(2, quadrat(3, u=0.3, lab=False) + r"\quad " + wuerfel(2, u=0.45, lab=False) + r"\par\smallskip %s = %s \enspace %s = %s\par\smallskip Was ist mehr? %s" % (PO(3, 2), lz(0.7), PO(2, 3), lz(0.7), lz(1.0)))),
             M(A(3, quadrat(4, u=0.25, lab=False) + r"\par\smallskip %s = %s \enspace %s = %s\par\smallskip Was fällt dir auf? \linie" % (PO(4, 2), lz(0.8), PO(2, 4), lz(0.8)))),
             M(A(4, wuerfel(5, u=0.32) + r"\par\smallskip %s = %s" % (PO(5, 3), lz(1.0)))),
             M(A(5, r"Ein Würfel hat %s = 27 kleine Würfel.\par\smallskip Wie lang ist eine Kante? %s" % (PO("n", 3), lz(0.8))))]
    sols = ["36 · 6 = 216", "100 · 10 = 1000", "3² = 9, 2³ = 8: 3² ist mehr", "4² = 16, 2⁴ = 16: beide gleich", "5³ = 125", "3, denn 3 · 3 · 3 = 27"]
    for i, s in enumerate(sols): H.sol(A(i, ""), s)
    ueben(H, 3, "Kubikzahlen", "Rechne zuerst eine Schicht aus. Nimm sie dann mal die Anzahl der Schichten.", cells, ["216", "1000", "9", "8", "16", "125", "3"])

    # Stufe 4
    H.kopf(4, "Immer wieder verdoppeln", "")
    H.add(erklaer(r"""Ein Blatt wird gefaltet. Nach jedem Falten liegen doppelt so viele Lagen aufeinander.\par\medskip
1-mal: 2 Lagen\par 2-mal: 2 \mal 2 = 4 Lagen\par 3-mal: 2 \mal 2 \mal 2 = \textbf{\(2^3\) = 8} Lagen\par\medskip
Der Baum zeigt es: Jeder Punkt bekommt zwei neue.""", baum(3, W=5.4, h=0.9), lw="0.46"))
    H.add(merke(r"Verdoppeln heißt mal 2. Die Hochzahl zählt, wie oft verdoppelt wurde.\par 2 \mal 2 \mal 2 sind drei Verdopplungen, also \(2^3\)."))
    rows = [[r"\textbf{Lagen}"] + [""] * 6, [r"\textbf{Potenz}"] + [""] * 6]
    H.add(jetztdu("Falte selbst ein Blatt. Zähle die Lagen und fülle die Tabelle aus.",
                  [r"\aufg{a)} " + tab([r"gefaltet", "1-mal", "2-mal", "3-mal", "4-mal", "5-mal", "6-mal"], rows, w=1.55),
                   r"\aufg{b)} Wie oft musst du verdoppeln, bis es mehr als 100 Lagen sind? \enspace " + lz(0.8) + r"\par\smallskip\aufg{c)} Warum kann man ein Blatt kaum öfter als 7-mal falten?\par\medskip Der Stapel ist \linie"], "5mm", spalten=1))
    H.sol("a)", "2, 4, 8, 16, 32, 64; 2¹, 2², 2³, 2⁴, 2⁵, 2⁶")
    H.sol("b)", "7-mal: 2⁷ = 128")
    H.sol("c)", "128 Lagen sind zu dick, das Papier lässt sich nicht mehr knicken.")
    H.add(r"\newpage")
    cells = [M(A(0, baum(4, W=5.0, h=0.55, rechts=False) + r"\par\smallskip Unten: %s Punkte \enspace %s = %s" % (lz(0.8), PO(2, 4), lz(0.8)))),
             M(A(1, r"Ein Gerücht: Jede Person erzählt es 3 neuen Personen.\par\smallskip " + baum(2, W=5.0, h=0.7, rechts=False, b=3) + r"\par\smallskip %s = %s \enspace %s = %s" % (PO(3, 2), lz(0.7), PO(3, 3), lz(0.8)))),
             M(A(2, r"Rechne Schritt für Schritt:\par\smallskip %s = 2 \mal 2 \mal 2 \mal 2 \mal 2 = %s" % (PO(2, 5), lz(0.9)))),
             M(A(3, r"Rechne Schritt für Schritt:\par\smallskip %s = %s \mal 2 = %s" % (PO(2, 6), PO(2, 5), lz(0.9)))),
             M(A(4, r"Du beginnst mit 1. Wie oft verdoppelst du bis 64?\par\smallskip 64 = \(2^{\Box}\) \enspace Hochzahl: " + lz(0.6))),
             M(A(5, r"%s = %s \mal 3 = %s" % (PO(3, 4), PO(3, 3), lz(0.9))))]
    for i, s in enumerate(["16; 2⁴ = 16", "3² = 9, 3³ = 27", "32", "32 · 2 = 64", "6-mal: 64 = 2⁶", "27 · 3 = 81"]): H.sol(A(i, ""), s)
    ueben(H, 4, "Verdoppeln und verdreifachen", "Nutze das Ergebnis davor: Eine Hochzahl mehr heißt einmal mehr malnehmen.", cells, ["16", "9", "27", "32", "64", "6", "81"])

    # Stufe 5
    H.kopf(5, "Zehnerpotenzen", "")
    H.add(erklaer2(r"""Zehn Einer sind eine Stange: 10 = \(10^1\). \enspace Zehn Stangen sind eine Platte: 100 = 10 \mal 10 = \(10^2\).\par
Zehn Platten sind ein Block: 1000 = 10 \mal 10 \mal 10 = \(10^3\). \enspace Und ganz klein: 1 = \(10^0\).""", zehner(3, u=0.24)))
    H.add(merke(r"\(10^n\) ist eine 1 mit n Nullen. Die Hochzahl zählt die Nullen: \(10^4\) = 10\,000."))
    cells = [M(A(0, r"%s = %s" % (PO(10, 4), lz(1.8)))), M(A(1, r"%s = %s" % (PO(10, 6), lz(2.6)))),
             M(A(2, r"1000 = \(10^{\Box}\) \enspace Hochzahl: " + lz(0.6))), M(A(3, r"100\,000 = \(10^{\Box}\) \enspace Hochzahl: " + lz(0.6))),
             M(A(4, r"3 Platten: 3 \mal %s = %s" % (PO(10, 2), lz(1.2)))), M(A(5, r"5 Blöcke: 5 \mal %s = %s" % (PO(10, 3), lz(1.4))))]
    for i, s in enumerate(["10\\,000", "1\\,000\\,000", "10³", "10⁵", "300", "5000"]): H.sol(A(i, ""), s)
    H.add(jetztdu("Zähle die Nullen.", cells, "7mm"), r"\newpage")
    cells = [M(A(0, r"Schreibe die Potenz unter jedes Bild.\par\smallskip " + zehner(2, u=0.16, leer=True))),
             M(A(1, r"%s = %s" % (PO(10, 5), lz(2.0)))),
             M(A(2, r"10\,000\,000 = \(10^{\Box}\) \enspace Hochzahl: " + lz(0.6))),
             M(A(3, r"4 \mal %s = %s" % (PO(10, 2), lz(1.2)))),
             M(A(4, r"7 \mal %s = %s" % (PO(10, 3), lz(1.4)))),
             M(A(5, r"2 \mal %s = %s" % (PO(10, 4), lz(1.6))))]
    for i, s in enumerate(["10⁰, 10¹, 10²", "100\\,000", "10⁷", "400", "7000", "20\\,000"]): H.sol(A(i, ""), s)
    ueben(H, 5, "Zehnerpotenzen", "Rechne aus. Die Hochzahl zählt die Nullen.", cells, [r"100\,000", "7", "400", "7000", r"20\,000"])

    selbstcheck(H, [
        ("gleiche Faktoren als Potenz schreiben.", r"7 \mal 7 \mal 7 \mal 7 = %s" % lz(1.0), "7⁴"),
        ("Quadratzahlen ausrechnen.", r"%s = %s" % (PO(9, 2), lz(0.9)), "81"),
        ("Kubikzahlen ausrechnen.", r"%s = %s" % (PO(3, 3), lz(0.9)), "27"),
        ("Verdopplungen als Potenz schreiben.", r"%s = %s" % (PO(2, 5), lz(0.9)), "32"),
        ("Zehnerpotenzen ausrechnen.", r"%s = %s" % (PO(10, 5), lz(1.6)), "100\\,000")])
    H.finish()


# ------------------------------------------------------------------ STANDARD
def standard():
    H = Heft(10, "kpo", 2, TIT, "Potenzen ohne Bild:\\\\große Zahlen, Potenzgesetze, kleine Hochzahlen.",
             kette(2, 3, u=1.0) + r"\par\bigskip" + kette(10, 4, u=1.0),
             "Trainieren ohne Bild \\enspace·\\enspace Brücken zum Fachunterricht \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Potenzen werden sicher berechnet, Zehnerpotenzen für große und kleine Zahlen genutzt, die Potenzgesetze durch Faktorenzählen begründet und die Hochzahlen 0 und negative Hochzahlen über die Teiltreppe eingeführt. Die Brücken führen zur Quadratwurzel und zum exponentiellen Wachstum.\par\smallskip
\textbf{Zwischenschritte.} Bei Potenzgesetzen wird mindestens einmal ausgeschrieben: \(2^3\) \mal \(2^2\) = (2 \mal 2 \mal 2) \mal (2 \mal 2) = \(2^5\). Erst danach wird die Kurzregel genutzt.\par\smallskip
\textbf{Häufige Fehler.} \(-3^2\) und \((-3)^2\) werden verwechselt. \(2^3\) \mal \(2^4\) wird zu \(4^7\) oder \(2^{12}\). \(10^{-2}\) wird für eine negative Zahl gehalten.""")
    H.kopf("", "Kurz und bündig: Potenzen", "", art="Vorweg")
    H.add(erklaer(r"""\textbf{Potenz:} \enspace \(a^n\) = a \mal a \mal … \mal a \enspace (n Faktoren). \enspace a ist die Basis, n die Hochzahl.\par\smallskip
\textbf{Quadrat und Würfel:} \enspace \(5^2\) = 25 Kästchen im Quadrat, \enspace \(5^3\) = 125 Würfel im Würfel.\par\smallskip
\textbf{Zehnerpotenzen:} \enspace \(10^6\) = 1\,000\,000 \enspace (1 mit 6 Nullen), \enspace 4\,500\,000 = 4,5 \mal \(10^6\).\par\smallskip
\textbf{Faktoren zählen:} \enspace \(2^3\) \mal \(2^2\) = (2 \mal 2 \mal 2) \mal (2 \mal 2) = \(2^5\).\par\smallskip
\textbf{Rückwärts teilen:} \enspace \(2^0\) = 1, \enspace \(2^{-1}\) = \(\tfrac{1}{2}\), \enspace \(10^{-3}\) = 0,001.\par\smallskip
\textbf{Reihenfolge:} \enspace Klammer vor Potenz vor Punkt vor Strich."""))
    H.add(merke("Die Hochzahl zählt gleiche Faktoren. Wenn ich unsicher bin, schreibe ich die Potenz als Produkt aus."))
    H.add(qr_box("Der QR-Code öffnet das Konzept „Potenzieren“ in den Seifferts Mathe-Werkzeugen."), r"\newpage")

    def zelle(i, t, n=1):
        return M(A(i, r"%s\par\smallskip " % t + r"\par\smallskip ".join([r"= \linie"] * n)))

    H.kopf(1, "Potenzen berechnen", "Schreibe als Produkt. Rechne dann Schritt für Schritt. Achte auf Klammern und Minuszeichen.")
    T1 = [(PO(3, 4), "3 · 3 · 3 · 3 = 81", "81"), (PO(15, 2), "15 · 15 = 225", "225"), (PO("0,5", 2), "0,5 · 0,5 = 0,25", "0,25"), (PO("0,1", 3), "0,1 · 0,1 · 0,1 = 0,001", "0,001"),
          (r"\(\left(\tfrac{2}{3}\right)^{2}\)", "2/3 · 2/3 = 4/9", "4/9"), (PO("-3", 2), "(−3) · (−3) = 9", "9"), (r"\(-3^{2}\)", "−(3 · 3) = −9: das Minus gehört nicht zur Basis", "−9"), (PO("-2", 3), "(−2) · (−2) · (−2) = −8", "−8")]
    cells = []
    for i, (t, s, e) in enumerate(T1):
        cells.append(zelle(i, t, 2)); H.sol(A(i, t), s)
    H.add(zellen(cells, "7mm"))
    H.add(kontrolle(["81", "225", "0,25", "0,001", F(4, 9), "9", "−9", "−8"], 101), r"\newpage")

    H.kopf(2, "Große Zahlen mit Zehnerpotenzen", "Eine Zahl zwischen 1 und 10, mal eine Zehnerpotenz. Die Hochzahl sagt, um wie viele Stellen das Komma nach rechts wandert.")
    H.add(erklaer(r"""4\,500\,000 = 4,5 \mal 1\,000\,000 = \textbf{4,5 \mal \(10^6\)}\par\smallskip
3,2 \mal \(10^4\) = 3,2 \mal 10\,000 = \textbf{32\,000}"""))
    T2 = [("Schreibe mit Zehnerpotenz: 70\\,000", "7 · 10⁴"), ("Schreibe mit Zehnerpotenz: 2\\,500\\,000", "2,5 · 10⁶"), ("Schreibe mit Zehnerpotenz: 380\\,000", "3,8 · 10⁵"), ("Schreibe ohne Potenz: 6 · " + PO(10, 3), "6000"),
          ("Schreibe ohne Potenz: 1,5 · " + PO(10, 6), "1\\,500\\,000"), ("Schreibe ohne Potenz: 9,07 · " + PO(10, 5), "907\\,000"), ("Die Sonne ist etwa 150\\,000\\,000 km entfernt.", "1,5 · 10⁸ km"), ("Auf der Erde leben etwa 8 · " + PO(10, 9) + " Menschen. Schreibe die Zahl aus.", "8\\,000\\,000\\,000")]
    cells = []
    for i, (t, s) in enumerate(T2):
        cells.append(M(A(i, t + r"\par\smallskip = \linie"))); H.sol(A(i, ""), s)
    H.add(zellen(cells, "8mm"))
    H.add(r"\par\vspace{6mm}\aufg{i)}Ein Kilometer hat \(10^3\) Meter. Ein Quadratkilometer ist ein Quadrat mit 1000 m Seitenlänge. Wie viele Quadratmeter sind das? Schreibe als Zehnerpotenz.\par\smallskip" + kfeld(1.5) + antwort(1))
    H.sol("i)", "1000 · 1000 = 1\\,000\\,000 = 10⁶ m²")
    H.add(kontrolle([r"7 \mal %s" % PO(10, 4), r"2,5 \mal %s" % PO(10, 6), r"3,8 \mal %s" % PO(10, 5), "6000", r"1\,500\,000", r"907\,000", r"1,5 \mal %s" % PO(10, 8), PO(10, 6)], 102), r"\newpage")

    H.kopf(3, "Potenzgesetze: Faktoren zählen", "Schreibe die Faktoren aus und zähle. Danach darfst du die Kurzregel nehmen.")
    H.add(erklaer2(r"""\textbf{Malnehmen, gleiche Basis:} \enspace \(2^3\) \mal \(2^2\) = (2 \mal 2 \mal 2) \mal (2 \mal 2) = \(2^5\). \enspace Hochzahlen addieren.\par\smallskip
\textbf{Teilen, gleiche Basis:} \enspace \(2^5\) : \(2^2\) = \(\tfrac{2 \cdot 2 \cdot 2 \cdot 2 \cdot 2}{2 \cdot 2}\) = \(2^3\). \enspace Hochzahlen subtrahieren.\par\smallskip
\textbf{Potenz einer Potenz:} \enspace \((2^3)^2\) = \(2^3\) \mal \(2^3\) = \(2^6\). \enspace Hochzahlen malnehmen.""", kette(2, 3, pot=False, u=0.75) + r"\quad\raisebox{0.75cm}{\Large ·}\quad" + kette(2, 2, pot=False, u=0.75) + r"\quad\raisebox{0.75cm}{\Large =}\quad" + kette(2, 5, pot=False, u=0.75)))
    T3 = [(r"\(2^{3}\) \mal \(2^{4}\)", "2⁷ = 128"), (r"\(5^{2}\) \mal \(5^{3}\)", "5⁵ = 3125"), (r"\(3^{6}\) : \(3^{2}\)", "3⁴ = 81"), (r"\(10^{7}\) : \(10^{4}\)", "10³ = 1000"),
          (r"\((2^{3})^{2}\)", "2⁶ = 64"), (r"\(x^{2}\) \mal \(x^{5}\)", "x⁷"), (r"\((a^{2})^{3}\)", "a⁶"), (r"\(4^{3}\) \mal \(25^{3}\)", "(4 · 25)³ = 100³ = 1\\,000\\,000")]
    cells = []
    for i, (t, s) in enumerate(T3):
        cells.append(zelle(i, t, 2)); H.sol(A(i, t), s)
    H.add(zellen(cells, "6mm"))
    H.add(r"\par\vspace{4mm}\aufg{i)}Tim rechnet \(2^3\) \mal \(2^4\) = \(4^7\). Erkläre seinen Fehler mit ausgeschriebenen Faktoren." + antwort(2))
    H.sol("i)", "Es sind 3 + 4 = 7 Faktoren, alle 2: 2⁷. Die Basis bleibt 2, sie wird nicht malgenommen.")
    H.add(kontrolle(["128", "3125", "81", "1000", "64", PO("x", 7), PO("a", 6), r"1\,000\,000"], 103), r"\newpage")

    H.kopf(4, "Hochzahl 0 und negative Hochzahlen", "Gehe in der Tabelle nach rechts: Jedes Mal wird durch die Basis geteilt.")
    H.add(erklaer2(r"""\(2^3\) = 8, \(2^2\) = 4, \(2^1\) = 2. Nach rechts wird immer durch 2 geteilt. So geht es weiter: \mbox{\(2^0\) = 2 : 2 = \textbf{1}}, \enspace \(2^{-1}\) = 1 : 2 = \(\tfrac{1}{2}\), \enspace \(2^{-2}\) = \(\tfrac{1}{4}\).\par\smallskip
Eine negative Hochzahl macht die Zahl \textbf{klein}, nicht negativ: \(10^{-3}\) = \(\tfrac{1}{1000}\) = 0,001.""", teiltreppe(2, 3, -3)))
    H.add(r"\aufg{1}Fülle die Tabelle aus.\par\smallskip" + teiltreppe(10, 3, -3, leer=(1, 0, -1, -2, -3)).replace(r"\phantom{000}", r"\phantom{0,0000}"))
    H.sol("1)", "10³ = 1000, 10² = 100, 10¹ = 10, 10⁰ = 1, 10⁻¹ = 0,1, 10⁻² = 0,01, 10⁻³ = 0,001")
    T4 = [(PO(5, 0), "1"), (PO(3, -2), "1/9"), (PO(2, -3), "1/8"), ("0,0001 = \\(10^{\\Box}\\)", "10⁻⁴"), ("4 · " + PO(10, -2), "0,04"), ("2,5 · " + PO(10, -3), "0,0025")]
    cells = []
    for i, (t, s) in enumerate(T4):
        cells.append(M(A(i, r"%s\par\smallskip = \linie" % t))); H.sol(A(i, t), s)
    H.add(r"\par\medskip\aufg{2}Rechne aus.\par\smallskip" + zellen(cells, "3.5mm"))
    H.add(r"\par\vspace{4mm}\aufg{3}Ein Bakterium ist etwa 2 \mal \(10^{-6}\) m lang. Schreibe die Länge als Kommazahl." + antwort(1))
    H.sol("3)", "0,000\\,002 m (2 Mikrometer)")
    H.add(kontrolle(["1", F(1, 9), F(1, 8), PO(10, -4), "0,04", "0,0025", "0,000\\,002"], 104), r"\newpage")

    H.kopf(5, "Rechenregeln und Terme", "Klammer vor Potenz vor Punkt vor Strich. Die Hochzahl gehört nur zu der Zahl oder Klammer direkt davor.")
    T5 = [(r"2 + \(3^{2}\)", "2 + 9 = 11"), (r"\((2 + 3)^{2}\)", "5² = 25"), (r"2 \mal \(3^{2}\)", "2 · 9 = 18"), (r"\((2 \cdot 3)^{2}\)", "6² = 36"),
          (r"10 − \(2^{3}\)", "10 − 8 = 2"), (r"\(4^{2}\) − \(3^{2}\)", "16 − 9 = 7"), (r"3\(x^{2}\) \mal 2x", "6x³"), (r"\(x^{3}\) + \(x^{3}\)", "2x³ (nicht x⁶: das ist Plus, nicht Mal)")]
    cells = []
    for i, (t, s) in enumerate(T5):
        cells.append(zelle(i, t, 2)); H.sol(A(i, t), s)
    H.add(zellen(cells, "7mm"))
    H.add(r"\par\vspace{4mm}\aufg{i)}Setze x = 3 ein: \enspace \(x^2\) + 2x \enspace und \enspace \((x + 1)^2\). \enspace Sind beide Terme immer gleich?" + antwort(2))
    H.sol("i)", "9 + 6 = 15 und 16: nicht gleich; (x + 1)² = x² + 2x + 1")
    H.add(kontrolle(["11", "25", "18", "36", "2", "7", r"6\(x^{3}\)", r"2\(x^{3}\)"], 105), r"\newpage")

    H.kopf("A", "Die Quadratwurzel: die Seite des Quadrats", "Die Wurzel ist die Umkehrung des Quadrierens: Ich kenne die Fläche und suche die Seite.", art="Brücke")
    H.add(erklaer(r"""Ein Quadrat hat 25 Kästchen. Wie lang ist eine Seite?\par\smallskip
5 \mal 5 = 25, also \textbf{\(\sqrt{25}\) = 5}.\par\medskip
\(\sqrt{2}\) liegt zwischen 1 und 2, denn \(1^2\) = 1 und \(2^2\) = 4. Genauer: 1,4 \mal 1,4 = 1,96 und 1,5 \mal 1,5 = 2,25.""", quadrat(5, u=0.45, flab="25"), lw="0.62"))
    TA = [(r"\(\sqrt{49}\)", "7"), (r"\(\sqrt{144}\)", "12"), (r"\(\sqrt{0{,}25}\)", "0,5"), (r"\(\sqrt{10\,000}\)", "100"), (r"\(\sqrt{30}\) liegt zwischen " + lz(0.6) + " und", "5 und 6"), (r"\(\sqrt{90}\) liegt zwischen " + lz(0.6) + " und", "9 und 10")]
    cells = []
    for i, (t, s) in enumerate(TA):
        cells.append(M(A(i, r"\textbf{%s} \enspace %s" % (t, lz(0.6) if "zwischen" in t else lz(1.6))))); H.sol(A(i, ""), s)
    H.add(zellen(cells, "7mm"))
    H.add(r"\par\vspace{5mm}\aufg{g)}Ein quadratischer Garten hat 64 m² Fläche. Wie viel Zaun braucht man rundherum?\par\smallskip" + kfeld(1.5) + antwort(1) + r"\newpage")
    H.sol("g)", "Seite √64 = 8 m, Umfang 4 · 8 = 32 m")

    H.kopf("B", "Exponentielles Wachstum", "Wächst etwas jedes Mal mit demselben Faktor, steht die Zeit in der Hochzahl.", art="Brücke")
    H.add(erklaer(r"""100 Bakterien verdoppeln sich jede Stunde.\par
Nach 1 Stunde: 100 \mal 2, \enspace nach 2 Stunden: 100 \mal \(2^2\),\par nach t Stunden: \textbf{100 \mal \(2^t\)}.\par\medskip
Bei 10\,\% Zinsen wächst das Geld jedes Jahr mit dem Faktor 1,1.""", baum(3, W=5.0, h=0.7), lw="0.5"))
    H.add(r"\aufg{1}Fülle die Tabelle aus. Was wächst schneller?\par\smallskip" + tab(["Stunden", "0", "1", "2", "3", "4", "5"], [[r"\textbf{+ 100}", "100", "", "", "", "", ""], [r"\textbf{\mal 2}", "100", "", "", "", "", ""]], w=1.75))
    H.sol("1)", "+100: 100, 200, 300, 400, 500, 600; ·2: 100, 200, 400, 800, 1600, 3200. Das Verdoppeln wächst schneller.")
    H.add(r"\par\vspace{4mm}\aufg{2}Lena legt 1000 € zu 10\,\% Zinsen an. Rechne Jahr für Jahr. Wie viel hat sie nach 3 Jahren?\par\smallskip" + kfeld(2.0) + antwort(1))
    H.sol("2)", "1100 €, 1210 €, 1331 €; denn 1000 · 1,1³ = 1331")
    H.add(r"\par\vspace{4mm}\aufg{3}Eine Seerose bedeckt einen Teich. Ihre Fläche verdoppelt sich jeden Tag. Nach 30 Tagen ist der Teich ganz bedeckt. Wann war er halb bedeckt?" + antwort(2) + r"\newpage")
    H.sol("3)", "nach 29 Tagen, denn am letzten Tag verdoppelt sich die Fläche noch einmal")
    H.finish()


# ------------------------------------------------------------------ PLUS
def plus():
    H = Heft(10, "kpo", 3, TIT, "Potenzen erforschen:\\\\Schachbrett, Endziffern, Falten bis zum Mond.", winkel(6, u=0.7),
             "Muster \\enspace·\\enspace Riesenzahlen \\enspace·\\enspace Begründen \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Für Kinder, die Potenzen sicher berechnen. Sie erleben, wie schnell Potenzen wachsen (Schachbrett, Falten), entdecken Muster (Endziffern, Quadratzahlen als Summe ungerader Zahlen) und begründen Vergleiche wie \(2^{10}\) und \(10^3\).\par\smallskip
\textbf{Zwischenschritte.} Tabellen werden Zeile für Zeile ausgefüllt; Begründungen enthalten ein \enquote{weil}. Taschenrechner nur dort, wo es ausdrücklich erlaubt ist.""")

    H.kopf(1, "Reiskörner auf dem Schachbrett", "Auf Feld 1 liegt 1 Korn, auf Feld 2 liegen 2, auf Feld 3 liegen 4: Auf jedem Feld doppelt so viele wie davor.")
    H.add(r"\aufg{1}Fülle die Tabelle aus.\par\smallskip" + tab(["Feld", "1", "2", "3", "4", "5", "6", "7", "8"], [[r"\textbf{Körner}", "1", "2", "4", "", "", "", "", ""], [r"\textbf{Potenz}", PO(2, 0), PO(2, 1), "", "", "", "", "", ""], [r"\textbf{bis hier}", "1", "3", "7", "", "", "", "", ""]], w=1.5))
    H.sol("1)", "1, 2, 4, 8, 16, 32, 64, 128; 2⁰ bis 2⁷; zusammen 1, 3, 7, 15, 31, 63, 127, 255")
    H.add(r"\par\vspace{4mm}\aufg{2}Wie viele Körner liegen auf Feld n? Schreibe als Potenz." + antwort(1))
    H.sol("2)", "2 hoch (n − 1)")
    H.add(r"\par\vspace{4mm}\aufg{3}Vergleiche die Zeile \enquote{bis hier} mit der Zeile \enquote{Körner}. Was fällt dir auf? Begründe." + antwort(2))
    H.sol("3)", "Die Summe bis Feld n ist immer 1 weniger als die Körner auf dem nächsten Feld: 2ⁿ − 1. Weil jedes Feld so viel trägt wie alle davor zusammen plus 1.")
    H.add(r"\par\vspace{4mm}\aufg{4}Ein Schachbrett hat 64 Felder. Wie viele Körner sind es auf dem ganzen Brett? Schreibe als Potenz. Schätze: Ist das mehr oder weniger als eine Milliarde? (Tipp: \(2^{10}\) ist ungefähr 1000.)" + antwort(2) + r"\newpage")
    H.sol("4)", "2⁶⁴ − 1, weit mehr als eine Milliarde: 2⁶⁰ ≈ 1000⁶ = 10¹⁸")

    H.kopf(2, "Endziffern von Potenzen", "Schreibe nur die letzte Ziffer auf. Es entsteht ein Muster.")
    rows = [[r"\textbf{%s}" % PO(b, "n")] + [""] * 8 for b in (2, 3, 7)]
    H.add(r"\aufg{1}Fülle die Endziffern aus (n = 1 bis 8).\par\smallskip" + tab(["n", "1", "2", "3", "4", "5", "6", "7", "8"], rows, w=1.2))
    H.sol("1)", "2ⁿ: 2, 4, 8, 6, 2, 4, 8, 6; 3ⁿ: 3, 9, 7, 1, 3, 9, 7, 1; 7ⁿ: 7, 9, 3, 1, 7, 9, 3, 1")
    H.add(r"\par\vspace{4mm}\aufg{2}Nach wie vielen Schritten wiederholt sich das Muster? Warum muss es sich wiederholen?" + antwort(2))
    H.sol("2)", "nach 4 Schritten; die letzte Ziffer hängt nur von der letzten Ziffer davor ab, also kehrt eine Endziffer wieder")
    for i, (t, s) in enumerate([("Welche Endziffer hat %s?" % PO(2, 100), "100 = 4 · 25: wie 2⁴, also 6"), ("Welche Endziffer hat %s?" % PO(3, 50), "50 = 4 · 12 + 2: wie 3², also 9"), ("Welche Endziffer hat %s?" % PO(7, 2026), "2026 = 4 · 506 + 2: wie 7², also 9")]):
        H.add(r"\par\vspace{3mm}\aufg{%d}%s" % (i + 3, t) + antwort(1)); H.sol("%d)" % (i + 3), s)
    H.add(r"\par\vspace{3mm}\aufg{6}Welche Basen haben immer dieselbe Endziffer, egal wie groß die Hochzahl ist?" + antwort(1) + r"\newpage")
    H.sol("6)", "Basen mit Endziffer 0, 1, 5 und 6")

    H.kopf(3, "Falten bis zum Mond", "Ein Blatt Papier ist 0,1 mm dick. Stell dir vor, du könntest es beliebig oft falten.")
    H.add(r"\begin{center}" + faltblatt(1, W=2.6, H=1.9) + r"\qquad" + faltblatt(2, W=2.6, H=1.9) + r"\qquad" + faltblatt(3, W=2.6, H=1.9) + r"\qquad" + faltblatt(4, W=2.6, H=1.9) + r"\end{center}")
    H.add(r"\aufg{1}Wie dick ist der Stapel nach n-mal Falten? Schreibe einen Term." + antwort(1))
    H.sol("1)", "0,1 mm · 2ⁿ")
    H.add(r"\par\vspace{3mm}\aufg{2}Nutze \(2^{10}\) = 1024. Wie dick ist der Stapel nach 10, nach 20 und nach 30 Faltungen? Gib passende Einheiten an.\par\smallskip" + kfeld(3.0))
    H.sol("2)", "10: 102,4 mm ≈ 10 cm; 20: ≈ 105 m; 30: ≈ 107 km")
    H.add(r"\par\vspace{3mm}\aufg{3}Der Mond ist etwa 384\,000 km entfernt. Nach wie vielen Faltungen würde der Stapel bis zum Mond reichen? (Taschenrechner erlaubt.)\par\smallskip" + kfeld(2.5) + antwort(1) + r"\newpage")
    H.sol("3)", "nach 42 Faltungen (2⁴¹ · 0,1 mm ≈ 220\\,000 km, 2⁴² · 0,1 mm ≈ 440\\,000 km)")

    H.kopf(4, "Wer ist größer?", "Vergleiche, ohne die großen Zahlen ganz auszurechnen, wo es geht.")
    T4 = [(PO(2, 5), PO(5, 2), "32 > 25"), (PO(3, 4), PO(4, 3), "81 > 64"), (PO(2, 4), PO(4, 2), "16 = 16"), (PO(2, 10), PO(10, 3), "1024 > 1000"), (PO(2, 30), PO(10, 9), "2³⁰ = (2¹⁰)³ > (10³)³ = 10⁹"), (PO(4, 10), PO(2, 20), "gleich: 4¹⁰ = (2²)¹⁰ = 2²⁰")]
    cells = []
    for i, (l, r, s) in enumerate(T4):
        cells.append(M(A(i, r"%s \enspace %s \enspace %s\par\smallskip Begründung: \linie\par\smallskip\linie" % (l, lz(0.7), r)))); H.sol(A(i, ""), s)
    H.add(r"\aufg{1}Setze <, > oder = ein.\par\medskip" + zellen(cells, "6mm"))
    H.add(r"\par\vspace{5mm}\aufg{2}Bei \(2^4\) = \(4^2\) sind Basis und Hochzahl vertauscht und das Ergebnis ist gleich. Finde ein weiteres Paar oder begründe, warum es schwer ist." + antwort(2))
    H.sol("2)", "Bei ganzen Zahlen gibt es nur 2 und 4. Sonst gewinnt meist die kleinere Basis mit der größeren Hochzahl, z.\\,B. 3⁵ = 243 > 5³ = 125.")
    H.add(r"\par\vspace{3mm}\aufg{3}Was ist größer: \(2^{100}\) oder \(100^2\)? Begründe ohne Taschenrechner." + antwort(2) + r"\newpage")
    H.sol("3)", "100² = 10\\,000 < 2¹⁴ = 16\\,384; 2¹⁰⁰ ist riesig (mehr als 10³⁰)")

    H.kopf(5, "Quadratzahlen aus Winkeln", "Das Quadrat ist aus Winkeln gebaut. Jeder Winkel hat 2 Kästchen mehr als der davor.")
    H.add(erklaer(r"""1 = \(1^2\)\par 1 + 3 = 4 = \(2^2\)\par 1 + 3 + 5 = 9 = \(3^2\)\par\medskip
Jeder neue Winkel macht das Quadrat um 1 breiter und um 1 höher.""", winkel(5, u=0.55), lw="0.55"))
    H.add(r"\aufg{1}Wie groß ist 1 + 3 + 5 + 7 + 9 + 11 + 13? Rechne nicht, sondern denke an das Quadrat." + antwort(1))
    H.sol("1)", "7 Winkel: 7² = 49")
    H.add(r"\par\vspace{3mm}\aufg{2}Die ersten 50 ungeraden Zahlen werden addiert. Welche Summe kommt heraus?" + antwort(1))
    H.sol("2)", "50² = 2500")
    H.add(r"\par\vspace{3mm}\aufg{3}Begründe am Bild: \(6^2\) − \(5^2\) = 11. Wie groß ist \(n^2\) − \((n-1)^2\)?" + antwort(2))
    H.sol("3)", "Der äußere Winkel hat 6 + 5 = 11 Kästchen; allgemein 2n − 1")
    H.add(r"\par\vspace{3mm}\aufg{4}Rechne aus und vergleiche: \enspace \(1^3\) + \(2^3\) \enspace und \enspace \((1 + 2)^2\); \enspace \(1^3\) + \(2^3\) + \(3^3\) \enspace und \enspace \((1 + 2 + 3)^2\). Was vermutest du für vier Summanden?\par\smallskip" + kfeld(2.0) + antwort(1) + r"\newpage")
    H.sol("4)", "9 = 9; 36 = 36; Vermutung: 1³ + 2³ + 3³ + 4³ = 10² = 100 (stimmt)")
    H.finish()


{1: basis, 2: standard, 3: plus}[LV]()
