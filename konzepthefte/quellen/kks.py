# Konzeptheft 9: Koordinatensystem und Vektor – Basis, Standard, Plus
from heftlib import *
import math

LV = int(os.environ.get("LEVEL", "1"))
TIT = "Koordinatensystem und Vektor"
def V(a, b): return r"\(\begin{pmatrix}%s\\%s\end{pmatrix}\)" % (nz(a).replace(",", "{,}"), nz(b).replace(",", "{,}"))
def P(n, x, y): return "%s(%s|%s)" % (n, nz(x), nz(y))


def basis():
    H = Heft(9, "kks", 1, TIT, "Jeder Punkt hat zwei Zahlen:\\\\erst nach rechts, dann nach oben.", koord(0, 6, 0, 4, u=1.1, pts=[(4, 3, "A(4|3)")], steps=[(0, 0, 4, 3)]),
             "Verstehen mit Bild \\enspace·\\enspace Üben mit Bild \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Das Koordinatensystem setzt den Zahlenstrahl in die Fläche fort: Ein Punkt hat zwei Zahlen, erst nach rechts (x), dann nach oben (y). Ein Pfeil (Vektor) ist eine Anweisung zum Verschieben: so weit nach rechts, so weit nach oben.\par\smallskip
\textbf{Merkhilfe.} \enquote{Erst gehen, dann springen}: erst auf dem Boden nach rechts, dann nach oben.\par\smallskip
\textbf{Zwischenschritte.} Beim Ablesen werden die beiden Wege einzeln aufgeschrieben. Beim Verschieben wird zu jeder Koordinate die Pfeilzahl addiert.\par\smallskip
\textbf{Häufige Fehler.} x und y werden vertauscht. Es werden Kästchen statt Linien gezählt.""")
    legende(H, r"""\begin{tabular}{@{}ll@{}}
\textbf{die x-Achse} & der Zahlenstrahl nach rechts\\
\textbf{die y-Achse} & der Zahlenstrahl nach oben\\
\textbf{der Ursprung} & der Punkt (0|0), wo die Achsen sich treffen\\
\textbf{die Koordinaten} & die zwei Zahlen eines Punktes, z.\,B. (4|3)\\
\textbf{der Pfeil, der Vektor} & sagt, wie weit nach rechts und nach oben verschoben wird\\
\end{tabular}""", "Der QR-Code öffnet das Konzept „Koordinatensystem und Vektor“ in den Seifferts Mathe-Werkzeugen.")

    H.kopf(1, "Punkte ablesen", "")
    H.add(erklaer(r"""Zwei Zahlenstrahlen: einer nach \textbf{rechts} (x-Achse), einer nach \textbf{oben} (y-Achse).\par\medskip
Punkt A: \enspace 4 nach rechts, dann 3 nach oben.\par
Ich schreibe \textbf{A(4|3)}. Die erste Zahl ist immer x.""", koord(0, 6, 0, 4, u=0.9, pts=[(4, 3, "A")], steps=[(0, 0, 4, 3)]), lw="0.5"))
    H.add(merke("Erst nach rechts, dann nach oben. Die erste Zahl sagt rechts, die zweite Zahl sagt oben."))
    pts = [(2, 3, "B"), (5, 1, "C"), (1, 4, "D"), (6, 2, "E")]
    H.add(jetztdu("Lies die Punkte ab. Schreibe erst den Weg, dann die Koordinaten.", [row(koord(0, 7, 0, 5, u=0.85, pts=[(x, y, n) for x, y, n in pts]), r"\par\smallskip ".join(r"%s: %s nach rechts, %s nach oben\par\smallskip\hspace*{5mm} %s(%s|%s)" % (n, lz(0.6), lz(0.6), n, lz(0.6), lz(0.6)) for x, y, n in pts), "0.45")], "4mm", spalten=1), r"\newpage")
    for x, y, n in pts: H.sol(n, P(n, x, y))
    H.add()
    U = [[(3, 2, "A"), (1, 5, "B"), (6, 4, "C")], [(0, 3, "D"), (4, 0, "E"), (5, 5, "F")]]
    cells = []
    for k, ps in enumerate(U):
        cells.append(A(k, r"\par " + row(koord(0, 6, 0, 5, u=0.8, pts=ps), r"\par\smallskip ".join(r"%s(%s|%s)" % (n, lz(0.7), lz(0.7)) for x, y, n in ps), "0.5")))
        H.sol(A(k, ""), ", ".join(P(n, x, y) for x, y, n in ps))
    cells.append(A(2, r"Achtung: Warum sind (2|5) und (5|2) verschiedene Punkte?\par\medskip (2|5) heißt: 2 nach rechts, 5 nach oben. (5|2) heißt: \linie"))
    H.sol(A(2, ""), "(2|5): 2 nach rechts, 5 nach oben. (5|2): 5 nach rechts, 2 nach oben. Die Reihenfolge zählt.")
    ueben(H, 1, "Punkte ablesen", "Schreibe die Koordinaten. Erst x, dann y.", cells, ["(3|2)", "(1|5)", "(6|4)", "(0|3)", "(4|0)", "(5|5)"], spalten=1)

    H.kopf(2, "Punkte eintragen", "")
    H.add(erklaer(r"""Ich trage \textbf{P(5|2)} ein:\par
Vom Ursprung 5 Schritte nach rechts. Dann 2 Schritte nach oben. Dort male ich einen Punkt.""", koord(0, 6, 0, 4, u=0.9, pts=[(5, 2, "P")], steps=[(0, 0, 5, 2)]), lw="0.5"))
    H.add(merke("Ich zeige mit dem Finger: erst rechts, dann hoch. Dann male ich den Punkt. Bei 0 gehe ich keinen Schritt: Der Punkt liegt dann auf einer Achse."))
    H.add(jetztdu("Trage ein: A(1|2), B(4|4), C(6|1), D(3|0).", [koord(0, 7, 0, 5, u=0.95)], "4mm", spalten=1), r"\newpage")
    H.sol("Jetzt du", "A(1|2), B(4|4), C(6|1), D(3|0) im Gitter")
    H.add()
    cells = [A(0, r"Trage ein und verbinde der Reihe nach: A(1|1), B(5|1), C(5|4), D(1|4), zurück zu A. Welche Figur entsteht?\par\smallskip " + koord(0, 7, 0, 5, u=0.8) + antwort(1)),
             A(1, r"Trage ein und verbinde: E(1|1), F(6|1), G(3|5), zurück zu E. Welche Figur ist es?\par\smallskip " + koord(0, 7, 0, 5, u=0.8) + antwort(1))]
    H.sol(A(0, ""), "Rechteck"); H.sol(A(1, ""), "Dreieck")
    ueben(H, 2, "Punkte eintragen", "Erst rechts, dann hoch. Verbinde mit dem Lineal.", cells, ["Rechteck", "Dreieck"], spalten=1)

    H.kopf(3, "Verschieben mit einem Pfeil", "")
    H.add(erklaer(r"""Der Pfeil sagt: \textbf{3 nach rechts, 1 nach oben}.\par
A(1|1) wird verschoben nach \textbf{A$'$(4|2)}.\par\medskip
Rechnen: \enspace x: 1 + 3 = 4, \enspace y: 1 + 1 = 2.""", koord(0, 6, 0, 4, u=0.9, pts=[(1, 1, "A"), (4, 2, "A$'$")], vec=[(1, 1, 4, 2, "")], steps=[(1, 1, 3, 1)]), lw="0.5"))
    H.add(merke("Ein Pfeil (Vektor) ist eine Anweisung: so weit nach rechts, so weit nach oben. Jeder Punkt wird gleich verschoben."))
    H.add(erklaer(r"""\textbf{So schreibt man den Pfeil:} Die obere Zahl sagt, wie weit nach rechts. Die untere Zahl sagt, wie weit nach oben.\par\smallskip
3 nach rechts, 1 nach oben: \enspace """ + V(3, 1) + r"""\par\smallskip
Nach links oder nach unten bekommt die Zahl ein Minus.\par 2 nach links, 1 nach unten: \enspace """ + V(-2, -1)))
    J = [((2, 1), (3, 2), "B"), ((0, 3), (4, 1), "C"), ((5, 0), (1, 3), "D")]
    cells = []
    for i, ((x, y), (a, b), n) in enumerate(J):
        cells.append(A(i, r"Verschiebe %s um %d nach rechts und %d nach oben.\par\smallskip x: %d + %d = %s, \enspace y: %d + %d = %s, \enspace %s$'$(%s|%s)" % (P(n, x, y), a, b, x, a, lz(0.7), y, b, lz(0.7), n, lz(0.6), lz(0.6))))
        H.sol(A(i, ""), P(n + "$'$", x + a, y + b))
    H.add(jetztdu("Rechne die neuen Koordinaten aus.", cells, "5mm", spalten=1), r"\newpage")
    cells = [A(0, r"Verschiebe das Dreieck A(1|1), B(3|1), C(1|3) um 4 nach rechts und 1 nach oben. Zeichne Pfeile und das neue Dreieck.\par\smallskip " + koord(0, 8, 0, 5, u=0.85, pts=[(1, 1, "A"), (3, 1, "B"), (1, 3, "C")]) + r"\par\smallskip A$'$(%s|%s) \enspace B$'$(%s|%s) \enspace C$'$(%s|%s)" % ((lz(0.6),) * 6)),
             A(1, r"Ein Punkt wurde verschoben: von (2|3) nach (6|4). Wie weit nach rechts? Wie weit nach oben?\par\smallskip %s nach rechts, %s nach oben" % (lz(0.7), lz(0.7)))]
    H.sol(A(0, ""), "A$'$(5|2), B$'$(7|2), C$'$(5|4)"); H.sol(A(1, ""), "4 nach rechts, 1 nach oben")
    ueben(H, 3, "Verschieben", "Jede Ecke wird gleich verschoben.", cells, ["(5|2)", "(7|2)", "(5|4)", "4", "1"], spalten=1)

    H.kopf(4, "Zwei Pfeile hintereinander", "")
    H.add(erklaer(r"""Erst \textbf{3 rechts, 1 hoch}. Dann \textbf{1 rechts, 2 hoch}.\par
Zusammen: 3 + 1 = \textbf{4 rechts}, 1 + 2 = \textbf{3 hoch}.\par\medskip
Ein einziger Pfeil schafft dasselbe: 4 nach rechts, 3 nach oben.""", koord(0, 5, 0, 4, u=0.95, vec=[(0, 0, 3, 1, ""), (3, 1, 4, 3, ""), (0, 0, 4, 3, "", True)]), lw="0.5"))
    H.add(merke("Bei zwei Pfeilen rechne ich die Schritte nach rechts zusammen und die Schritte nach oben zusammen."))
    J = [((2, 1), (3, 2)), ((4, 0), (1, 3)), ((1, 2), (2, 2)), ((3, 3), (2, 1))]
    cells = []
    for i, ((a, b), (c, d)) in enumerate(J):
        cells.append(M(A(i, r"\par Pfeil 1: \enspace %d nach rechts, %d nach oben\par Pfeil 2: \enspace %d nach rechts, %d nach oben\par\smallskip zusammen: \enspace %s rechts, %s hoch" % (a, b, c, d, lz(0.7), lz(0.7)))))
        H.sol(A(i, ""), "%d nach rechts, %d nach oben" % (a + c, b + d))
    H.add(jetztdu("Welcher eine Pfeil ersetzt beide?", cells, "6mm"), r"\newpage")
    cells = [A(0, r"Zeichne den ersten Pfeil ab (0|0): 2 rechts, 3 hoch. Der zweite Pfeil beginnt an seiner Spitze: 4 rechts, 1 hoch. Zeichne gestrichelt den einen Pfeil, der beide ersetzt.\par\smallskip " + koord(0, 7, 0, 5, u=0.85) + r"\par\smallskip Ein Pfeil: %s nach rechts, %s nach oben" % (lz(0.7), lz(0.7))),
             A(1, r"Schatzsuche: Start bei (0|0). Gehe 1 nach rechts, 2 nach oben. Dann 2 nach rechts, 0 nach oben. Dann 1 nach rechts, 3 nach oben. Wo ist der Schatz?\par\smallskip Schatz: (%s|%s)" % (lz(0.7), lz(0.7)))]
    H.sol(A(0, ""), "6 nach rechts, 4 nach oben"); H.sol(A(1, ""), "(4|5)")
    ueben(H, 4, "Zwei Pfeile hintereinander", "Rechne alle Schritte nach rechts zusammen. Rechne dann alle Schritte nach oben zusammen.", cells, ["6", "4", "(4|5)"], spalten=1)

    selbstcheck(H, [
        ("Punkte ablesen.", r"\adjustbox{valign=t}{" + koord(0, 4, 0, 3, u=0.45, pts=[(3, 2, "A")]) + r"} \ A(%s|%s)" % (lz(0.6), lz(0.6)), "A(3|2)"),
        ("Punkte eintragen.", r"\adjustbox{valign=t}{" + koord(0, 4, 0, 3, u=0.45) + r"} \ Trage B(1|3) und C(4|0) ein.", "B: 1 rechts, 3 hoch; C liegt auf der x-Achse bei 4"),
        ("Punkte verschieben.", r"(2|1), Pfeil 3 rechts 2 hoch: (%s|%s)" % (lz(0.6), lz(0.6)), "(5|3)"),
        ("zwei Pfeile zusammenfassen.", r"1 rechts 4 hoch und 2 rechts 1 hoch: %s nach rechts, %s nach oben" % (lz(0.6), lz(0.6)), "3 rechts, 5 hoch")])
    H.finish()


def standard():
    H = Heft(9, "kks", 2, TIT, "Koordinaten und Vektoren ohne Hilfen:\\\\vier Quadranten, Verschieben, Steigung, Länge.", koord(-3, 3, -2, 3, u=0.9, vec=[(-2, -1, 2, 1, "")], pts=[(-2, -1, ""), (2, 1, "")]),
             "Trainieren ohne Bild \\enspace·\\enspace Brücken zum Fachunterricht \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Koordinaten in allen vier Quadranten, Verschieben mit Vektoren, Addieren von Vektoren, Gegenvektor und Spiegeln an den Achsen werden rechnerisch trainiert. Die Brücken führen zu Steigung und Geraden, zur Länge eines Vektors (Pythagoras) und zum Mittelpunkt.\par\smallskip
\textbf{Schreibweise.} Punkte mit senkrechtem Strich P(3|1), Vektoren als Spalte \(\begin{pmatrix}3\\1\end{pmatrix}\).\par\smallskip
\textbf{Zwischenschritte.} Jede Koordinate wird einzeln gerechnet: x-Zeile und y-Zeile.""")
    H.kopf("", "Kurz und bündig: Koordinaten und Vektoren", "", art="Vorweg")
    H.add(erklaer(r"""\textbf{Punkt:} P(x|y), erst x (rechts/links), dann y (oben/unten)\par\smallskip
\textbf{Vektor:} %s heißt 3 nach rechts, 1 nach unten\par\smallskip
\textbf{Verschieben:} P(2|5) mit %s: \enspace (2 + 3 | 5 + (−1)) = P$'$(5|4)\par\smallskip
\textbf{Vektor zwischen zwei Punkten:} von A(1|2) nach B(4|6): %s\par\smallskip
\textbf{Addieren:} %s + %s = %s""" % (V(3, -1), V(3, -1), V(3, 4), V(2, 1), V(1, 3), V(3, 4))))
    H.add(merke("Ich rechne x und y immer getrennt. Den Vektor von A nach B erhalte ich mit Ende minus Anfang."))
    H.add(qr_box("Der QR-Code öffnet das Konzept „Koordinatensystem und Vektor“ in den Seifferts Mathe-Werkzeugen."), r"\newpage")

    H.kopf(1, "Vier Quadranten", "Links von der y-Achse ist x negativ, unter der x-Achse ist y negativ. Die Viertel heißen I (oben rechts), II (oben links), III (unten links) und IV (unten rechts).")
    pts = [(3, 2, "A"), (-4, 1, "B"), (-2, -3, "C"), (1, -2, "D"), (0, -4, "E"), (-5, 0, "F")]
    H.add(r"\aufg{1}Lies die Punkte ab.\par\smallskip" + row(koord(-6, 5, -5, 4, u=0.62, pts=pts), r"\par\smallskip ".join(r"%s(%s|%s)" % (n, lz(0.8), lz(0.8)) for x, y, n in pts), "0.62"))
    H.sol("1)", ", ".join(P(n, x, y) for x, y, n in pts))
    H.add(r"\par\vspace{5mm}\aufg{2}Trage ein: G(2|$-$4), H($-$3|3), I($-$1|$-$1), J(4|0). In welchem Viertel (Quadrant) liegt jeder Punkt?\par\smallskip" + koord(-6, 5, -5, 4, u=0.62) + antwort(1) + r"\newpage")
    H.sol("2)", "G: unten rechts (IV), H: oben links (II), I: unten links (III), J: auf der x-Achse")

    H.einstieg("weg")
    H.kopf(2, "Verschieben mit Vektoren", "Zu jeder Koordinate wird die passende Vektorzahl addiert.")
    T2 = [((2, 5), (3, -1)), ((-4, 2), (5, 3)), ((1, -3), (-2, 4)), ((0, 0), (-3, -2)), ((-2, -2), (2, 2)), ((3.5, 1), (-1.5, 2.5))]
    cells = []
    for i, ((x, y), (a, b)) in enumerate(T2):
        cells.append(M(A(i, r"%s mit %s:\par\smallskip x: %s \enspace y: %s\par\smallskip P$'$ = (%s|%s)" % (P("P", de(x), de(y)), V(de(a), de(b)), lz(1.6), lz(1.6), lz(0.8), lz(0.8)))))
        H.sol(A(i, ""), "P$'$(%s|%s)" % (nz(de(x + a)), nz(de(y + b))))
    H.add(r"\aufg{1}Verschiebe. Schreibe die x-Rechnung und die y-Rechnung.\par\medskip" + zellen(cells, "8mm"))
    T2b = [((1, 2), (4, 6)), ((-3, 1), (2, -2)), ((5, -1), (0, 3)), ((-2, -4), (-6, -1))]
    cells = []
    for i, ((x1, y1), (x2, y2)) in enumerate(T2b):
        cells.append(M(A(i, r"von %s nach %s: \enspace %s" % (P("A", x1, y1), P("B", x2, y2), V(r"\square", r"\square")))))
        H.sol(A(i, ""), V(x2 - x1, y2 - y1))
    H.add(r"\par\vspace{6mm}\aufg{2}Welcher Vektor führt von A nach B? Rechne Ende minus Anfang.\par\medskip" + zellen(cells, "7mm") + r"\newpage")

    import langsam; leer = langsam.V("", "")
    H.einstieg("rechnen", (r"a) %s + %s = %s \qquad b) 2 \mal %s = %s \qquad c) Rückweg zu %s: \enspace %s" % (V(2, 5), V(3, -1), leer, V(4, -3), leer, V(4, -3), leer), "a) %s; b) %s; c) %s" % (V(5, 4), V(8, -6), V(-4, 3))))
    H.kopf(3, "Vektoren addieren und umkehren", "Addieren: x-Zahlen addieren, y-Zahlen addieren. Der Gegenvektor zeigt genau zurück.")
    T3 = [((2, 1), (1, 3)), ((4, -2), (-1, 5)), ((-3, 2), (-2, -4)), ((0, 5), (3, -5)), ((1.5, 2), (2.5, -0.5)), ((-6, 1), (6, -1))]
    cells = []
    for i, ((a, b), (c, d)) in enumerate(T3):
        cells.append(M(A(i, r"%s + %s = %s" % (V(de(a), de(b)), V(de(c), de(d)), V(r"\square", r"\square")))))
        H.sol(A(i, ""), V(de(a + c), de(b + d)))
    H.add(r"\aufg{1}Addiere.\par\medskip" + zellen(cells, "7mm"))
    H.add(r"\par\vspace{6mm}\aufg{2}Gib den Gegenvektor an: \enspace %s, \enspace %s, \enspace %s. Was ergibt Vektor + Gegenvektor?" % (V(3, 2), V(-1, 4), V(0, -5)) + antwort(2))
    H.sol("2)", V(-3, -2) + ", " + V(1, -4) + ", " + V(0, 5) + "; Vektor + Gegenvektor = " + V(0, 0) + ": Man kommt zurück zum Start.")
    H.add(r"\par\vspace{6mm}\aufg{3}Gegeben ist ein Viereck ABCD mit A(1|1), B(5|2), C(6|5). Der Vektor von A nach B ist gleich dem Vektor von D nach C. Wo liegt D? Welche Figur ist es?" + antwort(2) + r"\newpage")
    H.sol("3)", "Vektor von A nach B: " + V(4, 1) + ". D liegt um " + V(4, 1) + " vor C, also D(2|4). Ein Parallelogramm.")

    H.kopf(4, "Spiegeln an den Achsen", "Beim Spiegeln an einer Achse ändert sich das Vorzeichen einer Koordinate.")
    T4 = [((3, 2), "x"), ((3, 2), "y"), ((-4, 1), "x"), ((-4, 1), "y"), ((2, -5), "x"), ((0, 3), "y")]
    cells = []
    for i, ((x, y), ax) in enumerate(T4):
        cells.append(M(A(i, r"%s an der %s-Achse: \enspace (%s|%s)" % (P("P", x, y), ax, lz(0.8), lz(0.8)))))
        H.sol(A(i, ""), "(%s|%s)" % ((nz(x), nz(-y)) if ax == "x" else (nz(-x), nz(y))))
    H.add(r"\aufg{1}Spiegle. Prüfe mit einer Skizze.\par\medskip" + zellen(cells, "7mm") + r"\par\smallskip" + koord(-5, 5, -5, 4, u=0.55))
    H.add(r"\par\vspace{4mm}\aufg{2}Welche Koordinate ändert sich beim Spiegeln an der x-Achse? Warum?" + antwort(2) + r"\newpage")
    H.sol("2)", "y wechselt das Vorzeichen, x bleibt: Der Punkt springt gleich weit auf die andere Seite der x-Achse.")

    H.kopf("A", "Steigung und Geraden", "Auf einer Geraden passt überall dasselbe Steigungsdreieck. Seine Seiten entsprechen dem Vektor von einem Punkt zum nächsten.", art="Brücke")
    H.add(erklaer(r"""\textbf{y = 2x + 1}: 1 nach rechts, 2 nach oben. \par Steigung m = 2 : 1 = 2.\par
Die Gerade schneidet die y-Achse bei 1.\par\smallskip
Steigung aus zwei Punkten: Höhenunterschied geteilt durch Seitenunterschied, m = (y\textsubscript{2} $-$ y\textsubscript{1}) : (x\textsubscript{2} $-$ x\textsubscript{1})""", koord(-1, 3, -1, 6, u=0.75, curve=(lambda t: 2 * t + 1, "breiteD"), steps=[(1, 3, 1, 2)]).replace(r"max width=\linewidth", r"max width=\linewidth,max height=42mm"), lw="0.62"))
    TA = [((1, 2), (3, 6)), ((0, 5), (2, 1)), ((-2, -1), (2, 1)), ((1, 4), (4, 4))]
    cells = []
    for i, ((x1, y1), (x2, y2)) in enumerate(TA):
        m = (y2 - y1) / (x2 - x1)
        cells.append(M(A(i, r"%s und %s:\par\smallskip Vektor %s, \enspace m = %s" % (P("A", x1, y1), P("B", x2, y2), V(r"\square", r"\square"), lz(1.0)))))
        H.sol(A(i, ""), "%s, m = %s" % (V(x2 - x1, y2 - y1), nz(de(m))))
    H.add(r"\aufg{1}Bestimme den Vektor von A nach B und die Steigung.\par\medskip" + zellen(cells, "7mm"))
    H.add(r"\par\vspace{5mm}\aufg{2}Zeichne y = $-$x + 4 und y = 0,5x + 1. Wo schneiden sie sich?\par\smallskip" + koord(-1, 6, 0, 5, u=0.6).replace(r"max width=\linewidth", r"max width=\linewidth,max height=52mm") + antwort(1) + r"\newpage")
    H.sol("2)", "−x + 4 = 0,5x + 1: x = 2, y = 2; Schnittpunkt (2|2)")

    H.kopf("B", "Länge eines Vektors", "Der Vektor ist die schräge Seite eines rechtwinkligen Dreiecks. Satz des Pythagoras.", art="Brücke")
    H.add(erklaer(r"""\textbf{%s}: Länge = $\sqrt{3^2 + 4^2}$ = $\sqrt{25}$ = 5""" % V(3, 4), koord(0, 4, 0, 4, u=0.7, steps=[(0, 0, 3, 4)], vec=[(0, 0, 3, 4, "5")]), lw="0.6"))
    TB = [(6, 8), (5, 12), (1, 1), (-3, 4), (2, 5), (8, -15)]
    cells = []
    for i, (a, b) in enumerate(TB):
        L = math.sqrt(a * a + b * b)
        cells.append(M(A(i, r"%s: \enspace $\sqrt{\square^2 + \square^2}$ = %s" % (V(a, b), lz(1.4)))))
        H.sol(A(i, ""), "√(%d + %d) %s %s" % (a * a, b * b, "≈" if L != int(L) else "=", de(round(L, 2)) if L != int(L) else str(int(L))))
    H.add(r"\aufg{1}Berechne die Länge (auf zwei Nachkommastellen gerundet).\par\medskip" + zellen(cells, "7mm"))
    H.add(r"\par\vspace{5mm}\aufg{2}Wie weit liegen A(1|2) und B(7|10) auseinander?" + antwort(1) + r"\newpage")
    H.sol("2)", "Vektor " + V(6, 8) + ", Länge 10")

    H.kopf("C", "Mittelpunkt einer Strecke", "Der Mittelpunkt liegt auf halbem Weg: Anfang plus die Hälfte des Vektors.", art="Brücke")
    H.add(erklaer(r"""\textbf{A(1|2), B(5|4)}\par
Ganzer Weg von A nach B: \enspace """ + V("5 − 1", "4 − 2") + " = " + V(4, 2) + r"""\par\smallskip
Halber Weg: \enspace """ + V(2, 1) + r"""\par\smallskip
Von A aus den halben Weg gehen: 1 + 2 = 3 und 2 + 1 = 3. \enspace \textbf{M(3|3)}""", koord(0, 6, 0, 5, u=0.7, vec=[(1, 2, 5, 4, "")], pts=[(1, 2, "A", "below"), (3, 3, "M", "above"), (5, 4, "B", "above")]), lw="0.58"))
    TC = [((2, 1), (8, 5)), ((-4, 3), (2, -1)), ((0, 0), (5, 7)), ((-3, -6), (-1, 2))]
    cells = []
    for i, ((x1, y1), (x2, y2)) in enumerate(TC):
        cells.append(M(A(i, r"%s, %s:\par\smallskip halber Vektor %s, \enspace M(%s|%s)" % (P("A", x1, y1), P("B", x2, y2), V(r"\square", r"\square"), lz(0.8), lz(0.8)))))
        H.sol(A(i, ""), "M(%s|%s)" % (nz(de((x1 + x2) / 2)), nz(de((y1 + y2) / 2))))
    H.add(zellen(cells, "8mm"))
    H.add(r"\par\vspace{5mm}\aufg{e)} Zeige: Der Mittelpunkt ist auch ((x\textsubscript{1} + x\textsubscript{2}) : 2 | (y\textsubscript{1} + y\textsubscript{2}) : 2)." + antwort(2) + r"\newpage")
    H.sol("e)", r"x\textsubscript{1} + (x\textsubscript{2} − x\textsubscript{1}) : 2 = (x\textsubscript{1} + x\textsubscript{2}) : 2, für y genauso")
    H.finish()


def plus():
    H = Heft(9, "kks", 3, TIT, "Vektoren erforschen:\\\\Parallelogramme, Strecken, Graphen und Raum.", koord(0, 5, 0, 4, u=0.9, vec=[(0, 0, 3, 1, ""), (0, 0, 1, 2, ""), (3, 1, 4, 3, "", True), (1, 2, 4, 3, "", True)]),
             "Parallelogramme \\enspace·\\enspace Strecken \\enspace·\\enspace Raum \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Für Kinder, die sicher mit Koordinaten und Vektoren rechnen. Sie finden fehlende Ecken, vervielfachen Vektoren, verschieben Graphen, rechnen im Raum mit drei Koordinaten und lösen Wegaufgaben.\par\smallskip
\textbf{Zwischenschritte.} Jede Lösung mit Vektorrechnung und Skizze.""")
    H.kopf(1, "Die vierte Ecke", "Bei einem Parallelogramm sind gegenüberliegende Seiten gleiche Vektoren.")
    T1 = [((1, 1), (5, 2), (6, 5)), ((-2, 0), (3, -1), (4, 3)), ((0, 0), (4, 0), (5, 3))]
    for i, (a, b, c) in enumerate(T1):
        d = (a[0] + c[0] - b[0], a[1] + c[1] - b[1])
        H.add(r"\aufg{%d}A%s, B%s, C%s. Finde D so, dass ABCD ein Parallelogramm ist.\par\smallskip" % (i + 1, "(%s|%s)" % (nz(a[0]), nz(a[1])), "(%s|%s)" % (nz(b[0]), nz(b[1])), "(%s|%s)" % (nz(c[0]), nz(c[1]))) + row(koord(-3, 7, -1, 5, u=0.55).replace(r"max width=\linewidth", r"max width=0.86\linewidth"), r"\par\medskip Vektor von B nach C: \enspace %s\par\medskip D(%s|%s)" % (V(r"\square", r"\square"), lz(0.8), lz(0.8)), "0.55") + r"\par\vspace{1mm}")
        H.sol("%d)" % (i + 1), "Verschiebe A um den Vektor von B nach C: D(%s|%s)" % (nz(d[0]), nz(d[1])))
    H.weiter(); H.add(r"\aufg{4}Zu drei Punkten A, B, C gibt es drei verschiedene Parallelogramme. Finde alle drei vierten Ecken für A(0|0), B(4|0), C(1|3).\par\smallskip" + koord(-4, 6, -3, 4, u=1.0)+ antwort(1) + r"\newpage")
    H.sol("4)", "(−3|3), (5|3), (3|−3)")
    H.kopf(2, "Vektoren strecken", "2 \\mal{} \\(\\begin{pmatrix}3\\\\1\\end{pmatrix}\\) = \\(\\begin{pmatrix}6\\\\2\\end{pmatrix}\\): doppelt so lang, gleiche Richtung.")
    H.add(erklaer(r"""Mal 2: Du gehst den Weg zweimal hintereinander.\par\smallskip
Mal $-$1: Du gehst den Weg zurück. \enspace $-$1 \mal """ + V(3, 1) + " = " + V(-3, -1) + r"""\par\smallskip
Zwei Vektoren zeigen in dieselbe oder genau in die Gegenrichtung, wenn der eine ein Vielfaches des anderen ist.""", koord(0, 7, 0, 3, u=0.7, vec=[(0, 1, 6, 3, "", True), (0, 0, 3, 1, "")]), lw="0.5"))
    H.add(r"\aufg{1}Berechne 3 \mal %s, \enspace $-$2 \mal %s, \enspace 0,5 \mal %s. Was bedeutet das Minus?" % (V(2, -1), V(1, 4), V(6, 8)) + antwort(2) + r"\par\vspace{3mm}")
    H.sol("1)", V(6, -3) + "; " + V(-2, -8) + "; " + V(3, 4) + ". Minus: Der Vektor zeigt in die Gegenrichtung.")
    H.add(r"\aufg{2}Liegen A(1|1), B(3|4) und C(7|10) auf einer Geraden? Vergleiche den Vektor von A nach B mit dem Vektor von A nach C.\par\smallskip" + kfeld(2.0) + antwort(1) + r"\par\vspace{3mm}")
    H.sol("2)", "von A nach B: " + V(2, 3) + ", von A nach C: " + V(6, 9) + " = 3 · " + V(2, 3) + ": ja, auf einer Geraden")
    H.add(r"\aufg{3}Teile die Strecke von A(1|2) nach B(10|8) in drei gleiche Teile. Gib die Teilungspunkte an.\par\smallskip" + kfeld(2.0) + antwort(1) + r"\newpage")
    H.sol("3)", "von A nach B: " + V(9, 6) + ", ein Drittel " + V(3, 2) + ": (4|4) und (7|6)")
    H.kopf(3, "Graphen verschieben", "Wird ein Graph um den Vektor \\(\\begin{pmatrix}d\\\\e\\end{pmatrix}\\) verschoben, wird aus y = x² die Gleichung y = (x $-$ d)² + e.")
    T3 = [((2, 1), "y = (x − 2)² + 1"), ((-3, 0), "y = (x + 3)²"), ((0, -4), "y = x² − 4"), ((1, -2), "y = (x − 1)² − 2")]
    cells = []
    for i, ((d, e), s) in enumerate(T3):
        cells.append(M(A(i, r"Normalparabel um %s:\par\smallskip y = \linie\par\smallskip Scheitel (%s|%s)" % (V(d, e), lz(0.8), lz(0.8)))))
        H.sol(A(i, ""), "%s, Scheitel (%s|%s)" % (s, nz(d), nz(e)))
    H.add(r"\aufg{1}Schreibe die Gleichung und den Scheitelpunkt (tiefster Punkt) auf.\par\medskip" + zellen(cells, "8mm"))
    H.add(r"\par\vspace{5mm}\aufg{2}Zeichne y = x² und y = (x $-$ 2)² + 1. Zeichne den Verschiebungsvektor vom Scheitel zum Scheitel.\par\smallskip" + koord(-3, 5, -1, 6, u=0.55) + r"\par\vspace{2mm}")
    H.sol("2)", "(Gitter bis y = 6; die Parabel geht darüber hinaus.) Vektor " + V(2, 1) + " von (0|0) nach (2|1)")
    H.add(r"\aufg{3}Warum steht bei einer Verschiebung nach rechts ein Minus in der Klammer?" + antwort(2) + r"\newpage")
    H.sol("3)", "Der neue Graph hat bei x = 2 den Wert, den der alte bei x = 0 hatte. Also muss man x − 2 einsetzen.")
    H.einstieg("raum")
    H.kopf(4, "Vektoren im Raum", "Im Raum kommt eine dritte Achse dazu. Ein Punkt hat drei Koordinaten: P(x|y|z).")
    H.add(erklaer(r"""Ein Würfel mit Kantenlänge 2 steht in der Ecke: Eine Ecke ist (0|0|0), die gegenüberliegende Ecke ist (2|2|2).\par
Vektoren haben drei Zahlen, z.\,B. \(\begin{pmatrix}2\\0\\1\end{pmatrix}\). Die Länge: $\sqrt{x^2 + y^2 + z^2}$."""))
    H.add(r"\aufg{1}Gib alle 8 Ecken des Würfels an.\par\smallskip" + kfeld(2.5) + r"\par\vspace{3mm}")
    H.sol("1)", "(0|0|0), (2|0|0), (0|2|0), (0|0|2), (2|2|0), (2|0|2), (0|2|2), (2|2|2)")
    H.add(r"\aufg{2}Wie lang ist die Raumdiagonale von (0|0|0) nach (2|2|2)? Wie lang ist die Flächendiagonale von (0|0|0) nach (2|2|0)?\par\smallskip" + kfeld(2.5) + antwort(1) + r"\par\vspace{3mm}")
    H.sol("2)", "Raumdiagonale √12 ≈ 3,46; Flächendiagonale √8 ≈ 2,83")
    H.add(r"\aufg{3}Eine Drohne startet bei (0|0|0), fliegt 30 m nach Osten (x), 40 m nach Norden (y) und steigt 50 m (z). Wie weit ist sie vom Start entfernt?\par\smallskip" + kfeld(2.0) + antwort(1) + r"\newpage")
    H.sol("3)", "√(900 + 1600 + 2500) = √5000 ≈ 70,7 m")
    H.kopf(5, "Offene Aufgaben", "Mehrere Lösungen sind möglich.")
    H.add(r"\aufg{1}Ein Roboter kennt nur die Befehle %s und %s. Wie kommt er von (0|0) nach (7|5)? Gibt es mehrere Wege? Wie viele Befehle braucht er mindestens?\par\smallskip" % (V(2, 1), V(1, 2)) + kfeld(4.0) + antwort(1) + r"\par\vspace{3mm}")
    H.sol("1)", "3 · " + V(2, 1) + " + 1 · " + V(1, 2) + " = " + V(7, 5) + ": 4 Befehle, Reihenfolge beliebig (4 verschiedene Wege).")
    H.add(r"\aufg{2}Zeichne ein eigenes Bild aus mindestens 8 Punkten im Koordinatensystem. Schreibe die Punkte als Liste, damit jemand anderes es nachzeichnen kann.\par\smallskip" + koord(-6, 6, -4, 5, u=0.6) + r"\newpage")
    H.sol("2)", "individuell")
    H.finish()


{1: basis, 2: standard, 3: plus}[LV]()
