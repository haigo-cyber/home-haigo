# Konzeptheft 3: Bündeln und Entbündeln – Basis, Standard, Plus
from heftlib import *

LV = int(os.environ.get("LEVEL", "1"))
TIT = "Bündeln und Entbündeln"
T = lambda *c: stelltafel(list(c[0]), c[1], w=c[2] if len(c) > 2 else 1.1)


def basis():
    H = Heft(3, "kbu", 1, TIT, "10 Einer sind 1 Zehner:\\\\bündeln, entbündeln, tauschen.", buendel(1, 3, 6, u=0.3),
             "Verstehen mit Bild \\enspace·\\enspace Üben mit Bild \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Bündeln und Entbündeln sind der Kern unseres Zahlsystems: 10 Einer sind 1 Zehner, 10 Zehner sind 1 Hunderter, 10 Zehntel sind 1 Einer. Darauf beruhen Zehnerübergang, Übertrag, Entbündeln beim Minus, Kommazahlen und Größen.\par\smallskip
\textbf{Sprache.} Das Heft nutzt die Tauschsprache: \enquote{Ich tausche 10 Einer in 1 Zehner} und \enquote{Ich tausche 1 Zehner in 10 Einer}.\par\smallskip
\textbf{Material.} Dienes-Material oder Zehnerstangen und Einerwürfel, Stellentafel, Geld. Jede Aufgabe kann gelegt werden.\par\smallskip
\textbf{Zwischenschritte.} Jede Aufgabe hat eine Zeile für den Tausch. Erst tauschen, dann das Ergebnis.\par\smallskip
\textbf{Häufige Fehler.} 12 Einer werden als 12 in die Einerspalte geschrieben. Beim Minus wird die kleinere Ziffer von der größeren abgezogen (32 $-$ 5 = 33).""")
    legende(H, r"""\begin{tabular}{@{}ll@{}}
\textbf{der Einer} & ein kleiner Würfel\\
\textbf{der Zehner} & eine Stange aus 10 Einern\\
\textbf{der Hunderter} & eine Platte aus 10 Zehnern\\
\textbf{bündeln} & 10 Einer in 1 Zehner tauschen (auch 10 Zehner in 1 Hunderter)\\
\textbf{entbündeln} & 1 Zehner in 10 Einer tauschen (auch 1 Hunderter in 10 Zehner)\\
\textbf{die Stellentafel} & Tabelle mit H, Z, E\\
\end{tabular}""", "Der QR-Code öffnet das Konzept „Bündeln und Entbündeln“ in den Seifferts Mathe-Werkzeugen.")

    # 1
    H.kopf(1, "Zehn Einer sind ein Zehner", "")
    H.add(erklaer2(r"""Hier liegen 13 Würfel. Immer 10 lege ich zu einer \textbf{Stange} zusammen.\par
Das heißt \textbf{bündeln}. Ich tausche 10 Einer in 1 Zehner.\par\medskip
\textbf{13 Einer = 1 Zehner und 3 Einer = 13}""", buendel(0, 0, 13, u=0.45) + r"\qquad$\longrightarrow$\qquad" + buendel(0, 1, 3, u=0.45)))
    H.add(merke("10 Einer sind 1 Zehner. Ich bündle immer, wenn ich 10 Einer habe."))
    cells = []
    for i, n in enumerate([15, 12]):
        cells.append(M(A(i, buendel(0, 0, n, u=0.38) + r"\par\medskip %d Einer = %s Zehner und %s Einer" % (n, lz(0.9), lz(0.9)))))
        H.sol(A(i, ""), "%d Einer = 1 Zehner und %d Einer" % (n, n - 10))
    H.add(jetztdu("Kreise 10 Würfel ein. Schreibe auf, wie viele Zehner und Einer es sind.", cells, "4mm"), r"\newpage")
    U = [14, 11, 17, 20, 16, 19]
    cells = []
    for i, n in enumerate(U):
        cells.append(M(A(i, buendel(0, 0, n, u=0.34) + r"\par\medskip %s Zehner und %s Einer = %s" % (lz(0.8), lz(0.8), lz(1.0)))))
        H.sol(A(i, ""), "%d Zehner und %d Einer = %d" % (n // 10, n % 10, n))
    ueben(H, 1, "Zehn Einer sind ein Zehner", "Kreise immer 10 Würfel ein. Wie viele Zehner, wie viele Einer?", cells, [str(n) for n in U])

    # 2
    H.kopf(2, "Zehner und Einer in der Stellentafel", "")
    H.add(erklaer(r"""4 Stangen und 7 Würfel.\par\medskip
4 Zehner und 7 Einer sind \textbf{47}.\par\medskip
In der Stellentafel steht jede Ziffer an ihrem Platz:\par\medskip """ + T("ZE", [["4", "7"]]), buendel(0, 4, 7, u=0.35), lw="0.5"))
    H.add(merke("Die Zehner stehen links, die Einer rechts. In jeder Spalte steht höchstens die Ziffer 9."))
    cells = []
    for i, (z, e) in enumerate([(3, 5), (6, 2)]):
        cells.append(M(A(i, buendel(0, z, e, u=0.28) + r"\par\smallskip " + T("ZE", [[" ", " "]]) + r"\par\medskip Zahl: %s" % lz(1.0))))
        H.sol(A(i, ""), "%d Zehner, %d Einer = %d" % (z, e, 10 * z + e))
    H.add(jetztdu("Trage in die Stellentafel ein. Schreibe die Zahl.", cells, "4mm"), r"\newpage")
    U2 = [(2, 14), (5, 11), (3, 16), (4, 10), (1, 23), (6, 18)]
    cells = []
    for i, (z, e) in enumerate(U2):
        cells.append(M(A(i, r"%d Zehner und %d Einer\par\smallskip Nach dem Tausch: %s Z %s E\par\smallskip Zahl: %s" % (z, e, lz(0.8), lz(0.8), lz(1.0)))))
        H.sol(A(i, ""), "%d Zehner und %d Einer = %d" % (z + e // 10, e % 10, 10 * z + e))
    ueben(H, 2, "Zehner und Einer", "Hier sind es mehr als 9 Einer. Tausche immer 10 Einer in 1 Zehner.", cells, [str(10 * z + e) for z, e in U2])

    # 3
    H.kopf(3, "Plus: Einer bündeln", "")
    H.add(erklaer(r"""\textbf{27 + 5}\par\medskip
Einer: 7 + 5 = \textbf{12 Einer}.\par
12 Einer sind zu viele. Ich tausche 10 Einer in 1 Zehner.\par
Jetzt: 3 Zehner und 2 Einer.\par\medskip
\textbf{27 + 5 = 32}""", T("ZE", [["2", "7"], ["", "5"], ["2", "12"], ["3", "2"]]), lw="0.56"))
    H.add(merke("Sind es 10 Einer oder mehr, tausche ich 10 Einer in 1 Zehner."))
    J = [(38, 6), (45, 7), (19, 4)]
    cells = []
    for i, (a, b) in enumerate(J):
        cells.append(M(A(i, r"\textbf{%d + %d}\par\smallskip Einer: %d + %d = %s Einer\par\smallskip Tausch: %s Zehner und %s Einer\par\smallskip Ergebnis: %s" % (a, b, a % 10, b, lz(0.9), lz(0.8), lz(0.8), lz(1.0)))))
        s = a % 10 + b
        H.sol(A(i, ""), "%d + %d = %d Einer; %d Zehner und %d Einer; %d" % (a % 10, b, s, a // 10 + 1, s - 10, a + b))
    H.add(jetztdu("Rechne zuerst die Einer. Tausche dann 10 Einer in 1 Zehner.", cells, "6mm"), r"\newpage")
    U3 = [(26, 8), (47, 5), (59, 3), (34, 9), (68, 7), (15, 6)]
    cells = []
    for i, (a, b) in enumerate(U3):
        s = a % 10 + b
        cells.append(M(A(i, r"\textbf{%d + %d}\par\smallskip Einer: %s \enspace Tausch: %s Z %s E\par\smallskip %d + %d = %s" % (a, b, lz(0.9), lz(0.8), lz(0.8), a, b, lz(1.0)) + r"\par\smallskip " + T("ZE", [[" ", " "], [" ", " "], [" ", " "]], 1.0))))
        H.sol(A(i, ""), "Einer %d + %d = %d; Tausch: %d Z %d E; %d" % (a % 10, b, s, a // 10 + 1, s - 10, a + b))
    ueben(H, 3, "Plus: Einer bündeln", "Rechne. In die Tafel kommen die erste Zahl, die zweite Zahl und das Ergebnis.", cells, [str(a + b) for a, b in U3])

    # 4
    H.kopf(4, "Minus: Zehner entbündeln", "")
    H.add(erklaer(r"""\textbf{32 $-$ 5}\par\medskip
Ich brauche 5 Einer. 2 Einer reichen nicht.\par
Ich tausche 1 Zehner in 10 Einer: \enspace 2 Zehner und \textbf{12 Einer}.\par
12 $-$ 5 = 7 Einer.\par\medskip
\textbf{32 $-$ 5 = 27}""", T("ZE", [["3", "2"], ["2", "12"], ["", "$-$ 5"], ["2", "7"]]), lw="0.58"))
    H.add(merke("Reichen die Einer nicht, tausche ich 1 Zehner in 10 Einer. Das heißt entbündeln."))
    J = [(43, 7), (51, 4), (36, 9)]
    cells = []
    for i, (a, b) in enumerate(J):
        cells.append(M(A(i, r"\textbf{%d $-$ %d}\par\smallskip Tausch: %s Zehner und %s Einer\par\smallskip Einer: %s $-$ %d = %s\par\smallskip Ergebnis: %s" % (a, b, lz(0.8), lz(0.9), lz(0.9), b, lz(0.8), lz(1.0)))))
        H.sol(A(i, ""), "%d Zehner und %d Einer; %d − %d = %d; %d" % (a // 10 - 1, a % 10 + 10, a % 10 + 10, b, a % 10 + 10 - b, a - b))
    H.add(jetztdu("Tausche zuerst 1 Zehner in 10 Einer. Nimm dann die Einer weg.", cells, "6mm"), r"\newpage")
    U4 = [(42, 6), (35, 8), (61, 3), (54, 9), (70, 4), (83, 5)]
    cells = []
    for i, (a, b) in enumerate(U4):
        cells.append(M(A(i, r"\textbf{%d $-$ %d}\par\smallskip Tausch: %s Z %s E\par\smallskip Einer: %s $-$ %d = %s \enspace Ergebnis: %s" % (a, b, lz(0.8), lz(0.9), lz(0.8), b, lz(0.7), lz(1.0)) + r"\par\smallskip " + buendel(0, a // 10, a % 10, u=0.22))))
        H.sol(A(i, ""), "%d Z %d E; %d − %d = %d; %d" % (a // 10 - 1, a % 10 + 10, a % 10 + 10, b, a % 10 + 10 - b, a - b))
    ueben(H, 4, "Minus: Zehner entbündeln", "Streiche eine Stange durch. Male dafür 10 Würfel dazu. Rechne dann.", cells, [str(a - b) for a, b in U4])

    # 5
    H.kopf(5, "Zehn Zehner sind ein Hunderter", "")
    H.add(erklaer2(r"""10 Stangen lege ich zu einer \textbf{Platte} zusammen: 10 Zehner = 1 Hunderter = 100.\par\medskip
\textbf{1 Hunderter, 3 Zehner und 6 Einer = 136}""", buendel(1, 3, 6, u=0.3) + r"\qquad" + T("HZE", [["1", "3", "6"]])))
    H.add(merke("10 Zehner sind 1 Hunderter. Sind es an einer Stelle 10 oder mehr, bündle ich."))
    cells = []
    for i, (h, z, e) in enumerate([(2, 4, 1), (1, 0, 8)]):
        cells.append(M(A(i, buendel(h, z, e, u=0.12) + r"\par\smallskip " + T("HZE", [[" ", " ", " "]], 0.9) + r"\par\smallskip Zahl: %s" % lz(1.2))))
        H.sol(A(i, ""), "%d" % (100 * h + 10 * z + e))
    H.add(jetztdu("Trage die Ziffern in die Tafel ein. Schreibe die Zahl.", cells, "4mm"), r"\newpage")
    U5 = [(2, 13, 4), (1, 15, 0), (4, 10, 7), (3, 12, 15), (0, 14, 3), (5, 9, 12)]
    cells = []
    for i, (h, z, e) in enumerate(U5):
        n = 100 * h + 10 * z + e
        cells.append(M(A(i, r"%d H \enspace %d Z \enspace %d E\par\smallskip Tausch: %s H %s Z %s E\par\smallskip Zahl: %s" % (h, z, e, lz(0.8), lz(0.8), lz(0.8), lz(1.2)))))
        H.sol(A(i, ""), "%d H %d Z %d E = %d" % (n // 100, n // 10 % 10, n % 10, n))
    ueben(H, 5, "Zehn Zehner sind ein Hunderter", "Bündle so, dass in jeder Spalte höchstens die Ziffer 9 steht.", cells, [str(100 * h + 10 * z + e) for h, z, e in U5])

    # 6
    H.kopf(6, "Zehn Zehntel sind ein Einer", "")
    H.add(erklaer2(r"""Ein Streifen ist 1 Einer. Ich teile ihn in 10 Teile: Jedes Teil ist \textbf{1 Zehntel} = 0,1.\par\medskip
\textbf{0,7 + 0,5}: \enspace 7 Zehntel + 5 Zehntel = 12 Zehntel.\par
Ich tausche 10 Zehntel in 1 Einer: \enspace \textbf{1 Einer und 2 Zehntel = 1,2}""", streifen(10, 7, W=9, lab="0,7") + r"\par\smallskip" + streifen(10, 5, W=9, lab="0,5")))
    H.add(merke("10 Zehntel sind 1 Einer. Bündeln geht auch nach dem Komma."))
    cells = []
    for i, (a, b) in enumerate([(6, 7), (8, 4), (9, 9), (5, 5)]):
        s = a + b
        cells.append(M(A(i, r"0,%d + 0,%d = %s Zehntel\par\smallskip = %s Einer und %s Zehntel = %s" % (a, b, lz(0.9), lz(0.8), lz(0.8), lz(1.0)))))
        H.sol(A(i, ""), "%d Zehntel = %d Einer und %d Zehntel = %s" % (s, s // 10, s % 10, de(s / 10)))
    H.add(jetztdu("Zähle zuerst alle Zehntel zusammen. Tausche dann 10 Zehntel in 1 Einer.", cells, "6mm"), r"\newpage")
    U6 = [(3, 8, "+"), (6, 6, "+"), (12, 5, "−"), (14, 7, "−"), (7, 9, "+"), (11, 3, "−")]
    cells = []
    for i, (a, b, op) in enumerate(U6):
        r = a + b if op == "+" else a - b
        fa = de(a / 10); fb = de(b / 10)
        if op == "+":
            cells.append(M(A(i, r"%s + %s = %s Zehntel = %s" % (fa, fb, lz(0.9), lz(1.0)) + r"\par\smallskip " + streifen(10, 0, W=7.5) + r"\par\smallskip " + streifen(10, 0, W=7.5))))
        else:
            cells.append(M(A(i, r"%s $-$ %s: \enspace Tausch: %s Zehntel\par\smallskip %s Zehntel $-$ %d Zehntel = %s" % (fa, fb, lz(0.9), lz(0.9), b, lz(1.0)) + r"\par\smallskip " + streifen(10, 0, W=7.5) + r"\par\smallskip " + streifen(10, 0, W=7.5))))
        H.sol(A(i, ""), "%s %s %s = %d Zehntel = %s" % (fa, op, fb, r, de(r / 10)))
    ueben(H, 6, "Zehn Zehntel sind ein Einer", "Male die Zehntel in die Streifen. Ein Streifen ist 1 Einer. Bei Minus tauschst du zuerst 1 Einer in 10 Zehntel.", cells, [de((a + b if op == "+" else a - b) / 10) for a, b, op in U6])

    # 7
    H.kopf(7, "Größen umrechnen", "")
    H.add(erklaer(r"""Auch bei Größen wird gebündelt:\par\medskip
100 ct = 1 € \qquad 100 cm = 1 m\par
1000 g = 1 kg \qquad 1000 m = 1 km\par\medskip
\textbf{235 ct} = 2 € und 35 ct = 2,35 €"""))
    H.add(merke("Ich bündle in die große Einheit. Immer 100 cm werden 1 m und 100 ct werden 1 €. Immer 1000 g werden 1 kg und 1000 m werden 1 km."))
    J = [("345 ct", "€", "ct", 345, 100), ("180 cm", "m", "cm", 180, 100), ("2400 g", "kg", "g", 2400, 1000), ("5070 m", "km", "m", 5070, 1000)]
    cells = []
    for i, (t, g, k, n, f) in enumerate(J):
        cells.append(M(A(i, r"%s = %s %s und %s %s" % (t, lz(0.8), g, lz(1.1), k))))
        H.sol(A(i, ""), "%s = %d %s und %d %s" % (t, n // f, g, n % f, k))
    H.add(jetztdu("Bündle in die große Einheit.", cells, "6mm"), r"\newpage")
    U7 = [("3 € 50 ct", "350 ct"), ("1 m 25 cm", "125 cm"), ("2 kg 300 g", "2300 g"), ("4 km 5 m", "4005 m"), ("7 € 5 ct", "705 ct"), ("6 m 80 cm", "680 cm")]
    cells = []
    for i, (a, r) in enumerate(U7):
        unit = r.split()[1]
        cells.append(M(A(i, r"%s\par\smallskip Tausch: \linie\par\smallskip = %s %s" % (a, lz(1.3), unit))))
        H.sol(A(i, ""), "%s = %s" % (a, r))
    ueben(H, 7, "Größen umrechnen", "Entbündle in die kleine Einheit. Schreibe den Tausch auf: zum Beispiel 3 € = 300 ct.", cells, [r for a, r in U7])

    selbstcheck(H, [
        ("Einer bündeln.", r"16 Einer = %s Zehner und %s Einer" % (lz(0.7), lz(0.7)), "1 Zehner und 6 Einer"),
        ("Zahlen in die Stellentafel schreiben.", r"4 Z 13 E = %s" % lz(1.0), "53"),
        ("mit Bündeln plus rechnen.", r"48 + 7: Einer %s, Ergebnis %s" % (lz(0.8), lz(0.9)), "15 Einer; 55"),
        ("mit Entbündeln minus rechnen.", r"52 $-$ 8: Tausch %s Z %s E, Ergebnis %s" % (lz(0.6), lz(0.7), lz(0.9)), "4 Z 12 E; 44"),
        ("Zehner zu Hundertern bündeln.", r"3 H 12 Z 4 E = %s" % lz(1.0), "424"),
        ("Zehntel bündeln.", r"0,8 + 0,6 = %s" % lz(1.0), "1,4"),
        ("Größen umrechnen.", r"260 cm = %s m %s cm" % (lz(0.6), lz(0.8)), "2 m 60 cm")])
    H.finish()


def standard():
    H = Heft(3, "kbu", 2, TIT, "Bündeln ohne Bild:\\\\Übertrag, Entbündeln, Kommazahlen und Größen.", T("HZE", [["3", "14", "5"], ["4", "4", "5"]], 1.6),
             "Trainieren ohne Bild \\enspace·\\enspace Brücken zum Fachunterricht \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Bündeln und Entbündeln werden ohne Material trainiert: in der Stellentafel, mit Übertrag, mit Kommazahlen, bei Größen und beim Teilen von links nach rechts.\par\smallskip
\textbf{Brücken.} Schriftliche Subtraktion (Entbündeln), schriftliche Division (von links nach rechts nach Stellenwerten) und Rechnen mit Zeit (Bündeln mit 60).\par\smallskip
\textbf{Zwischenschritte.} Jeder Tausch wird aufgeschrieben: \enquote{Ich tausche 1 Z in 10 E}. Erst danach wird gerechnet.\par\smallskip
\textbf{Ergänzungsverfahren.} Manche Kinder haben in der Grundschule das Ergänzen (\enquote{von 178 bis 532}) gelernt. Das Heft nutzt Abziehen mit Entbündeln, weil es direkt an das Bündeln anschließt. Kinder mit sicherem Ergänzungsverfahren dürfen dabei bleiben.""")
    H.kopf("", "Kurz und bündig: Bündeln", "", art="Vorweg")
    H.add(erklaer(r"""\textbf{Bündeln:} \enspace 10 E = 1 Z, \enspace 10 Z = 1 H, \enspace 10 Zehntel = 1 E\par\smallskip
\textbf{Entbündeln:} \enspace 1 Z = 10 E, \enspace 1 H = 10 Z, \enspace 1 E = 10 Zehntel\par\smallskip
\textbf{Plus:} \enspace 7 E + 8 E = 15 E = 1 Z 5 E (Übertrag)\par\smallskip
\textbf{Minus:} \enspace 52 $-$ 8 \enspace → \enspace 1 Z in 10 E tauschen \enspace → \enspace 4 Z 12 E $-$ 8 E = 4 Z 4 E\par\smallskip
\textbf{Teilen:} \enspace 72 : 3 \enspace → \enspace 7 Z : 3 = 2 Z Rest 1 Z \enspace → \enspace 1 Z = 10 E, 12 E : 3 = 4 E \enspace → \enspace 24"""))
    H.add(merke("Ich tausche immer 10 kleine in 1 großes oder 1 großes in 10 kleine. Jeden Tausch schreibe ich auf."))
    H.add(qr_box("Der QR-Code öffnet das Konzept „Bündeln und Entbündeln“ in den Seifferts Mathe-Werkzeugen."), r"\newpage")

    H.kopf(1, "Tauschen in der Stellentafel", "In jeder Spalte steht am Ende höchstens die Ziffer 9.")
    T1 = [(3, 14, 5), (2, 9, 23), (6, 17, 12), (0, 25, 18), (4, 0, 31), (7, 19, 19)]
    cells = []
    for i, (h, z, e) in enumerate(T1):
        n = 100 * h + 10 * z + e
        cells.append(M(A(i, r"%d H %d Z %d E\par\smallskip 1. Tausch: \linie\par\smallskip 2. Tausch: \linie\par\smallskip = %s" % (h, z, e, lz(1.3)))))
        H.sol(A(i, ""), "%d H %d Z %d E = %d" % (n // 100, n // 10 % 10, n % 10, n))
    H.add(r"\aufg{1}Bündle. Schreibe jeden Tausch auf.\par\medskip" + zellen(cells, "7mm"))
    T1b = [(403, "3 H 10 Z 3 E"), (520, "4 H 12 Z 0 E"), (700, "6 H 9 Z 10 E"), (305, "2 H 10 Z 5 E")]
    cells = []
    for i, (n, r) in enumerate(T1b):
        cells.append(M(A(i, r"%d = %s H %s Z %s E" % (n, lz(0.8), lz(0.8), lz(0.8)))))
        H.sol(A(i, ""), "%d = %s" % (n, r))
    H.add(r"\par\vspace{6mm}\aufg{2}Entbündle 1 H in 10 Z. Bei c) entbündle danach noch 1 Z in 10 E.\par\medskip" + zellen(cells, "6mm") + r"\newpage")

    H.kopf(2, "Addieren mit Übertrag", "Stelle für Stelle addieren. Bei 10 oder mehr bündeln und den Übertrag weitergeben.")
    T2 = [(258, 367), (476, 285), (389, 434), (167, 595)]
    cells = []
    for i, (a, b) in enumerate(T2):
        e = a % 10 + b % 10; z = a // 10 % 10 + b // 10 % 10 + e // 10; h = a // 100 + b // 100 + z // 10
        cells.append(M(A(i, r"\textbf{%d + %d}\par\smallskip E: %d + %d = %s \enspace→ %s Z %s E\par\smallskip Z: %d + %d + %s = %s \enspace→ %s H %s Z\par\smallskip H: %d + %d + %s = %s\par\smallskip Ergebnis: %s" % (a, b, a % 10, b % 10, lz(0.8), lz(0.6), lz(0.6), a // 10 % 10, b // 10 % 10, lz(0.6), lz(0.8), lz(0.6), lz(0.6), a // 100, b // 100, lz(0.6), lz(0.8), lz(1.2)))))
        H.sol(A(i, ""), "E: %d → %d Z %d E; Z: %d → %d H %d Z; H: %d; %d" % (e, e // 10, e % 10, z, z // 10, z % 10, h, a + b))
    H.add(r"\aufg{1}Rechne mit dem Gerüst.\par\medskip" + zellen(cells, "6mm"))
    T2b = [(347, 286), (598, 235)]
    cells = []
    for j, (a, b) in enumerate(T2b):
        cells.append(M(A(j, r"\textbf{%d + %d}\par\smallskip " % (a, b) + kfeld(2.0, 7.0))))
        H.sol(A(j, ""), "%d + %d = %d" % (a, b, a + b))
    H.add(r"\par\vspace{4mm}\aufg{2}Jetzt ohne Gerüst. Schreibe E, Z und H in eigene Zeilen.\par\medskip" + zellen(cells, "5mm"))
    H.add(kontrolle([str(a + b) for a, b in T2 + T2b], 22), r"\newpage")

    H.kopf(3, "Subtrahieren mit Entbündeln", "Reicht eine Stelle nicht, tausche ich bei der nächsten Stelle links.")
    T3 = [(532, 178), (604, 237), (721, 456), (900, 345)]
    cells = []
    for i, (a, b) in enumerate(T3):
        cells.append(M(A(i, r"\textbf{%d $-$ %d}\par\smallskip Tausch: %d = %s H %s Z %s E\par\smallskip E: %s \enspace Z: %s \enspace H: %s\par\smallskip Ergebnis: %s" % (a, b, a, lz(0.6), lz(0.7), lz(0.7), lz(1.1), lz(1.1), lz(1.1), lz(1.2)))))
        # Tausch so, dass jede Stelle reicht
        h, z, e = a // 100, a // 10 % 10, a % 10
        if e < b % 10: z -= 1; e += 10
        if z < b // 10 % 10: h -= 1; z += 10
        H.sol(A(i, ""), "%d = %d H %d Z %d E; E: %d − %d = %d; Z: %d − %d = %d; H: %d − %d = %d; %d" % (a, h, z, e, e, b % 10, e - b % 10, z, b // 10 % 10, z - b // 10 % 10, h, b // 100, h - b // 100, a - b))
    H.add(r"\aufg{1}Entbündle zuerst so, dass jede Stelle reicht. Dann rechne.\par\medskip" + zellen(cells, "6mm"))
    H.add(r"\par\vspace{6mm}\aufg{2}Jan rechnet 52 $-$ 27 = 35. Welchen Fehler macht er? Rechne richtig." + antwort(2))
    H.sol("2)", "Er rechnet 7 − 2 statt 2 − 7. Richtig: 1 Z in 10 E: 4 Z 12 E − 2 Z 7 E = 2 Z 5 E = 25")
    T3b = [(813, 457), (500, 263)]
    cells = []
    for j, (a, b) in enumerate(T3b):
        cells.append(M(A(j, r"\textbf{%d $-$ %d}\par\smallskip " % (a, b) + kfeld(2.0, 7.0))))
        H.sol(A(j, ""), "%d − %d = %d" % (a, b, a - b))
    H.add(r"\par\vspace{4mm}\aufg{3}Jetzt ohne Gerüst. Schreibe den Tausch und jede Stelle auf.\par\medskip" + zellen(cells, "5mm"))
    H.add(kontrolle([str(a - b) for a, b in T3 + T3b], 23), r"\newpage")

    H.kopf(4, "Kommazahlen bündeln", "Nach dem Komma: 10 Hundertstel = 1 Zehntel, 10 Zehntel = 1 Einer.")
    T4 = [("3,7 + 2,5", "7 + 5 = 12 Zehntel = 1 E 2 Zehntel; 3 + 2 + 1 = 6; 6,2"), ("4,3 − 1,8", "1 E in 10 Zehntel: 3 E 13 Zehntel; 13 − 8 = 5; 3 − 1 = 2; 2,5"),
          ("0,46 + 0,38", "6 + 8 = 14 Hundertstel = 1 Zehntel 4 Hundertstel; 4 + 3 + 1 = 8 Zehntel; 0,84"), ("2,05 − 0,48", "1 E 9 Zehntel 15 Hundertstel; 15 − 8 = 7; 9 − 4 = 5; 1 − 0 = 1; 1,57"),
          ("5,6 + 4,4", "6 + 4 = 10 Zehntel = 1 E; 5 + 4 + 1 = 10; 10"), ("7 − 2,3", "7 = 6 E 10 Zehntel; 10 − 3 = 7; 6 − 2 = 4; 4,7")]
    cells = []
    for i, (t, s) in enumerate(T4):
        cells.append(M(A(i, r"\textbf{%s}\par\smallskip Tausch: \linie\par\smallskip " % t.replace("−", "$-$") + kfeld(1.5, 7.0))))
        H.sol(A(i, t), s)
    H.add(r"\aufg{1}Rechne Stelle für Stelle. Schreibe den Tausch auf.\par\medskip" + zellen(cells, "6mm"))
    H.add(kontrolle(["6,2", "2,5", "0,84", "1,57", "10", "4,7"], 24), r"\newpage")

    H.kopf(5, "Größen bündeln und entbündeln", "Die Umrechnungszahl sagt, wie viele kleine Einheiten ein Bündel sind.")
    T5 = [("2 m 35 cm", "235 cm", "2,35 m"), ("4 kg 80 g", "4080 g", "4,08 kg"), ("3 € 5 ct", "305 ct", "3,05 €"), ("1 km 250 m", "1250 m", "1,25 km"), ("7 m 6 cm", "706 cm", "7,06 m"), ("12 kg 500 g", "12\\,500 g", "12,5 kg")]
    rows = [[a, "", ""] for a, b, c in T5]
    H.add(r"\aufg{1}Schreibe in der kleinen Einheit und mit Komma.\par\medskip" + stelltafel(["mit zwei Einheiten", "kleine Einheit", "mit Komma"], rows, w=4.2))
    for i, (a, b, c) in enumerate(T5): H.sol(A(i, a), "%s = %s = %s" % (a, b.replace("\\,", " "), c))
    T5b = [("1,5 m + 75 cm", "150 cm + 75 cm = 225 cm = 2,25 m"), ("3 kg − 450 g", "3000 g − 450 g = 2550 g = 2,55 kg"), ("2,40 € + 85 ct", "240 ct + 85 ct = 325 ct = 3,25 €"), ("5 km − 1200 m", "5000 m − 1200 m = 3800 m = 3,8 km")]
    cells = []
    for j, (t, s) in enumerate(T5b):
        cells.append(M(A(j, r"%s\par\smallskip = \linie\par\smallskip = \linie" % t.replace("−", "$-$"))))
        H.sol(A(j, t), s)
    H.add(r"\par\vspace{6mm}\aufg{2}Erst in die gleiche Einheit umrechnen, dann rechnen.\par\medskip" + zellen(cells, "7mm") + r"\newpage")

    H.kopf(6, "Teilen von links nach rechts", "Ich teile Stelle für Stelle, beginnend beim größten Stellenwert. Ein Rest wird entbündelt.")
    T6 = [(72, 3), (96, 4), (84, 6), (91, 7), (75, 5), (98, 7)]
    cells = []
    for i, (a, m) in enumerate(T6):
        z, e = a // 10, a % 10; q1, r1 = divmod(z, m); ee = r1 * 10 + e
        cells.append(M(A(i, r"\textbf{%d : %d}\par\smallskip %d Z : %d = %s Z Rest %s Z\par\smallskip Rest entbündeln: %s E + %d E = %s E\par\smallskip %s E : %d = %s E \enspace Ergebnis: %s" % (a, m, z, m, lz(0.6), lz(0.6), lz(0.8), e, lz(0.8), lz(0.8), m, lz(0.7), lz(1.0)))))
        H.sol(A(i, ""), "%d Z : %d = %d Z Rest %d Z; %d E + %d E = %d E; %d E : %d = %d E; %d" % (z, m, q1, r1, r1 * 10, e, ee, ee, m, ee // m, a // m))
    H.add(r"\aufg{1}Rechne mit dem Gerüst.\par\medskip" + zellen(cells, "5mm"))
    T6b = [(87, 3), (92, 4)]
    cells = []
    for j, (a, m) in enumerate(T6b):
        cells.append(M(A(j, r"\textbf{%d : %d}\par\smallskip " % (a, m) + kfeld(1.5, 7.0))))
        H.sol(A(j, ""), "%d Z : %d = %d Z Rest %d Z; %d E : %d = %d E; %d" % (a // 10, m, a // 10 // m, a // 10 % m, a // 10 % m * 10 + a % 10, m, (a // 10 % m * 10 + a % 10) // m, a // m))
    H.add(r"\par\vspace{3mm}\aufg{2}Jetzt ohne Gerüst.\par\medskip" + zellen(cells, "5mm"))
    H.add(kontrolle([str(a // m) for a, m in T6 + T6b], 26), r"\newpage")

    H.kopf("A", "Schriftlich subtrahieren", "Das Entbündeln wird kurz aufgeschrieben: Der getauschte Zehner wird durchgestrichen.", art="Brücke")
    H.add(erklaer(r"""\textbf{532 $-$ 178}\par\smallskip
Einer: 2 Einer reichen nicht für 8. Ich tausche 1 Z in 10 E: 12 $-$ 8 = 4.\par
Zehner: Es sind nur noch 2 Z. Sie reichen nicht für 7. Ich tausche 1 H in 10 Z: 12 $-$ 7 = 5.\par
Hunderter: 4 $-$ 1 = 3. \enspace \textbf{Ergebnis: 354}""", stelltafel(["H", "Z", "E"], [["\\durch{5}\\,4", "\\durch{3}\\,\\durch{2}\\,12", "\\durch{2}\\,12"], ["$-$ 1", "7", "8"], ["3", "5", "4"]], w=1.4), lw="0.58"))
    TA = [(624, 358), (803, 467), (715, 289), (430, 176)]
    cells = []
    for i, (a, b) in enumerate(TA):
        cells.append(M(A(i, r"\textbf{%d $-$ %d}\par\smallskip " % (a, b) + stelltafel(["", "H", "Z", "E"], [["\\small Tausch", " ", " ", " "], [" ", " ", " ", " "], ["$-$", " ", " ", " "], [" ", " ", " ", " "]], w=1.5))))
        H.sol(A(i, ""), "%d − %d = %d" % (a, b, a - b))
    H.add(r"\aufg{1}Rechne schriftlich. Schreibe jeden Tausch in die Tafel.\par\medskip" + zellen(cells, "6mm") + r"\newpage")

    H.kopf("B", "Schriftlich dividieren", "Wie in Training 6: Ich beginne beim größten Stellenwert. Der Rest wird in die nächste Stelle entbündelt.", art="Brücke")
    H.add(erklaer(r"""\textbf{852 : 4}\par\smallskip
8 H : 4 = 2 H. \enspace 5 Z : 4 = 1 Z Rest 1 Z. \par
1 Z = 10 E, dazu 2 E: 12 E : 4 = 3 E.\par\smallskip
\textbf{852 : 4 = 213}. \enspace Probe: 213 \mal 4 = 852.\par\medskip
Kurz geschrieben (Normalverfahren), jede Ziffer an ihrer Stelle:\par\smallskip """ + pic(normal(852, 4)[0]) + r"""\par\smallskip
\textbf{Achtung:} Bei 156 : 4 ist 1 H kleiner als 4. Dann entbündle ich sofort: 15 Z : 4 = 3 Z Rest 3 Z. Das Ergebnis beginnt mit 3 Z, nicht mit 0 H."""))
    TB = [(936, 4), (728, 7), (156, 4), (984, 8), (245, 7), (873, 3)]
    cells = []
    for i, (a, m) in enumerate(TB):
        cells.append(M(A(i, r"\textbf{%d : %d}\par\smallskip " % (a, m) + kfeld(4.0, 7.5) + r"\par\smallskip Probe: \linie")))
        h = a // 100; r = h % m; z = r * 10 + a // 10 % 10; r2 = z % m; e = r2 * 10 + a % 10
        if h >= m: H.sol(A(i, ""), "%d H : %d = %d H Rest %d H; %d Z : %d = %d Z Rest %d Z; %d E : %d = %d E; %d; Probe %d · %d = %d" % (h, m, h // m, r, z, m, z // m, r2, e, m, e // m, a // m, a // m, m, a))
        else: H.sol(A(i, ""), "%d H < %d, also gleich %d Z : %d = %d Z Rest %d Z; %d E : %d = %d E; %d; Probe %d · %d = %d" % (h, m, z, m, z // m, r2, e, m, e // m, a // m, a // m, m, a))
    H.add(r"\aufg{1}Teile von links nach rechts. Schreibe Rest und Tausch auf.\par\medskip" + zellen(cells, "6mm") + r"\newpage")

    H.kopf("C", "Rechnen mit Zeit", "Bei der Zeit wird mit 60 gebündelt: 60 s = 1 min, 60 min = 1 h.", art="Brücke")
    TC = [("2 h 45 min + 1 h 30 min", "3 h 75 min = 4 h 15 min"), ("3 h 20 min − 1 h 45 min", "1 h in 60 min: 2 h 80 min − 1 h 45 min = 1 h 35 min"), ("145 min = □ h □ min", "2 h 25 min"), ("3 h 10 min = □ min", "190 min"), ("8:40 Uhr + 35 min", "9:15 Uhr"), ("10:05 Uhr − 20 min", "9:45 Uhr")]
    cells = []
    for i, (t, s) in enumerate(TC):
        cells.append(M(A(i, r"%s\par\smallskip Tausch: \linie\par\smallskip = \linie" % t.replace("−", "$-$"))))
        H.sol(A(i, t), s)
    H.add(r"\aufg{1}Rechne. Schreibe den Tausch mit 60 auf.\par\medskip" + zellen(cells, "8mm"))
    H.add(r"\par\vspace{6mm}\aufg{2}Warum ist 1,5 h nicht 1 h 50 min?" + antwort(2) + r"\newpage")
    H.sol("2)", "0,5 h ist eine halbe Stunde = 30 min. Bei der Zeit wird mit 60 gebündelt, nicht mit 100.")
    H.finish()


def plus():
    H = Heft(3, "kbu", 3, TIT, "Bündeln erforschen:\\\\andere Bündel, Rätsel und Begründungen.", T(["8er", "4er", "2er", "1er"], [["1", "0", "1", "1"]], 1.3),
             "Andere Bündel \\enspace·\\enspace Rätsel \\enspace·\\enspace Begründen \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Kinder, die das Bündeln sicher beherrschen, untersuchen andere Bündelgrößen (2, 5, 60), lösen Plättchen-Rätsel in der Stellentafel, begründen Teilbarkeitsregeln über das Entbündeln und vergleichen mit den römischen Zahlen.\par\smallskip
\textbf{Zwischenschritte.} Jede Lösung zeigt den Tausch oder eine Tabelle. Begründungen enthalten ein \enquote{weil}.""")
    H.kopf(1, "Bündeln mit anderen Zahlen", "Im Zehnersystem bündeln wir mit 10. Man kann auch mit 5 oder mit 2 bündeln.")
    H.add(erklaer(r"""\textbf{Fünferbündel:} 5 Einer sind 1 Fünfer. 5 Fünfer sind 1 Fünfundzwanziger.\par
13 Würfel = 2 Fünfer und 3 Einer. Man schreibt $(23)_5$.\par\smallskip
\textbf{Zweierbündel:} Bündel aus 1, 2, 4, 8, 16 usw. Beispiel: 13 = 8 + 4 + 1 = $(1101)_2$."""))
    T1 = [19, 27, 8, 31]
    def base(n, b):
        d = ""
        while n: d = str(n % b) + d; n //= b
        return d or "0"
    cells = []
    for i, n in enumerate(T1):
        cells.append(M(A(i, r"%d mit Fünferbündeln: \linie\par\smallskip %d mit Zweierbündeln: \linie" % (n, n))))
        H.sol(A(i, str(n)), "(%s)$_5$; (%s)$_2$" % (base(n, 5), base(n, 2)))
    H.add(r"\aufg{1}Bündle. Schreibe die Tauschschritte ins Rechenfeld.\par\medskip" + zellen(cells, "7mm") + r"\par\smallskip" + kfeld(3.0))
    H.add(r"\par\vspace{4mm}\aufg{2}Welche Ziffern braucht man beim Bündeln mit 5? Welche mit 2? Begründe." + antwort(2) + r"\newpage")
    H.sol("2)", "Mit 5: 0 bis 4, mit 2: 0 und 1, weil bei 5 (bzw. 2) Stück schon gebündelt wird.")
    H.kopf(2, "Plättchen in der Stellentafel", "Lege Plättchen in die Stellentafel H Z E. Jedes Plättchen zählt so viel wie seine Spalte.")
    H.add(r"\aufg{1}Welche Zahlen kann man mit genau 3 Plättchen legen? Finde alle. Ordne sie.\par\smallskip" + kfeld(4.0) + antwort(1) + r"\par\vspace{4mm}")
    p3 = sorted(100 * h + 10 * z + (3 - h - z) for h in range(4) for z in range(4 - h))
    H.sol("1)", ", ".join(map(str, p3)) + " (%d Zahlen)" % len(p3))
    H.add(r"\aufg{2}Die Anzahl der Plättchen heißt Quersumme. Was haben die Zahlen aus Aufgabe 1 gemeinsam, wenn man sie durch 3 teilt?" + antwort(2) + r"\par\vspace{4mm}")
    H.sol("2)", "Alle haben die Quersumme 3 und sind durch 3 teilbar.")
    H.add(r"\aufg{3}Wie viele Zahlen kann man mit genau 4 Plättchen legen? Findest du eine Regel?\par\smallskip" + kfeld(3.0) + antwort(1) + r"\newpage")
    p4 = [1 for h in range(5) for z in range(5 - h)]
    H.sol("3)", "%d Zahlen. Mit 1, 2, 3, 4 Plättchen: 3, 6, 10, 15 Zahlen; die Anzahl wächst um 3, 4, 5 …" % len(p4))
    H.kopf(3, "Die Neunerregel begründen", "Eine Zahl ist durch 9 teilbar, wenn ihre Quersumme durch 9 teilbar ist. Warum?")
    H.add(erklaer(r"""1 Zehner = 9 + 1. \enspace 1 Hunderter = 99 + 1.\par
Jedes Plättchen in der Stellentafel ist ein Vielfaches von 9 plus 1.\par
\textbf{342} = 3 \mal 99 + 4 \mal 9 + (3 + 4 + 2)."""))
    H.add(r"\aufg{1}Zerlege wie im Kasten: 513, 726, 1008. Prüfe, ob sie durch 9 teilbar sind.\par\smallskip" + kfeld(4.0) + r"\par\vspace{4mm}")
    H.sol("1)", "513 = 5 · 99 + 1 · 9 + 9: Quersumme 9, durch 9 teilbar; 726: Quersumme 15, nicht durch 9 (Rest 6); 1008 = 999 + 9: Quersumme 9, teilbar")
    H.add(r"\aufg{2}Begründe die Dreierregel mit demselben Trick." + antwort(3) + r"\par\vspace{4mm}")
    H.sol("2)", "99, 9, 999 sind auch durch 3 teilbar. Also hat die Zahl beim Teilen durch 3 denselben Rest wie ihre Quersumme.")
    H.add(r"\aufg{3}Gibt es auch eine Elferregel? Tipp: 10 = 11 $-$ 1, 100 = 99 + 1. Untersuche 121, 594, 1001.\par\smallskip" + kfeld(3.0) + antwort(1) + r"\newpage")
    H.sol("3)", "Ja: abwechselnde Quersumme. 121: 1 − 2 + 1 = 0, teilbar; 594: 4 − 9 + 5 = 0, teilbar; 1001: 1 − 0 + 0 − 1 = 0, teilbar")
    H.kopf(4, "Römische Zahlen", "Die Römer haben auch gebündelt, aber ohne Stellentafel und ohne Null.")
    H.add(erklaer(r"""I = 1, \enspace V = 5, \enspace X = 10, \enspace L = 50, \enspace C = 100, \enspace D = 500, \enspace M = 1000\par
Kleinere Zeichen rechts werden addiert: XVII = 17. Ein kleineres Zeichen links wird abgezogen, aber nur I vor V und X, X vor L und C, C vor D und M: IX = 9, XL = 40, CM = 900."""))
    T4 = [("XXVII", "27"), ("XCIV", "94"), ("MMXXVI", "2026"), ("CDXLIV", "444")]
    T4b = [(38, "XXXVIII"), (99, "XCIX"), (1492, "MCDXCII"), (3888, "MMMDCCCLXXXVIII")]
    cells = [M(A(i, r"%s = %s" % (r, lz(1.4)))) for i, (r, z) in enumerate(T4)] + [M(A(4 + i, r"%d = \linie" % n)) for i, (n, r) in enumerate(T4b)]
    for i, (r, z) in enumerate(T4): H.sol(A(i, ""), "%s = %s" % (r, z))
    for i, (n, r) in enumerate(T4b): H.sol(A(4 + i, ""), "%d = %s" % (n, r))
    H.add(r"\aufg{1}Übersetze.\par\medskip" + zellen(cells, "7mm"))
    H.add(r"\par\vspace{6mm}\aufg{2}Rechne MCCXLVIII + CCCLXV einmal römisch (bündeln!) und einmal mit unseren Ziffern. Was ist leichter? Warum?\par\smallskip" + kfeld(3.0) + antwort(2) + r"\newpage")
    H.sol("2)", "1248 + 365 = 1613 = MDCXIII. Mit Stellentafel leichter: Jede Ziffer hat ihren Platz, die Null hält leere Stellen frei.")
    H.kopf(5, "Zeit und andere Bündel", "Zeit bündelt mit 60, der Tag mit 24, die Woche mit 7.")
    T5 = [("Wie viele Sekunden hat ein Tag?", "24 · 60 · 60 = 86 400 s"), ("10 000 Sekunden sind wie viele h, min, s?", "10 000 s = 166 min 40 s = 2 h 46 min 40 s"),
          ("Wie viele Minuten hat eine Woche?", "7 · 24 · 60 = 10 080 min"), ("Wie alt bist du in Tagen (ungefähr)?", "z.\\,B. 11 · 365 Tage ≈ 4015 Tage, dazu die Schalttage")]
    for i, (t, s) in enumerate(T5):
        H.add(r"\aufg{%d}%s\par\smallskip" % (i + 1, t) + kfeld(2.0) + antwort(1) + r"\par\vspace{3mm}")
        H.sol("%d)" % (i + 1), s)
    H.add(r"\newpage")
    H.kopf(6, "Offene Aufgaben", "Mehrere Lösungen sind möglich. Schreibe deine Überlegungen auf.")
    H.add(r"\aufg{1}Erfinde ein eigenes Bündelsystem (zum Beispiel mit 3). Schreibe die Zahlen 1 bis 20 darin auf.\par\smallskip" + kfeld(5.0) + r"\par\vspace{4mm}")
    H.sol("1)", "Mit 3: 1, 2, 10, 11, 12, 20, 21, 22, 100, 101, … 20 = (202)$_3$")
    H.add(r"\aufg{2}Mit welchen 4 Gewichtsstücken kann man alle Gewichte von 1 g bis 15 g abwiegen (nur auf eine Waagschale)? Was hat das mit Zweierbündeln zu tun?\par\smallskip" + kfeld(4.0) + antwort(2) + r"\newpage")
    H.sol("2)", "1 g, 2 g, 4 g, 8 g: Jede Zahl bis 15 ist eine Zweierbündel-Zahl mit 4 Stellen.")
    H.finish()


{1: basis, 2: standard, 3: plus}[LV]()
