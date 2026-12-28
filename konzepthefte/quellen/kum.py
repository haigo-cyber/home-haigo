# Konzeptheft 5: Umkehraufgabe – Basis, Standard, Plus
from heftlib import *

LV = int(os.environ.get("LEVEL", "1"))
TIT = "Umkehraufgabe"
MI = "$-$"


def basis():
    H = Heft(5, "kum", 1, TIT, "Jede Rechnung rückwärts gehen:\\\\Probe machen, Lücken füllen.", umkehr("7", "+ 5", "12", "$-$ 5"),
             "Verstehen mit Bild \\enspace·\\enspace Üben mit Bild \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Zu jeder Rechnung gibt es eine Umkehrung: Plus und Minus, Mal und Geteilt. Damit lösen Kinder Platzhalteraufgaben, machen die Probe und rechnen rückwärts in kleinen Rechenketten.\par\smallskip
\textbf{Bild.} Der Pfeil oben geht hin, der Pfeil unten geht zurück. Die Kinder schreiben immer beide Pfeile.\par\smallskip
\textbf{Zwischenschritte.} Bei Platzhalteraufgaben wird die Umkehraufgabe aufgeschrieben, bevor das Ergebnis eingetragen wird.\par\smallskip
\textbf{Häufige Fehler.} Bei 15 = $\square$ + 6 wird 21 gerechnet. Bei Rechenketten wird die Reihenfolge rückwärts nicht umgedreht.""")
    legende(H, r"""\begin{tabular}{@{}ll@{}}
\textbf{die Umkehraufgabe} & die Rechnung, die zurück zum Anfang führt\\
\textbf{die Probe} & mit der Umkehraufgabe prüfen, ob das Ergebnis stimmt\\
\textbf{der Platzhalter} & das leere Kästchen in einer Aufgabe\\
\textbf{die Rechenkette} & mehrere Rechnungen hintereinander\\
\end{tabular}""", "Der QR-Code öffnet das Konzept „Umkehraufgabe“ in den Seifferts Mathe-Werkzeugen.")

    def pfeil(a, op, b, inv, leer):
        return umkehr(a, op, b, inv, leer=leer)

    # 1
    H.kopf(1, "Plus und Minus gehören zusammen", "")
    H.add(erklaer(r"""\textbf{7 + 5 = 12}\par Der Pfeil oben geht hin: plus 5.\par
Der Pfeil unten geht zurück: \textbf{12 $-$ 5 = 7}.\par\medskip
Minus 5 macht plus 5 wieder rückgängig.""", umkehr("7", "+ 5", "12", "$-$ 5"), lw="0.5"))
    H.add(merke("Minus ist die Umkehrung von Plus. Plus ist die Umkehrung von Minus."))
    J = [(6, 4), (9, 3), (8, 7), (5, 6)]
    cells = []
    for i, (a, b) in enumerate(J):
        cells.append(M(A(i, umkehr(str(a), "+ %d" % b, "", "", leer=("b", "rueck")) + r"\par\smallskip %d + %d = %s \enspace und \enspace %s %s %d = %d" % (a, b, lz(0.9), lz(0.9), MI, b, a))))
        H.sol(A(i, ""), "%d + %d = %d und %d − %d = %d" % (a, b, a + b, a + b, b, a))
    H.add(jetztdu("Fülle das Bild aus. Schreibe beide Aufgaben.", cells, "5mm"), r"\newpage")
    U = [(12, 4), (7, 8), (15, 5), (9, 9), (13, 6), (6, 11)]
    cells = []
    for i, (a, b) in enumerate(U):
        cells.append(M(A(i, umkehr(str(a), "+ %d" % b, "", "", leer=("b", "rueck"), flach=True) + r"\par\smallskip Hin: \hspace*{6.4mm}%s\par\smallskip Zurück: %s" % (lz(4.2), lz(4.2)))))
        H.sol(A(i, ""), "%d + %d = %d; %d − %d = %d" % (a, b, a + b, a + b, b, a))
    ueben(H, 1, "Plus und Minus", "Fülle das Bild aus. Schreibe die Aufgabe hin und die Aufgabe zurück.", cells, [str(a + b) for a, b in U])

    # 2
    H.kopf(2, "Lücken füllen mit der Umkehraufgabe", "")
    H.add(erklaer(r"""\textbf{$\square$ + 6 = 15}. Welche Zahl fehlt?\par
Ich gehe zurück: \textbf{15 $-$ 6 = 9}.\par\medskip
Probe: 9 + 6 = 15. Stimmt!""", umkehr("", "+ 6", "15", "$-$ 6", leer=("a",)), lw="0.5"))
    H.add(merke("Fehlt die erste Zahl, rechne ich rückwärts mit der Umkehraufgabe. Dann mache ich die Probe."))
    J = [("+", 7, 13), ("+", 9, 17), ("−", 4, 8), ("−", 6, 9)]
    cells = []
    for i, (op, b, c) in enumerate(J):
        x = c - b if op == "+" else c + b
        o, io = ("+", MI) if op == "+" else (MI, "+")
        cells.append(M(A(i, r"%s %s %d = %d\par\smallskip Zurück: %d %s %d = %s\par\smallskip Probe: %s %s %d = %d" % (lz(0.9), o, b, c, c, io, b, lz(0.9), lz(0.9), o, b, c))))
        H.sol(A(i, ""), "%d %s %d = %d; Probe %d %s %d = %d" % (c, "−" if op == "+" else "+", b, x, x, op, b, c))
    H.add(jetztdu("Rechne zurück und mache die Probe.", cells, "6mm"), r"\newpage")
    U = [("+", 8, 15), ("+", 25, 40), ("−", 7, 6), ("−", 30, 45), ("+", 14, 50), ("−", 9, 21)]
    cells = []
    for i, (op, b, c) in enumerate(U):
        x = c - b if op == "+" else c + b
        o = "+" if op == "+" else MI
        cells.append(M(A(i, umkehr("", "%s %d" % (o, b), str(c), "", leer=("a", "rueck"), flach=True) + r"\par\smallskip Zurück: %s\par\smallskip Probe: \hspace*{2.2mm}%s" % (lz(4.2), lz(4.2)))))
        H.sol(A(i, ""), "Zurück: %d %s %d = %d; Probe: %d %s %d = %d" % (c, "−" if op == "+" else "+", b, x, x, op, b, c))
    ueben(H, 2, "Lücken füllen", "Schreibe an den unteren Pfeil, wie du zurück rechnest. Rechne dann.", cells, [str(c - b if op == "+" else c + b) for op, b, c in U])

    # 3
    H.kopf(3, "Mal und Geteilt gehören zusammen", "")
    H.add(erklaer(r"""\textbf{4 \mal 3 = 12}\par Zurück: \textbf{12 : 3 = 4}.\par\medskip
Geteilt durch 3 macht mal 3 wieder rückgängig.""", umkehr("4", "\\mal 3", "12", ": 3"), lw="0.5"))
    H.add(merke("Geteilt ist die Umkehrung von Mal. Zu jeder Malaufgabe gehört eine Geteiltaufgabe."))
    J = [(5, 4), (6, 3), (7, 5), (8, 2)]
    cells = []
    for i, (a, b) in enumerate(J):
        cells.append(M(A(i, umkehr(str(a), "\\mal %d" % b, "", "", leer=("b", "rueck")) + r"\par\smallskip %d \mal %d = %s \enspace und \enspace %s : %d = %d" % (a, b, lz(0.9), lz(0.9), b, a))))
        H.sol(A(i, ""), "%d · %d = %d und %d : %d = %d" % (a, b, a * b, a * b, b, a))
    H.add(jetztdu("Fülle das Bild aus. Schreibe beide Aufgaben.", cells, "5mm"), r"\newpage")
    U = [(6, 6), (9, 4), (3, 8), (7, 7), (5, 9), (8, 6)]
    cells = []
    for i, (a, b) in enumerate(U):
        cells.append(M(A(i, umkehr(str(a), "\\mal %d" % b, "", "", leer=("b", "rueck"), flach=True) + r"\par\smallskip Hin: \hspace*{6.4mm}%s\par\smallskip Zurück: %s" % (lz(4.2), lz(4.2)))))
        H.sol(A(i, ""), "%d · %d = %d; %d : %d = %d" % (a, b, a * b, a * b, b, a))
    ueben(H, 3, "Mal und Geteilt", "Fülle das Bild aus. Schreibe die Aufgabe hin und die Aufgabe zurück.", cells, [str(a * b) for a, b in U])

    # 4
    H.kopf(4, "Lücken beim Mal und Geteilt", "")
    H.add(erklaer(r"""\textbf{$\square$ \mal 6 = 42}. Welche Zahl fehlt?\par
Ich gehe zurück: \textbf{42 : 6 = 7}.\par\medskip
Probe: 7 \mal 6 = 42. Stimmt!""", umkehr("", "\\mal 6", "42", ": 6", leer=("a",)), lw="0.5"))
    H.add(merke("Fehlt eine Zahl beim Malnehmen, teile ich. Fehlt beim Teilen die erste Zahl, nehme ich mal (\\mbox{□ : 6 = 7}, also 7 \\mal 6). Fehlt die zweite Zahl, teile ich (\\mbox{42 : □ = 6}, also 42 : 6)."))
    J = [("*", 5, 35), ("*", 8, 48), (":", 3, 9), (":", 7, 6)]
    cells = []
    for i, (op, b, c) in enumerate(J):
        x = c // b if op == "*" else c * b
        o, io = ("\\mal", ":") if op == "*" else (":", "\\mal")
        cells.append(M(A(i, r"%s %s %d = %d\par\smallskip Zurück: %d %s %d = %s\par\smallskip Probe: %s %s %d = %d" % (lz(0.9), o, b, c, c, io, b, lz(0.9), lz(0.9), o, b, c))))
        H.sol(A(i, ""), "%d %s %d = %d; Probe %d %s %d = %d" % (c, ":" if op == "*" else "·", b, x, x, "·" if op == "*" else ":", b, c))
    H.add(jetztdu("Rechne zurück und mache die Probe.", cells, "6mm"), r"\newpage")
    U = [("*", 4, 36), ("*", 9, 63), (":", 5, 8), (":", 6, 7), ("*", 7, 56), (":", 8, 4)]
    cells = []
    for i, (op, b, c) in enumerate(U):
        x = c // b if op == "*" else c * b
        o = "\\mal" if op == "*" else ":"
        cells.append(M(A(i, umkehr("", "%s %d" % (o, b), str(c), "", leer=("a", "rueck"), flach=True) + r"\par\smallskip Zurück: %s\par\smallskip Probe: \hspace*{2.2mm}%s" % (lz(4.2), lz(4.2)))))
        H.sol(A(i, ""), "Zurück: %d %s %d = %d" % (c, ":" if op == "*" else "·", b, x))
    ueben(H, 4, "Lücken beim Mal und Geteilt", "Schreibe an den unteren Pfeil, wie du zurück rechnest. Rechne dann.", cells, [str(c // b if op == "*" else c * b) for op, b, c in U])

    # 5
    H.kopf(5, "Rechenketten rückwärts", "")
    J = [(3, [("+", 5), ("*", 2)]), (10, [("-", 4), ("*", 3)])]
    sym = {"+": "+", "-": MI, "*": "\\mal", ":": ":"}
    inv = {"+": MI, "-": "+", "*": ":", ":": "\\mal"}
    def pk(ops, e, inhalt=("", "", "")):
        """Pfeilkette: Kästchen mit Hin-Pfeilen oben und Rück-Pfeilen unten (gestrichelt)"""
        t = [r"\begin{tikzpicture}[font=\sffamily]"]
        for k in range(3):
            t.append(r"\node[draw,line width=1pt,minimum width=1.2cm,minimum height=0.9cm] (n%d) at (%.1f,0) {%s};" % (k, 2.6 * k, (str(e) if k == 2 else inhalt[k])))
        for k, (o, v) in enumerate(ops):
            t.append(r"\draw[-{Stealth},line width=1pt] (n%d.north east) to[bend left=35] node[above] {%s %d} (n%d.north west);" % (k, sym[o], v, k + 1))
            t.append(r"\draw[-{Stealth},line width=1pt,dashed] (n%d.south west) to[bend left=35] node[below] {%s %s} (n%d.south east);" % (k + 1, r"\phantom{0}" if inhalt == ("", "", "") else inv[o], r"\luecke[0.6cm]" if inhalt == ("", "", "") else str(v), k))
        t.append(r"\end{tikzpicture}")
        return "\n".join(t)
    H.add(erklaer(r"""Ich denke mir eine Zahl. Ich rechne \textbf{+ 4}, dann \textbf{\mal 2}. Ich erhalte \textbf{18}.\par\medskip
Rückwärts mache ich alles umgekehrt, und zwar \textbf{von hinten}:\par
18 : 2 = 9, \enspace dann 9 $-$ 4 = 5.\par\medskip
Die gedachte Zahl ist \textbf{5}. Probe: (5 + 4) \mal 2 = 18.""", pk([("+", 4), ("*", 2)], 18, ("5", "9", "")), lw="0.45"))
    H.add(merke("Rückwärts gehe ich den Weg von hinten nach vorn. Jeder Schritt wird umgekehrt."))
    def kette(start, ops):
        x = start; out = []
        for o, v in ops:
            x = x + v if o == "+" else x - v if o == "-" else x * v if o == "*" else x // v
        return x
    invt = {"+": "−", "-": "+", "*": ":", ":": "·"}
    cells = []
    for i, (st, ops) in enumerate(J):
        e = kette(st, ops)
        hin = ", dann ".join("%s %d" % (sym[o], v) for o, v in ops)
        cells.append(M(A(i, r"Ich rechne %s und erhalte %d.\par\smallskip " % (", dann ".join("%s %d" % (sym[o], v) for o, v in ops), e) + pk(ops, e) + r"\par\smallskip Rückwärts: %d %s %d = %s,\par dann %s %s %d = %s" % (e, inv[ops[1][0]], ops[1][1], lz(0.9), lz(0.9), inv[ops[0][0]], ops[0][1], lz(0.9)))))
        mid = kette(st, ops[:1])
        H.sol(A(i, ""), "%d %s %d = %d; %d %s %d = %d" % (e, invt[ops[1][0]], ops[1][1], mid, mid, invt[ops[0][0]], ops[0][1], st))
    H.add(jetztdu("Welche Zahl habe ich mir gedacht? Trage die Rückwärts-Rechnung unten ein.", cells, "6mm"), r"\newpage")
    U = [(6, [("+", 3), ("*", 2)]), (20, [("-", 8), (":", 3)]), (7, [("*", 4), ("-", 10)]), (9, [("+", 11), (":", 5)]), (5, [("*", 6), ("+", 12)])]
    cells = []
    for i, (st, ops) in enumerate(U):
        e = kette(st, ops)
        hin = ", dann ".join("%s %d" % (sym[o], v) for o, v in ops)
        cells.append(M(A(i, r"%s ergibt %d.\par\smallskip " % (("Zahl " + hin), e) + pk(ops, e) + r"\par\smallskip Rückwärts: \linie\par\smallskip Zahl: %s \enspace Probe: \linie" % lz(1.0))))
        mid = kette(st, ops[:1])
        H.sol(A(i, ""), "%d %s %d = %d; %d %s %d = %d" % (e, invt[ops[1][0]], ops[1][1], mid, mid, invt[ops[0][0]], ops[0][1], st))
    ueben(H, 5, "Rechenketten rückwärts", "Schreibe jeden Schritt rückwärts auf.", cells, [str(st) for st, ops in U])

    selbstcheck(H, [
        ("Plus und Minus umkehren.", r"9 + 6 = 15, zurück: %s" % lz(3.4), "15 − 6 = 9"),
        ("Lücken bei Plus und Minus füllen.", r"%s + 8 = 20" % lz(0.9), "12, denn 20 − 8 = 12"),
        ("Mal und Geteilt umkehren.", r"6 \mal 7 = 42, zurück: %s" % lz(3.4), "42 : 7 = 6"),
        ("Lücken bei Mal und Geteilt füllen.", r"%s : 4 = 9" % lz(0.9), "36, denn 9 · 4 = 36"),
        ("Rechenketten rückwärts lösen.", r"Zahl + 2, dann \mal 3 ergibt 21. Zahl: %s" % lz(0.9), "21 : 3 = 7; 7 − 2 = 5")])
    H.finish()


def standard():
    H = Heft(5, "kum", 2, TIT, "Umkehren ohne Bild:\\\\Probe, Platzhalter, Gleichungen und Größen.", umkehr("x", "\\mal 3 + 2", "17", "$-$ 2 : 3"),
             "Trainieren ohne Bild \\enspace·\\enspace Brücken zum Fachunterricht \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Umkehraufgaben werden für die Probe, für Platzhalter mit großen Zahlen und Kommazahlen, für Rechenketten und für Sachaufgaben rückwärts genutzt. Die Brücken führen zu Gleichungen und zu Quadrat und Wurzel.\par\smallskip
\textbf{Zwischenschritte.} Jede Umkehrung wird als eigene Zeile geschrieben. Bei Gleichungen steht die Umkehrung als Rechenzeichen rechts neben der Zeile.""")
    H.kopf("", "Kurz und bündig: Umkehren", "", art="Vorweg")
    H.add(erklaer(r"""\textbf{Paare:} \enspace + und $-$, \enspace \mal{} und :, \enspace Quadrat und Wurzel\par\smallskip
\textbf{Fachwörter:} Summe (+), Differenz ($-$), Produkt (\mal), Quotient (:).\par\smallskip
\textbf{Platzhalter:} \enspace $\square$ $-$ 347 = 586 \enspace→\enspace 586 + 347 = 933\par\smallskip
\textbf{Probe:} \enspace 1036 : 4 = 259, \enspace Probe 259 \mal 4 = 1036\par\smallskip
\textbf{Rechenkette:} \enspace von hinten nach vorn, jeder Schritt umgekehrt\par\smallskip
\textbf{Gleichung:} \enspace 3x + 2 = 17 \enspace | $-$ 2 \enspace→\enspace 3x = 15 \enspace | : 3 \enspace→\enspace x = 5"""))
    H.add(merke("Ich gehe rückwärts: letzter Schritt zuerst, jeder Schritt umgekehrt. Am Ende mache ich die Probe."))
    H.add(qr_box("Der QR-Code öffnet das Konzept „Umkehraufgabe“ in den Seifferts Mathe-Werkzeugen."), r"\newpage")

    H.kopf(1, "Platzhalter mit großen Zahlen", "Schreibe zuerst die Umkehraufgabe, dann das Ergebnis, dann die Probe.")
    T1 = [("x - 347 = 586", 933), ("x + 1250 = 4000", 2750), ("8000 - x = 3645", 4355), ("x * 25 = 1500", 60), ("x : 12 = 48", 576), ("4200 : x = 70", 60)]
    def tex(t): return t.replace("x", r"$\square$").replace("-", "$-$").replace("*", "\\mal")
    UM = ["586 + 347", "4000 − 1250", "8000 − 3645", "1500 : 25", "48 · 12", "4200 : 70"]
    cells = []
    for i, (t, x) in enumerate(T1):
        cells.append(M(A(i, r"\textbf{%s}\par\smallskip Umkehraufgabe: \linie\par\smallskip %s = %s \enspace Probe: \linie" % (tex(t), r"$\square$", lz(1.4)))))
        H.sol(A(i, ""), "%s = %d" % (UM[i], x))
    H.add(zellen(cells, "8mm"))
    H.add(r"\par\vspace{6mm}\aufg{g)} Achtung: Bei 8000 $-$ $\square$ = 3645 und bei 4200 : $\square$ = 70 ist die Umkehrung anders. Erkläre." + antwort(2))
    H.sol("g)", "Hier fehlt die zweite Zahl. Man rechnet 8000 − 3645 (nicht +) und 4200 : 70 (nicht ·).")
    H.add(kontrolle([str(x) for t, x in T1], 51), r"\newpage")

    H.kopf(2, "Die Probe", "Jede Rechnung wird mit der Umkehraufgabe geprüft. Ist die Probe falsch, suche den Fehler.")
    T2 = [("4352 + 1879 = 6231", True, "6231 − 1879 = 4352"), ("7003 − 2468 = 4545", False, "4545 + 2468 = 7013, richtig ist 4535"), ("36 · 24 = 864", True, "864 : 24 = 36"),
          ("1036 : 4 = 259", True, "259 · 4 = 1036"), ("2135 : 7 = 315", False, "315 · 7 = 2205, richtig ist 305"), ("125 · 16 = 2000", True, "2000 : 16 = 125")]
    cells = []
    for i, (t, ok, s) in enumerate(T2):
        cells.append(M(A(i, r"%s\par\smallskip Probe: \linie\par\smallskip \tikz\draw (0,0) rectangle (0.35,0.35);\ richtig \enspace \tikz\draw (0,0) rectangle (0.35,0.35);\ falsch: \linie" % t.replace("−", "$-$").replace("·", "\\mal"))))
        H.sol(A(i, ""), ("richtig: " if ok else "falsch: ") + s)
    H.add(zellen(cells, "8mm") + r"\newpage")

    H.kopf(3, "Rechenketten", "Von hinten nach vorn. Schreibe jeden Rückschritt in eine Zeile.")
    T3 = [(7, [("*", 3), ("+", 15), (":", 4)]), (48, [(":", 6), ("-", 5), ("*", 9)]), (13, [("+", 17), ("*", 4), ("-", 20)]), (2.5, [("*", 4), ("+", 0.5), ("*", 10)]), (100, [("-", 64), (":", 6), ("+", 1.5)]), (0.6, [("+", 1.4), ("*", 7), (":", 2)])]
    sym = {"+": "+", "-": MI, "*": "\\mal", ":": ":"}
    invt = {"+": "−", "-": "+", "*": ":", ":": "·"}
    def ap(x, o, v): return x + v if o == "+" else x - v if o == "-" else x * v if o == "*" else x / v
    cells = []
    for i, (st, ops) in enumerate(T3):
        xs = [st]
        for o, v in ops: xs.append(ap(xs[-1], o, v))
        cells.append(M(A(i, r"x \enspace → %s \enspace → \textbf{%s}\par\smallskip " % (r" \enspace → ".join(r"%s\,%s" % (sym[o], de(v)) for o, v in ops), de(xs[-1])) + kfeld(2.0, 7.0) + r"\par\smallskip x = %s" % lz(1.2))))
        H.sol(A(i, ""), "; ".join("%s %s %s = %s" % (de(xs[k + 1]), invt[ops[k][0]], de(ops[k][1]), de(xs[k])) for k in range(len(ops) - 1, -1, -1)))
    H.add(r"\aufg{1}Welche Zahl x war es? Gehe von links nach rechts, ein Schritt nach dem anderen. Dann gehe rückwärts.\par\medskip" + zellen(cells, "6mm"))
    H.add(kontrolle([de(st) for st, ops in T3], 53), r"\newpage")

    H.kopf(4, "Sachaufgaben rückwärts", "Lies die Geschichte. Schreibe die Schritte vorwärts. Dann gehe rückwärts.")
    T4 = [("Mia hat Geld. Sie bekommt 15 € Taschengeld und kauft dann ein Buch für 12 €. Jetzt hat sie 28 €.", "28 + 12 = 40; 40 − 15 = 25 €"),
          ("Ein Bus fährt los. An der ersten Haltestelle steigen 8 aus und 13 ein. Jetzt sind 37 Leute im Bus.", "37 − 13 = 24; 24 + 8 = 32 Leute"),
          ("Tom verdoppelt seine Murmeln und verschenkt dann 9. Er hat jetzt 31.", "31 + 9 = 40; 40 : 2 = 20 Murmeln"),
          ("Ein Seil wird in 6 gleiche Stücke geteilt. Von einem Stück schneidet Lea 0,4 m ab. Es bleiben 1,1 m.", "1,1 + 0,4 = 1,5 m; 1,5 · 6 = 9 m")]
    for i, (t, s) in enumerate(T4):
        H.add(r"\aufg{%d}%s %s\par\smallskip Vorwärts: \linie\par\smallskip Rückwärts: \linie\par\smallskip" % (i + 1, t, ("Wie viel Geld hatte sie am Anfang?", "Wie viele Leute waren am Anfang im Bus?", "Wie viele Murmeln hatte er am Anfang?", "Wie lang war das Seil am Anfang?")[i]) + antwort(1) + r"\par\vspace{4mm}")
        H.sol("%d)" % (i + 1), s)
    H.add(r"\newpage")

    H.kopf(5, "Umrechnen hin und zurück", "Auch Umrechnen hat eine Umkehrung: mal 100 und geteilt durch 100.")
    T5 = [("3,5 m in cm", "3,5 · 100 = 350 cm"), ("420 cm in m", "420 : 100 = 4,2 m"), ("2,75 kg in g", "2,75 · 1000 = 2750 g"), ("850 g in kg", "850 : 1000 = 0,85 kg"), ("2,5 h in min", "2,5 · 60 = 150 min"), ("135 min in h", "135 : 60 = 2,25 h = 2 h 15 min")]
    cells = []
    for i, (t, s) in enumerate(T5):
        cells.append(M(A(i, r"%s:\par\smallskip " % t + kfeld(1.5, 7.5) + r"\par\smallskip Probe: \linie")))
        H.sol(A(i, ""), s)
    H.add(zellen(cells, "8mm") + r"\newpage")

    H.kopf("A", "Gleichungen lösen", "Eine Gleichung ist eine Rechenkette mit x. Ich kehre die Schritte um, letzter Schritt zuerst.", art="Brücke")
    H.add(erklaer(r"""\textbf{3x + 2 = 17}\par\smallskip
Vorwärts: x \enspace → \mal 3 \enspace → + 2 \enspace → 17\par
Rückwärts: \enspace 17 $-$ 2 = 15, \enspace 15 : 3 = 5\par\smallskip
Als Gleichung: \enspace 3x + 2 = 17 \enspace | $-$ 2 \qquad 3x = 15 \enspace | : 3 \qquad x = 5\par
Probe: 3 \mal 5 + 2 = 17"""))
    TA = [("4x + 7 = 31", "6"), ("5x $-$ 8 = 27", "7"), ("2x + 3,5 = 12,5", "4,5"), ("x : 3 + 4 = 10", "18"), ("7x $-$ 12 = 30", "6"), ("(x + 5) \\mal 2 = 26", "8")]
    cells = []
    for i, (t, x) in enumerate(TA):
        cells.append(M(A(i, r"\textbf{%s}\par\smallskip " % t + kfeld(2.0, 7.0) + r"\par\smallskip x = %s \enspace Probe: \linie" % lz(1.0))))
        H.sol(A(i, t.replace("$-$", "−").replace("\\mal", "·")), "x = %s" % x)
    H.add(zellen(cells, "6mm") + r"\newpage")

    H.kopf("B", "Quadrat und Wurzel", "Die Wurzel aus 49 ist die positive Zahl, die mit sich selbst malgenommen 49 ergibt: 7² = 49, also $\\sqrt{49}$ = 7.", art="Brücke")
    TB = [(64, 8), (121, 11), (169, 13), (0.25, 0.5), (1.44, 1.2), (400, 20)]
    cells = []
    for i, (q, w) in enumerate(TB):
        cells.append(M(A(i, r"$\sqrt{%s}$ = %s, \enspace denn %s\textsuperscript{2} = %s" % (de(q).replace(",", "{,}"), lz(1.0), lz(1.0), de(q)))))
        H.sol(A(i, ""), "√%s = %s, denn %s² = %s" % (de(q), de(w), de(w), de(q)))
    H.add(r"\aufg{1}Ziehe die Wurzel und mache die Probe.\par\medskip" + zellen(cells, "7mm"))
    H.add(r"\par\vspace{6mm}\aufg{2}Ein Quadrat hat 81 cm\textsuperscript{2} Fläche. Wie lang ist eine Seite? Schreibe die Umkehraufgabe." + antwort(1))
    H.sol("2)", "√81 = 9 cm, denn 9 · 9 = 81")
    H.add(r"\par\vspace{6mm}\aufg{3}Die Wurzel ist immer positiv. Trotzdem hat x\textsuperscript{2} = 49 zwei Lösungen. Warum? (Tipp: Auch $-$7 mal $-$7 ergibt 49.)" + antwort(2) + r"\newpage")
    H.sol("3)", "7 · 7 = 49 und (−7) · (−7) = 49: x = 7 oder x = −7. √49 ist nur die positive Lösung 7.")
    H.finish()


def plus():
    H = Heft(5, "kum", 3, TIT, "Umkehren erforschen:\\\\Zaubertricks, Rätsel und Grenzen.", umkehr("x", "\\mal 2 + 6 : 2 $-$ x", "3", "?"),
             "Zahlentricks \\enspace·\\enspace Rätsel \\enspace·\\enspace Grenzen \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Für Kinder, die sicher umkehren. Sie entschlüsseln Zahlenzaubertricks, lösen Rückwärtsrätsel, untersuchen Prozentrechnung rückwärts und entdecken Rechnungen, die sich nicht eindeutig umkehren lassen.\par\smallskip
\textbf{Zwischenschritte.} Jede Lösung zeigt den Rückweg Schritt für Schritt oder einen Term.""")
    H.kopf(1, "Zahlenzauberei", "Denke dir eine Zahl. Rechne mal 2, plus 6, geteilt durch 2, minus die gedachte Zahl. Das Ergebnis ist immer 3!")
    H.add(r"\aufg{1}Probiere den Trick mit drei Zahlen aus.\par\smallskip" + kfeld(2.5) + r"\par\vspace{3mm}")
    H.sol("1)", "z.\\,B. 5: 10, 16, 8, 3. Immer 3.")
    H.add(r"\aufg{2}Erkläre den Trick mit x: \enspace x \enspace → 2x \enspace → \linie\par\smallskip" + kfeld(2.0) + antwort(1) + r"\par\vspace{3mm}")
    H.sol("2)", "2x → 2x + 6 → x + 3 → 3: Die gedachte Zahl fällt heraus.")
    H.add(r"\aufg{3}Erfinde einen eigenen Trick, bei dem immer 10 herauskommt. Prüfe ihn mit x.\par\smallskip" + kfeld(3.0) + r"\par\vspace{3mm}")
    H.sol("3)", "z.\\,B. mal 3, plus 30, geteilt durch 3, minus die Zahl: x + 10 − x = 10")
    H.add(r"\aufg{4}Bei diesem Trick sagt man das Ergebnis, und der Zauberer nennt sofort die Zahl: mal 5, plus 8, mal 2. Wie rechnet der Zauberer rückwärts?" + antwort(2) + r"\newpage")
    H.sol("4)", "Ergebnis = 10x + 16. Rückwärts: 16 abziehen, durch 10 teilen (Null am Ende streichen).")
    H.kopf(2, "Rückwärtsrätsel", "Gehe von hinten nach vorn. Schreibe jeden Schritt auf.")
    T2 = [("Ali gibt die Hälfte seiner Murmeln an Bea, dann 3 an Can. Er hat noch 9. Wie viele hatte er am Anfang?", "9 + 3 = 12; 12 · 2 = 24 Murmeln"),
          ("Eine Zahl wird verdreifacht, um 7 vermindert (minus 7) und halbiert. Es kommt 13 heraus. Welche Zahl war es?", "13 · 2 = 26; 26 + 7 = 33; 33 : 3 = 11"),
          ("Im Korb sind Äpfel. Lea nimmt die Hälfte und einen. Tom nimmt von dem Rest die Hälfte und einen. Es bleibt 1 Apfel. Wie viele Äpfel waren im Korb?", "(1 + 1) · 2 = 4; (4 + 1) · 2 = 10 Äpfel"),
          ("Ein Preis wird um 20 \\% erhöht. Danach kostet die Jacke 84 €. Wie viel kostete sie vorher? Warum ist es nicht 84 − 20 \\% von 84?", "84 : 1,2 = 70 €. Die 20 % beziehen sich auf den alten Preis, nicht auf 84 €.")]
    for i, (t, s) in enumerate(T2):
        H.add(r"\aufg{%d}%s\par\smallskip" % (i + 1, t) + kfeld(2.0) + antwort(1) + r"\par\vspace{3mm}")
        H.sol("%d)" % (i + 1), s)
    H.add(r"\newpage")
    H.kopf(3, "Prozent rückwärts", "Wer erst 20 \\% aufschlägt und dann 20 \\% abzieht, landet nicht beim Anfang.")
    H.add(r"\aufg{1}Ein Rad kostet 500 €. Es wird um 20 \% teurer, dann um 20 \% billiger. Was kostet es jetzt? Erkläre.\par\smallskip" + kfeld(2.5) + antwort(2) + r"\par\vspace{3mm}")
    H.sol("1)", "500 · 1,2 = 600; 600 · 0,8 = 480 €. Die 20 % Rabatt werden vom höheren Preis abgezogen.")
    H.add(r"\aufg{2}Um wie viel Prozent muss der Preis nach +20 \% sinken, damit er wieder 500 € ist?\par\smallskip" + kfeld(2.5) + antwort(1) + r"\par\vspace{3mm}")
    H.sol("2)", "600 → 500: 100 von 600 = 1/6 ≈ 16,7 %")
    H.add(r"\aufg{3}Was ist die Umkehrung von \enquote{verdoppeln}? Von \enquote{+ 50 \%}? Von \enquote{$-$ 50 \%}? Finde eine Regel.\par\smallskip" + kfeld(2.5) + antwort(2) + r"\newpage")
    H.sol("3)", "verdoppeln ↔ halbieren; +50 % (mal 1,5) ↔ geteilt durch 1,5 (−33,3 %); −50 % (mal 0,5) ↔ verdoppeln (+100 %). Regel: Umkehrung von mal q ist geteilt durch q.")
    H.kopf(4, "Wann klappt Umkehren nicht?", "Manche Rechnungen haben keine eindeutige Umkehrung.")
    T4 = [("Rechne rückwärts: Eine Zahl mal 0 ergibt 0. Welche Zahl war es?", "Jede Zahl: Mal 0 lässt sich nicht umkehren, durch 0 kann man nicht teilen."),
          ("Eine Zahl wird auf Zehner gerundet: 50. (Nur ganze Zahlen.) Welche Zahl war es?", "Jede ganze Zahl von 45 bis 54: Runden lässt sich nicht eindeutig umkehren."),
          ("Eine Zahl wird quadriert: 36. Welche Zahl war es?", "6 oder −6: Quadrieren ist nicht eindeutig umkehrbar."),
          ("17 : 5 = 3 Rest 2. Gib eine Umkehraufgabe an, die genau 17 ergibt.", "3 · 5 + 2 = 17: Den Rest muss man dazu zählen.")]
    for i, (t, s) in enumerate(T4):
        H.add(r"\aufg{%d}%s" % (i + 1, t) + antwort(2) + r"\par\vspace{4mm}")
        H.sol("%d)" % (i + 1), s)
    H.add(r"\aufg{5}Finde selbst eine Rechnung, die man nicht eindeutig umkehren kann." + antwort(2) + r"\newpage")
    H.sol("5)", "z.\\,B. Quersumme bilden, Betrag, Abrunden, die letzte Ziffer nehmen")
    H.kopf(5, "Funktionen umkehren", "Eine Maschine rechnet x → 2x + 1. Die Umkehrmaschine rechnet zurück.")
    T5 = [("x → 2x + 1", "y → (y − 1) : 2"), ("x → x : 4 − 3", "y → (y + 3) · 4"), ("x → 5 − x", "y → 5 − y (sie ist ihre eigene Umkehrung)"), ("x → x²  (nur x ≥ 0)", "y → √y")]
    cells = []
    for i, (t, s) in enumerate(T5):
        cells.append(M(A(i, r"Maschine: %s\par\smallskip " % t.replace("²", "\\textsuperscript{2}").replace("≥", "$\\geq$").replace("−", "$-$") + r"\par\smallskip\begin{tabular}{|l|c|c|c|c|}\hline x & 0 & 1 & 2 & 3\\\hline y & & & & \\\hline\end{tabular}\par\smallskip Umkehrmaschine: y $\to$ \linie")))
        H.sol(A(i, ""), s)
    H.add(zellen(cells, "9mm"))
    H.add(r"\par\vspace{6mm}\aufg{e)} Welche Maschine ist ihre eigene Umkehrung? Finde noch eine." + antwort(1) + r"\newpage")
    H.sol("e)", "x → 5 − x; auch x → −x, x → 10 − x, x → 1/x")
    H.finish()


{1: basis, 2: standard, 3: plus}[LV]()
