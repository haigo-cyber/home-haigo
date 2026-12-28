# Konzeptheft 4: Zahlenstrahl – Basis, Standard, Plus
from heftlib import *

LV = int(os.environ.get("LEVEL", "1"))
TIT = "Zahlenstrahl"
ABCm = "ABCDEFGH"


def ablesen(a, b, step, big, vals, W=14.0, labs="big", numfmt=None):
    """Zahlenstrahl mit Punkten A, B, C …; Kinder schreiben die Zahlen auf"""
    pic_ = zstrahl(a, b, step, big=big, W=W, labs=labs, marks=[(v, ABCm[i]) for i, v in enumerate(vals)], numfmt=numfmt)
    zeile = r" \quad ".join(r"%s = %s" % (ABCm[i], lz(1.2)) for i in range(len(vals)))
    return pic_ + r"\par\smallskip " + zeile


def basis():
    H = Heft(4, "kzs", 1, TIT, "Jede Zahl hat ihren Platz:\\\\finden, springen, runden.", zstrahl(0, 10, 1, W=10, jumps=[(3, 7, "+4", True)], marks=[(3, ""), (7, "")]),
             "Verstehen mit Bild \\enspace·\\enspace Üben mit Bild \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Der Zahlenstrahl zeigt die Ordnung der Zahlen: weiter rechts heißt größer. Er macht Plus und Minus zu Sprüngen, Ergänzen zum Abstand, Mal und Geteilt zu gleichen Sprüngen, Runden zur Frage \enquote{Welcher Zehner ist näher?} und zeigt Zehntel zwischen den ganzen Zahlen.\par\smallskip
\textbf{Wichtig.} Erst die Einteilung bestimmen: Wie groß ist ein kleiner Schritt? Das wird bei jeder Ableseaufgabe aufgeschrieben.\par\smallskip
\textbf{Material.} Zahlenstrahl an der Tafel, Maßband, Zahlenkarten zum Hinlegen.\par\smallskip
\textbf{Häufige Fehler.} Striche werden gezählt statt Abstände. Beim Ablesen wird die Einteilung nicht beachtet (bei Zehnerschritten wird 1 pro Strich gezählt).""")
    legende(H, r"""\begin{tabular}{@{}ll@{}}
\textbf{der Zahlenstrahl} & eine Linie, auf der jede Zahl ihren Platz hat\\
\textbf{der Strich} & eine Markierung auf dem Zahlenstrahl\\
\textbf{der Schritt} & der Abstand von einem Strich zum nächsten\\
\textbf{die Schrittgröße} & wie viel ein Schritt ist, zum Beispiel 1 oder 10\\
\textbf{der Sprung} & ein Bogen von einer Zahl zu einer anderen Zahl\\
\textbf{ergänzen} & bis zu einer Zahl springen und zählen, wie weit\\
\textbf{runden} & zum näheren Zehner gehen\\
\textbf{≈} & ungefähr gleich\\
\textbf{das Zehntel} & ein Einer in 10 gleiche Teile geteilt\\
\end{tabular}""", "Der QR-Code öffnet das Konzept „Zahlenstrahl“ in den Seifferts Mathe-Werkzeugen.")

    # 1
    H.kopf(1, "Zahlen finden bis 20", "")
    H.add(erklaer2(r"""Auf dem Zahlenstrahl hat jede Zahl ihren Platz. \textbf{Weiter rechts heißt größer.}\par
Die langen Striche sind 0, 5, 10, 15, 20. Von Strich zu Strich ist ein Schritt. Jeder Schritt ist 1.\par\medskip
Der Punkt A steht bei \textbf{7}: zwei Schritte nach der 5.""", zstrahl(0, 20, 1, big=5, W=15, marks=[(7, "A")])))
    H.add(merke("Ich suche den nächsten langen Strich. Dann zähle ich die kleinen Schritte."))
    H.add(jetztdu("Welche Zahlen sind das?", [ablesen(0, 20, 1, 5, [3, 9, 14, 18], W=15)], "4mm", spalten=1))
    for i, v in enumerate([3, 9, 14, 18]): H.sol(ABCm[i], str(v))
    H.add(r"\newpage")
    cells = []
    for k, vals in enumerate([[2, 6, 11, 17], [4, 10, 13, 19], [1, 8, 15, 16]]):
        cells.append(A(k, ablesen(0, 20, 1, 5, vals, W=15)))
        H.sol(A(k, ""), ", ".join("%s = %d" % (ABCm[i], v) for i, v in enumerate(vals)))
    cells.append(A(3, r"Trage ein: 4, 12, 20. Male einen Punkt und schreibe die Zahl darüber.\par\smallskip " + zstrahl(0, 20, 1, big=5, W=15)))
    H.sol(A(3, ""), "4: vier Schritte nach 0; 12: zwei nach 10; 20: ganz rechts")
    ueben(H, 1, "Zahlen finden bis 20", "Schreibe die Zahlen zu den Buchstaben.", cells, ["2", "6", "10", "13", "16", "19"], spalten=1)

    # 2
    H.kopf(2, "Zahlen finden bis 100", "")
    H.add(erklaer2(r"""Hier sind die langen Striche die Zehner: 0, 10, 20, … 100.\par
Ein kleiner Schritt ist \textbf{1}. Der Punkt A steht bei \textbf{43}: drei Schritte nach der 40.\par\medskip
Bei einem anderen Zahlenstrahl ist ein Schritt \textbf{10}. Dann steht B bei \textbf{70}.""", zstrahl(30, 60, 1, big=10, W=15, marks=[(43, "A")]) + r"\par\medskip " + zstrahl(0, 100, 10, big=50, W=15, labs="big", marks=[(70, "B")])))
    H.add(merke("Zuerst frage ich: Wie viel ist ein kleiner Schritt? Dann lese ich ab."))
    H.add(jetztdu("Ein kleiner Schritt ist hier %s. Welche Zahlen sind das?" % lz(0.8), [ablesen(50, 80, 1, 10, [52, 67, 75], W=15)], "4mm", spalten=1))
    H.sol("Jetzt du", "Ein Schritt ist 1; A = 52, B = 67, C = 75")
    H.add(r"\newpage")
    cells = []
    for k, (a, b, st, bg, vals) in enumerate([(0, 100, 10, 50, [20, 60, 90]), (20, 50, 1, 10, [24, 38, 46]), (0, 100, 5, 10, [15, 45, 85]), (60, 100, 2, 10, [64, 78, 96])]):
        cells.append(A(k, r"Ein Schritt ist %s.\par\smallskip " % lz(0.8) + ablesen(a, b, st, bg, vals, W=15)))
        H.sol(A(k, ""), "Ein Schritt ist %d; " % st + ", ".join("%s = %d" % (ABCm[i], v) for i, v in enumerate(vals)))
    ueben(H, 2, "Zahlen finden bis 100", "Wie groß ist ein Schritt? Schreibe es zuerst auf. Lies dann die Zahlen ab.", cells, ["10", "1", "5", "2"], spalten=1)

    # 3
    # Stufe 3: bis 1000
    H.kopf(3, "Zahlen finden bis 1000", "")
    H.add(erklaer2(r"""Bis 1000 sind die langen Striche die Hunderter: 0, 100, 200, … 1000. Ein kleiner Schritt ist hier \textbf{10}.\par
Der Punkt A steht bei \textbf{430}: drei Schritte nach der 400.\par\medskip
Vergrößert (wie mit der Lupe) sind die Schritte 1: Der Punkt B steht bei \textbf{437}.""", zstrahl(0, 1000, 10, big=100, W=15, marks=[(430, "A")]) + r"\par\medskip " + zstrahl(430, 440, 1, big=10, W=15, labs="all", marks=[(437, "B")])))
    H.add(merke("Ich frage immer zuerst: Wie groß ist ein Schritt? 1, 10 oder 100?"))
    H.add(jetztdu("Ein Schritt ist hier %s. Welche Zahlen sind das?" % lz(0.8), [ablesen(0, 1000, 10, 100, [120, 380, 650, 910], W=15)], "4mm", spalten=1), r"\newpage")
    H.sol("Jetzt du", "Ein Schritt ist 10; A = 120, B = 380, C = 650, D = 910")
    H.add()
    cells = []
    for k, (a, b, st, bg, vals) in enumerate([(0, 1000, 100, 500, [200, 600, 900]), (300, 400, 10, 50, [320, 370, 390]), (700, 800, 5, 50, [715, 745, 790]), (500, 600, 2, 10, [506, 548, 592])]):
        cells.append(A(k, r"Ein Schritt ist %s.\par\smallskip " % lz(0.8) + ablesen(a, b, st, bg, vals, W=15)))
        H.sol(A(k, ""), "Ein Schritt ist %d; " % st + ", ".join("%s = %d" % (ABCm[i], v) for i, v in enumerate(vals)))
    ueben(H, 3, "Zahlen finden bis 1000", "Wie groß ist ein Schritt? Schreibe es zuerst auf. Lies dann die Zahlen ab.", cells, ["100", "10", "5", "2"], spalten=1)

    H.kopf(4, "Ergänzen mit Sprüngen", "")
    H.add(erklaer2(r"""\textbf{Von 37 bis 60. Wie weit ist das?}\par
Erst bis zum nächsten Zehner: 37 \enspace→\enspace 40 sind \textbf{3}.\par
Dann bis 60: 40 \enspace→\enspace 60 sind \textbf{20}.\par\medskip
Zusammen: 3 + 20 = \textbf{23}. \enspace Also 37 + 23 = 60.""", zstrahl(30, 60, 1, big=10, W=15, jumps=[(37, 40, "+3", True), (40, 60, "+20", True)], marks=[(37, "37")])))
    H.add(merke("Beim Ergänzen springe ich erst zum nächsten Zehner, dann weiter. Am Ende rechne ich die Sprünge zusammen: 3 + 20 = 23."))
    J = [(46, 70), (28, 50)]
    cells = []
    for i, (a, b) in enumerate(J):
        z = (a // 10 + 1) * 10
        cells.append(A(i, r"Von %d bis %d: \enspace %s + %s = %s, \enspace also %d + %s = %d" % (a, b, lz(0.8), lz(0.9), lz(0.9), a, lz(0.9), b) + r"\par\smallskip " + zstrahl(a // 10 * 10, (b + 9) // 10 * 10, 1, big=10, W=15)))
        H.sol(A(i, ""), "%d + %d = %d; %d + %d = %d" % (z - a, b - z, b - a, a, b - a, b))
    H.add(jetztdu("Zeichne beide Sprünge ein. Schreibe sie in die Rechnung.", cells, "3mm", spalten=1), r"\newpage")
    U = [(54, 80), (17, 40), (72, 100), (35, 61), (48, 83)]
    cells = []
    for i, (a, b) in enumerate(U):
        z = (a // 10 + 1) * 10
        cells.append(A(i, r"Von %d bis %d: \enspace %s + %s = %s" % (a, b, lz(0.8), lz(0.9), lz(0.9)) + r"\par\smallskip " + zstrahl(a // 10 * 10, (b + 9) // 10 * 10, 1, big=10, W=15)))
        H.sol(A(i, ""), "%d + %d = %d" % (z - a, b - z, b - a))
    ueben(H, 4, "Ergänzen mit Sprüngen", "Springe zuerst zum nächsten Zehner. Zeichne beide Sprünge ein. Schreibe sie auf.", cells, [str(b - a) for a, b in U], spalten=1)

    # 4
    H.kopf(5, "Mal und Geteilt als Sprünge", "")
    H.add(erklaer2(r"""\textbf{3 \mal 4}: Drei Sprünge, jeder ist 4 lang. Ich lande bei \textbf{12}.\par
\textbf{12 : 4}: Wie viele 4er-Sprünge passen von 12 zurück bis 0? \textbf{3} Sprünge.""", zstrahl(0, 16, 1, big=4, W=15, labs="big", jumps=[(0, 4, "4", True), (4, 8, "4", True), (8, 12, "4", True)])))
    H.add(merke("Malnehmen heißt: gleich große Sprünge nach vorn. Teilen heißt: zählen, wie viele gleich große Sprünge zurück bis 0 passen."))
    cells = []
    for i, (n, s) in enumerate([(4, 3), (5, 2)]):
        cells.append(A(i, r"%d \mal %d = %s \enspace und \enspace %d : %d = %s" % (n, s, lz(0.9), n * s, s, lz(0.9)) + r"\par\smallskip " + zstrahl(0, 20, 1, big=5, W=15)))
        H.sol(A(i, ""), "%d · %d = %d; %d : %d = %d" % (n, s, n * s, n * s, s, n))
    H.add(jetztdu("Zeichne die Sprünge ein. Rechne beide Aufgaben aus.", cells, "4mm", spalten=1), r"\newpage")
    U = [(3, 5), (6, 3), (4, 4), (2, 9), (5, 4)]
    cells = []
    for i, (n, s) in enumerate(U):
        cells.append(A(i, r"%d : %d = %s, \enspace denn %s \mal %d = %d" % (n * s, s, lz(0.9), lz(0.9), s, n * s) + r"\par\smallskip " + zstrahl(0, 20, 1, big=5, W=15)))
        H.sol(A(i, ""), "%d : %d = %d, denn %d · %d = %d" % (n * s, s, n, n, s, n * s))
    ueben(H, 5, "Geteilt als Sprünge", "Springe von der Zahl rückwärts bis 0. Zähle die Sprünge.", cells, [str(n) for n, s in U], spalten=1)

    # 5
    H.kopf(6, "Runden", "")
    H.add(erklaer2(r"""\textbf{Ist 47 näher an 40 oder an 50?}\par
Von 47 bis 50 sind 3 Schritte, bis 40 sind 7. \enspace \textbf{47 ≈ 50}.\par\medskip
Bei der Mitte (45) runde ich auf: 45 ≈ 50.""", zstrahl(40, 50, 1, W=15, labs="all", marks=[(47, "47")], seg=(45, 50))))
    H.add(merke("Ich runde zum näheren Zehner. Ist die Einerziffer 5, 6, 7, 8 oder 9, runde ich auf. Ist sie 0, 1, 2, 3 oder 4, runde ich ab."))
    cells = []
    for i, n in enumerate([62, 38, 86, 91]):
        cells.append(M(A(i, r"%d ist näher an %s. \enspace %d ≈ %s" % (n, lz(0.9), n, lz(0.9)))))
        r = (n + 5) // 10 * 10
        H.sol(A(i, ""), "%d ≈ %d" % (n, r))
    H.add(jetztdu("Welcher Zehner ist näher?", cells, "6mm"), r"\newpage")
    U = [24, 56, 73, 15, 99]
    cells = []
    for i, n in enumerate(U):
        cells.append(A(i, r"Wo liegt %d? Runde.\par\smallskip " % n + zstrahl(n // 10 * 10, n // 10 * 10 + 10, 1, W=15, labs="all", marks=[(n, "")]) + r"\par\smallskip Bis %d: %s Schritte. \quad Bis %d: %s Schritte. \quad %d ≈ %s" % (n // 10 * 10, lz(0.7), n // 10 * 10 + 10, lz(0.7), n, lz(1.0))))
        H.sol(A(i, ""), "%d ≈ %d" % (n, (n + 5) // 10 * 10))
    ueben(H, 6, "Runden", "Zähle die Schritte zu beiden Zehnern. Welcher Zehner ist näher?", cells, [str((n + 5) // 10 * 10) for n in U], spalten=1)

    # 6
    H.kopf(7, "Zehntel am Zahlenstrahl", "")
    H.add(erklaer2(r"""Zwischen 0 und 1 teile ich in \textbf{10 gleiche Schritte}. Jeder Schritt ist \textbf{1 Zehntel = 0,1}.\par
Der Punkt A steht bei \textbf{0,6}. Der Punkt B steht bei \textbf{1,3}: 1 Einer und 3 Zehntel.""", zstrahl(0, 2, 0.1, big=1, W=15, marks=[(0.6, "A"), (1.3, "B")])))
    H.add(merke("Zwischen zwei ganzen Zahlen liegen 10 Zehntel. 10 Zehntel sind 1 Einer."))
    H.add(jetztdu("Welche Zahlen sind das?", [ablesen(0, 2, 0.1, 1, [0.4, 0.9, 1.5, 1.8], W=15)], "4mm", spalten=1), r"\newpage")
    for i, v in enumerate([0.4, 0.9, 1.5, 1.8]): H.sol(ABCm[i], de(v))
    H.add()
    cells = []
    for k, (a, b, vals) in enumerate([(0, 2, [0.2, 0.7, 1.1, 1.6]), (2, 4, [2.3, 2.5, 3.4, 3.9]), (5, 7, [5.1, 5.8, 6.2, 6.7])]):
        cells.append(A(k, ablesen(a, b, 0.1, 1, vals, W=15)))
        H.sol(A(k, ""), ", ".join("%s = %s" % (ABCm[i], de(v)) for i, v in enumerate(vals)))
    cells.append(A(3, r"Trage ein: 0,5; \enspace 1,2; \enspace 1,9\par\smallskip " + zstrahl(0, 2, 0.1, big=1, W=15)))
    H.sol(A(3, ""), "0,5 in der Mitte zwischen 0 und 1; 1,2 zwei Schritte nach 1; 1,9 ein Schritt vor 2")
    ueben(H, 7, "Zehntel am Zahlenstrahl", "Welche ganze Zahl steht links vom Punkt? Zähle von dort die Zehntel.", cells, ["0,2", "1,6", "2,5", "3,9", "5,8", "6,7"], spalten=1)

    selbstcheck(H, [
        ("Zahlen bis 20 finden.", r"Zwei Schritte nach 15 kommt %s" % lz(0.9), "17"),
        ("die Schrittgröße bestimmen.", r"Von 0 bis 50 sind 5 Schritte.\par 1 Schritt = %s" % lz(0.9), "10"),
        ("ergänzen.", r"Von 58 bis 80: %s + %s = %s" % (lz(0.6), lz(0.7), lz(0.7)), "2 + 20 = 22"),
        ("Geteiltaufgaben mit Sprüngen lösen.", r"15 : 3 = %s" % lz(0.8), "5"),
        ("runden.", r"76 ≈ %s" % lz(0.9), "80"),
        ("Zehntel finden.", r"Drei Zehntel nach 2 kommt %s" % lz(0.9), "2,3")], stufen=[1, 2, 4, 5, 6, 7])
    H.finish()


def standard():
    H = Heft(4, "kzs", 2, TIT, "Zahlenstrahl ohne Hilfen:\\\\große Zahlen, Dezimalzahlen, Brüche, negative Zahlen.", zstrahl(-3, 3, 0.5, big=1, W=10, marks=[(-1.5, "$-$1,5"), (0.75, "")]),
             "Trainieren ohne Bild \\enspace·\\enspace Brücken zum Fachunterricht \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Ablesen und Eintragen mit wechselnden Einteilungen, Abstand und Ergänzen bei großen Zahlen, Runden, Dezimalzahlen und Brüche am Zahlenstrahl. Die Brücken führen zu den negativen Zahlen.\par\smallskip
\textbf{Zwischenschritte.} Vor jedem Ablesen steht die Rechnung für die Schrittgröße: Abstand der beschrifteten Striche geteilt durch die Anzahl der Schritte.""")
    H.kopf("", "Kurz und bündig: Zahlenstrahl", "", art="Vorweg")
    H.add(erklaer(r"""\textbf{Schrittgröße:} (größere Zahl $-$ kleinere Zahl) : Anzahl der Schritte\par\smallskip
\textbf{Abstand:} Ergänzen in Sprüngen, z.\,B. 3780 → 3800 → 4000 → 6000. Zusammen: 20 + 200 + 2000 = 2220\par\smallskip
\textbf{Runden:} Die Mitte entscheidet. 3450 ≈ 3500 (auf Hunderter)\par\smallskip
\textbf{Dezimalzahlen und Brüche:} 0,75 = \(\dfrac{3}{4}\) liegt drei Viertel des Weges von 0 nach 1.\par\smallskip
\textbf{Negative Zahlen:} links von 0; $-$5 ist kleiner als $-$2."""))
    H.add(merke("Ich rechne zuerst die Schrittgröße aus. Ohne Schrittgröße lese ich nichts ab."))
    H.add(qr_box("Der QR-Code öffnet das Konzept „Zahlenstrahl“ in den Seifferts Mathe-Werkzeugen."), r"\newpage")

    def task(k, a, b, st, big, vals, W=15, fmt=None):
        n = round((b - a) / st)
        if k < 2: t = A(k, r"Schrittgröße: (%s $-$ %s) : %d = %s\par\smallskip " % (nz(fmt(b) if fmt else b), nz(fmt(a) if fmt else a), n, lz(1.6)) + ablesen(a, b, st, big, vals, W=W, numfmt=fmt))
        else: t = A(k, r"Schrittgröße: (%s $-$ %s) : %s = %s \enspace (Zähle die Schritte selbst.)\par\smallskip " % (lz(1.4), lz(1.4), lz(0.8), lz(1.4)) + ablesen(a, b, st, big, vals, W=W, numfmt=fmt))
        return t
    H.kopf(1, "Große Zahlen ablesen", "Die Schrittgröße steht nicht da. Rechne sie aus.")
    T1 = [(0, 1000, 100, 1000, [300, 700, 900]), (2000, 3000, 50, 500, [2150, 2400, 2850]), (0, 100000, 10000, 50000, [20000, 60000, 90000]), (40000, 50000, 500, 5000, [41500, 44000, 48500])]
    cells = []
    fm = lambda v: ("{:,}".format(int(round(v)))).replace(",", "\\,") if abs(v) >= 10000 else str(int(round(v)))
    for k, (a, b, st, bg, vals) in enumerate(T1):
        cells.append(task(k, a, b, st, bg, vals, fmt=fm))
        H.sol(A(k, ""), "Schritt %s; " % fm(st).replace("\\,", " ") + ", ".join("%s = %s" % (ABCm[i], fm(v).replace("\\,", " ")) for i, v in enumerate(vals)))
    H.add(zellen(cells, "8mm", 1) + r"\newpage")

    H.kopf(2, "Abstand und Ergänzen", "Ergänze in Sprüngen bis zu vollen Zehnern, Hundertern oder Tausendern. Schreibe jeden Sprung auf.")
    T2 = [(3780, 6000), (4950, 8200), (1236, 2000), (27500, 40000), (6085, 9100), (499, 3001)]
    def sprung(a, b):
        out, x = [], a
        for m in (10, 100, 1000, 10000):
            y = -(-x // m) * m
            if x < y <= b: out.append(y - x); x = y
        if x < b: out.append(b - x)
        return out
    cells = []
    for i, (a, b) in enumerate(T2):
        cells.append(M(A(i, r"\textbf{von %s bis %s}\par\smallskip Sprünge: \linie\par\smallskip Abstand: %s" % (fm(a), fm(b), lz(1.6)))))
        H.sol(A(i, ""), " + ".join(map(str, sprung(a, b))) + " = %d" % (b - a))
    H.add(r"\aufg{1}Ergänze.\par\medskip" + zellen(cells, "8mm"))
    H.add(r"\par\vspace{6mm}\aufg{2}Zeichne die Sprünge für 3780 bis 6000 auf den Zahlenstrahl.\par\smallskip " + zstrahl(3000, 6000, 1000, W=15, labs="all"))
    H.sol("2)", "3780 → 3800 (+20) → 4000 (+200) → 6000 (+2000)")
    H.add(kontrolle([str(b - a) for a, b in T2], 42), r"\newpage")

    H.kopf(3, "Runden", "Wo ist die Mitte? Liegt die Zahl davor oder dahinter? Liegt sie genau auf der Mitte, runde ich auf.")
    T3 = [(3452, 10), (3452, 100), (3452, 1000), (78960, 100), (78960, 1000), (149999, 1000), (45, 10), (2501, 1000)]
    cells = []
    rd = lambda n, s: (n + s // 2) // s * s
    for i, (n, s) in enumerate(T3):
        cells.append(M(A(i, r"%s auf %s\par\smallskip Mitte %s \enspace %s ≈ %s" % (fm(n), {10: "Zehner", 100: "Hunderter", 1000: "Tausender"}[s], lz(1.6), fm(n), lz(1.6)))))
        H.sol(A(i, ""), "Mitte %d; %d ≈ %d" % (n // s * s + s // 2, n, rd(n, s)))
    H.add(r"\aufg{1}Runde. Schreibe die Mitte dazu.\par\medskip" + zellen(cells, "7mm"))
    H.add(r"\par\vspace{6mm}\aufg{2}Welche ganzen Zahlen werden auf Hunderter gerundet zu 800? Gib die kleinste und die größte an." + antwort(1))
    H.sol("2)", "von 750 bis 849")
    H.add(r"\newpage")

    H.kopf(4, "Dezimalzahlen ablesen und ordnen", "Erst die Schrittgröße: Zehntel oder Hundertstel?")
    T4 = [(3, 4, 0.1, 1, [3.2, 3.5, 3.9]), (0, 0.1, 0.01, 0.05, [0.02, 0.06, 0.09]), (2.4, 2.6, 0.01, 0.1, [2.43, 2.5, 2.58])]
    cells = []
    for k, (a, b, st, bg, vals) in enumerate(T4):
        cells.append(task(k, a, b, st, bg, vals, fmt=lambda v: nz(("%g" % round(v, 4)).replace(".", ","))))
        H.sol(A(k, ""), "Schritt %s; " % de(st) + ", ".join("%s = %s" % (ABCm[i], de(v)) for i, v in enumerate(vals)))
    H.add(zellen(cells, "7mm", 1))
    H.add(r"\par\vspace{6mm}\aufg{d)} Ordne von klein nach groß: 0,7; \enspace 0,07; \enspace 0,71; \enspace 0,17; \enspace 0,077\par\smallskip \linie")
    H.sol("d)", "0,07 < 0,077 < 0,17 < 0,7 < 0,71")
    H.add(r"\newpage")

    H.kopf(5, "Brüche am Zahlenstrahl", "Der Nenner sagt, in wie viele Schritte ich 0 bis 1 teile.")
    def frs(a, b, n, vals, W=15):
        fm = lambda v: (r"\(\dfrac{%d}{%d}\)" % (round(v * n), n)) if abs(v - round(v)) > 1e-9 else str(int(round(v)))
        return ablesen(a, b, 1 / n, 1, vals, W=W, numfmt=lambda v: str(int(round(v))) if abs(v - round(v)) < 1e-9 else "")
    T5 = [(0, 2, 4, [0.25, 0.75, 1.5]), (0, 1, 8, [3 / 8, 5 / 8, 7 / 8]), (0, 2, 3, [1 / 3, 4 / 3, 5 / 3]), (1, 3, 5, [1.4, 2.2, 2.8])]
    cells = []
    from fractions import Fraction
    for k, (a, b, n, vals) in enumerate(T5):
        cells.append(A(k, r"Ein Schritt ist \(\dfrac{1}{%d}\).\par\smallskip " % n + frs(a, b, n, vals)))
        H.sol(A(k, ""), ", ".join("%s = %s/%d" % (ABCm[i], round(v * n), n) for i, v in enumerate(vals)))
    H.add(zellen(cells, "7mm", 1) + r"\newpage")

    H.kopf("A", "Negative Zahlen", "Links von 0 geht es weiter: $-$1, $-$2, $-$3, … Wie beim Thermometer.", art="Brücke")
    H.add(erklaer2(r"""$-$4 liegt links von $-$1. Also ist \textbf{$-$4 kleiner als $-$1}: \enspace $-$4 < $-$1.\par
Abstand von $-$3 bis 2: Erst bis 0 sind 3, dann bis 2 sind 2. Zusammen \textbf{5}.""", zstrahl(-5, 5, 1, W=15, labs="all", jumps=[(-3, 0, "3", True), (0, 2, "2", True)])))
    H.add(r"\aufg{1}Welche Zahlen sind das?\par\smallskip " + ablesen(-10, 10, 1, 5, [-8, -3, 4, 7], W=15))
    H.sol("1)", "A = −8, B = −3, C = 4, D = 7")
    TA = [(-6, 3), (-9, -2), (-4, 5), (-12, -7)]
    cells = []
    for i, (a, b) in enumerate(TA):
        cells.append(M(A(i, r"Abstand von %s bis %s: %s" % (nz(a), nz(b), lz(1.0)))))
        H.sol(A(i, ""), "%d" % (b - a))
    H.add(r"\par\vspace{6mm}\aufg{2}Bestimme den Abstand. Rechne in Sprüngen (über 0, wenn nötig).\par\medskip" + zellen(cells, "6mm"))
    H.add(r"\par\vspace{6mm}\aufg{3}Ordne von klein nach groß: \enspace 3; \enspace $-$5; \enspace 0; \enspace $-$1; \enspace $-$12; \enspace 7\par\smallskip\linie" + r"\newpage")
    H.sol("3)", "−12 < −5 < −1 < 0 < 3 < 7")

    H.kopf("B", "Plus und Minus mit negativen Zahlen", "Plus einer positiven Zahl: nach rechts springen. Minus einer positiven Zahl: nach links springen. (Mit negativen Zahlen rechnest du ab Klasse 7.)", art="Brücke")
    TB = [(-3, 5), (2, -6), (-4, -3), (-7, 9), (5, -12), (-2, -8)]
    cells = []
    for i, (a, s) in enumerate(TB):
        op = "+ %d" % s if s > 0 else "$-$ %d" % (-s)
        cells.append(A(i, r"%s %s = %s \quad (Sprung nach %s)\par\smallskip " % (nz(a), op, lz(1.0), "rechts" if s > 0 else "links") + zstrahl(-15, 10, 1, big=5, W=15)))
        H.sol(A(i, ""), "%s %s %d = %s" % (nz(a), "+" if s > 0 else "−", abs(s), nz(a + s)))
    H.add(zellen(cells, "fill", 1) + r"\newpage")
    H.finish()


def plus():
    H = Heft(4, "kzs", 3, TIT, "Zahlenstrahl erforschen:\\\\Lücken, Wurzeln, Abstände.", zstrahl(1, 2, 0.1, big=1, W=10, marks=[(1.414, "$\\sqrt{2}$")]),
             "Mitte finden \\enspace·\\enspace Wurzeln \\enspace·\\enspace Abstand \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Für Kinder, die sicher ablesen. Sie finden Mitten, entdecken, dass zwischen zwei Zahlen immer noch eine liegt, schachteln Wurzeln ein, arbeiten mit Abstand und Betrag und wählen selbst Maßstäbe.\par\smallskip
\textbf{Zwischenschritte.} Rechnungen und Skizzen werden aufgeschrieben; Begründungen enthalten ein \enquote{weil}.""")
    H.kopf(1, "Die Mitte finden", "Die Mitte zwischen zwei Zahlen liegt gleich weit von beiden entfernt.")
    T1 = [(30, 50), (128, 172), (2.4, 2.5), (-6, 10), (0.25, 0.5)]
    for i, (a, b) in enumerate(T1):
        H.add(r"\aufg{%d}Mitte zwischen %s und %s: \enspace Abstand %s, \enspace halber Abstand %s, \enspace Mitte %s\par\vspace{4mm}" % (i + 1, nz(de(a)), nz(de(b)), lz(1.4), lz(1.4), lz(1.4)))
        H.sol("%d)" % (i + 1), "Abstand %s, halb %s, Mitte %s" % (de(b - a), de((b - a) / 2), nz(de((a + b) / 2))))
    H.add(r"\aufg{6}Begründe: Die Mitte ist (a + b) : 2." + antwort(2))
    H.sol("6)", "Mitte = a + (b − a) : 2 = (2a + b − a) : 2 = (a + b) : 2")
    H.add(r"\par\vspace{4mm}\aufg{7}0,15 ist die Mitte zwischen 0,1 und 0,2. Welche Zahl ist die Mitte zwischen 0,1 und 0,15? Gibt es immer wieder eine Mitte? Was folgt daraus?\par\smallskip" + kfeld(2.5) + antwort(2) + r"\newpage")
    H.sol("7)", "0,125. Ja, man kann immer weiter halbieren: Zwischen zwei Zahlen liegen unendlich viele Zahlen.")
    H.kopf(2, "Brüche dazwischen", "Zwischen zwei Brüchen liegt immer noch ein Bruch.")
    H.add(r"\aufg{1}Finde drei Brüche zwischen \(\dfrac{1}{3}\) und \(\dfrac{1}{2}\). Tipp: Erweitere beide auf Zwölftel oder Vierundzwanzigstel.\par\smallskip" + kfeld(3.0) + antwort(1) + r"\par\vspace{4mm}")
    H.sol("1)", "1/3 = 8/24, 1/2 = 12/24: z.\\,B. 9/24, 10/24, 11/24")
    H.add(r"\aufg{2}Ein Trick: Zähler plus Zähler, Nenner plus Nenner. \(\dfrac{1}{3}\) und \(\dfrac{1}{2}\) ergeben \(\dfrac{2}{5}\). Prüfe am Zahlenstrahl, ob \(\dfrac{2}{5}\) dazwischen liegt. Klappt das auch bei \(\dfrac{3}{4}\) und \(\dfrac{4}{5}\)?\par\smallskip" + zstrahl(0, 1, 1 / 60, big=1, W=15, labs="big") + r"\par\smallskip" + kfeld(2.5) + antwort(2) + r"\par\vspace{4mm}")
    H.sol("2)", "2/5 = 0,4 liegt zwischen 0,333 und 0,5. 3/4 und 4/5 ergeben 7/9 ≈ 0,778, das liegt zwischen 0,75 und 0,8. (Der Trick heißt Mediant und klappt immer.)")
    H.add(r"\aufg{3}Welcher Bruch mit dem Nenner 7 liegt am nächsten an 0,5?" + antwort(1) + r"\newpage")
    H.sol("3)", "3/7 ≈ 0,429 und 4/7 ≈ 0,571 sind gleich weit weg (1/14).")
    H.kopf(3, "Wurzeln einschachteln", "$\\sqrt{2}$ ist die Zahl, die mit sich selbst malgenommen 2 ergibt. Wo liegt sie?")
    H.add(erklaer(r"""1 \mal 1 = 1 \enspace und \enspace 2 \mal 2 = 4: \enspace $\sqrt{2}$ liegt zwischen 1 und 2.\par
1,4 \mal 1,4 = 1,96 \enspace und \enspace 1,5 \mal 1,5 = 2,25: \enspace $\sqrt{2}$ liegt zwischen 1,4 und 1,5."""))
    H.add(r"\aufg{1}Schachtle $\sqrt{2}$ auf Hundertstel ein. Trage die Schachteln am Zahlenstrahl ein.\par\smallskip" + zstrahl(1.4, 1.5, 0.01, big=0.05, W=15, labs="all") + r"\par\smallskip" + kfeld(2.5) + r"\par\vspace{4mm}")
    H.sol("1)", "1,41 · 1,41 = 1,9881 und 1,42 · 1,42 = 2,0164: √2 liegt zwischen 1,41 und 1,42")
    for j, n in enumerate([10, 30]):
        H.add(r"\aufg{%d}Schachtle $\sqrt{%d}$ auf Zehntel ein.\par\smallskip" % (j + 2, n) + kfeld(2.0) + antwort(1) + r"\par\vspace{3mm}")
        import math
        lo = math.floor(math.sqrt(n) * 10) / 10
        H.sol("%d)" % (j + 2), "%s · %s = %s < %d < %s · %s = %s" % (de(lo), de(lo), de(round(lo * lo, 2)), n, de(lo + 0.1), de(lo + 0.1), de(round((lo + 0.1) ** 2, 2))))
    H.add(r"\newpage")
    H.kopf(4, "Abstand und Betrag", "Der Betrag |x| ist der Abstand einer Zahl von 0. |$-$5| = 5 und |5| = 5.")
    T4 = [("|x| = 4", "x = 4 oder x = −4"), ("|x $-$ 3| = 5", "Abstand 5 von 3: x = 8 oder x = −2"), ("|x + 2| = 1", "Abstand 1 von −2: x = −1 oder x = −3"), ("|x| < 3 (ganze Zahlen)", "−2, −1, 0, 1, 2")]
    for i, (t, s) in enumerate(T4):
        H.add(r"\aufg{%d}Finde alle Zahlen x mit %s. Zeichne am Zahlenstrahl.\par\smallskip " % (i + 1, t) + zstrahl(-6, 9, 1, W=15, labs="all") + antwort(1) + r"\par\vspace{3mm}")
        H.sol("%d)" % (i + 1), s)
    H.add(r"\newpage")
    H.kopf(5, "Offene Aufgaben", "Du wählst selbst den Maßstab. Schreibe auf, wie du gerechnet hast.")
    H.add(r"\aufg{1}Zeichne einen Zahlenstrahl für die Jahre von Christi Geburt bis heute auf 15 cm. Trage ein: 800 (Karl der Große), 1492, 1900, dein Geburtsjahr. Wie viele Jahre sind 1 cm?\par\smallskip" + kfeld(4.0) + r"\par\vspace{4mm}")
    H.sol("1)", "2026 Jahre auf 15 cm: etwa 135 Jahre pro cm; 800 bei 5,9 cm, 1492 bei 11 cm, 1900 bei 14,1 cm")
    H.add(r"\aufg{2}Die Planeten: Merkur 58, Erde 150, Mars 228, Jupiter 778, Neptun 4495 (Millionen km von der Sonne). Passt alles auf eine Heftseite? Welchen Maßstab wählst du? Was wird schwierig?\par\smallskip" + kfeld(5.0) + r"\newpage")
    H.sol("2)", "z.\\,B. 1 cm = 300 Mio km: Neptun bei 15 cm, Merkur bei 0,2 cm. Die inneren Planeten liegen sehr eng zusammen.")
    H.finish()


{1: basis, 2: standard, 3: plus}[LV]()
