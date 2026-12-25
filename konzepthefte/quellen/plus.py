# Konzeptheft 1 Plus (●●●): Teilen am Rechteck – Begründen, Knobeln, Verallgemeinern
from common import *
from fractions import Fraction

N = 3; HEFT = "Plus"; TITEL = "Teilen am Rechteck"
L = {}
def sol(sec, lab, a, s): L.setdefault(sec, []).append((lab, a, s))
P = [preamble(N, HEFT, TITEL)]

def kopf(nr, titel, hinweis, art="Forschen"):
    return r"\schritt{%s %s}{%s}{\niveau{%d}}" % (art, nr, titel, N) + "\n" + r"{\large %s}\par\medskip" % hinweis

def antwort(n=2):
    return r"\par\smallskip Antwort: \linie" + r"\par\smallskip\linie" * (n - 1)

def ueberschlag(A, m):
    Q = A / m; k = 10 ** max(0, len(str(int(Q))) - 1); Q0 = max(1, round(Q / k)) * k
    return "%d : %d = %d" % (m * Q0, m, Q0)

def q_int(A, m):
    pc = stuecke(A, m); Q, Rr = divmod(A, m)
    t = "; ".join("%d\\mal%d = %d, übrig %d" % (m, w, a, r) for w, a, r in pc)
    br = " + ".join(str(w) for w, a, r in pc) + (" = %d" % Q if len(pc) > 1 else "")
    pr = "Probe: %d\\mal%d%s = %d" % (m, Q, (" + %d" % Rr) if Rr else "", A)
    return "%s; Breite %s%s; %s" % (t, br, (" Rest %d" % Rr) if Rr else "", pr)

# ================================================================ Titel, Impressum, Lehrkräfte
cov = rect([{"lab": "x", "h": 3}, {"lab": "3", "h": 1.3}],
           [{"lab": "x", "w": 3, "cells": [SQ, "3x"]}, {"lab": "4", "w": 1.7, "cells": ["4x", "12"]}], W=10, H=4.4, minw=2.0, fs=r"\huge")
P.append(cover(N, HEFT, TITEL, "Begründen, knobeln, verallgemeinern:\\\\vom Zahlenrechteck zur Polynomdivision.", cov,
               "Begründen \\enspace·\\enspace Knobeln \\enspace·\\enspace Faktorisieren \\enspace·\\enspace Lösungen"))
P.append(impressum(HEFT, TITEL))
INH = [("Kurz und bündig: das Rechteck", "kurz"), ("Forschen 1: Warum das Rechteck funktioniert", "f1"), ("Forschen 2: Wege vergleichen", "f2"),
       ("Forschen 3: Ziffernrätsel in der Stück-Tabelle", "f3"), ("Forschen 4: Rückwärts denken", "f4"), ("Forschen 5: Rechteck-Familien und Teiler", "f5"),
       ("Forschen 6: Was bedeutet der Rest?", "f6"), ("Forschen 7: Faktorisieren am Rechteck", "f7"), ("Forschen 8: Polynomdivision", "f8"),
       ("Forschen 9: Grenzen des Modells", "f9"), ("Forschen 10: Offene Aufgaben", "f10")]
P.append(r"""\thispagestyle{info}
\section*{\sffamily\color{navy}Für Lehrkräfte}
\textbf{Ziel.} Das Plusheft richtet sich an Kinder, die das Teilen am Rechteck sicher beherrschen. Sie begründen, warum das Verfahren funktioniert, vergleichen Wege, lösen Rätsel und übertragen das Rechteck auf Terme bis zur Polynomdivision.\par\smallskip
\textbf{Zwischenschritte.} Auch hier gilt: Jede Lösung wird mit Rechenweg aufgeschrieben. Bei Begründungen genügt ein Satz mit \enquote{weil}, eine Skizze zählt mit.\par\smallskip
\textbf{Voraussetzung.} Das Standardheft \niveau{2} bis Training 4. Ab Forschen 7 werden Terme gebraucht (ab Klasse 7/8), Forschen 8 passt zu Klasse 9/10 und zur Oberstufenvorbereitung.\par\smallskip
\textbf{Einsatz.} Für Drehtür- und Forderstunden, Lerntheke, Wettbewerbsvorbereitung oder als Expertenmaterial: Wer eine Seite gelöst hat, erklärt sie anderen.\par\smallskip
\textbf{Lösungen.} Bei offenen Aufgaben stehen im Lösungsteil Beispiele und Kriterien, keine einzig richtige Antwort.\par\medskip
\begin{tabular}{@{}p{12.6cm}@{\quad}r@{}}
\textbf{Inhalt} & \textbf{Seite}\\[1mm]
""" + "\n".join(r"%s & \pageref{%s}\\" % (t, l) for t, l in INH) + r"""
\end{tabular}
\newpage
""")

P.append(r"""\label{kurz}
\schritt{Kurz und bündig}{Das Rechteck}{\niveau{3}}
\begin{erklaer}
\begin{minipage}[c]{0.5\linewidth}
\fla{Fläche} : \hoe{Höhe} = \brt{Breite}\par
\hoe{Höhe}\mal\brt{Breite} + \rst{Rest} = \fla{Fläche}\par\medskip
\fla{Fläche} = Dividend, \hoe{Höhe} = Divisor, \brt{Breite} = Quotient.\par\medskip
Das Rechteck wird in Stücke zerlegt. Jedes Stück ist \hoe{so hoch wie die Höhe}. Die Breiten der Stücke werden addiert.
\end{minipage}\hfill
\begin{minipage}[c]{0.46\linewidth}\centering
""" + rect([{"lab": "12", "h": 1}], [{"lab": "10", "w": 10, "cells": ["120"]}, {"lab": "3", "w": 3, "cells": ["36"]}], total="13", W=6.4, H=2.4, minw=1.6) + r"""
\end{minipage}
\end{begin}""".replace(r"\end{begin}", r"\end{erklaer}") + r"""
\begin{merke}\large Das Rechteck funktioniert mit allem, was man malnehmen kann: mit Zahlen, Kommazahlen, Variablen und Termen.\par
Im Plusheft fragst du immer auch: \mbox{\textbf{Warum} geht das?} \mbox{\textbf{Geht es immer?}} \mbox{\textbf{Geht es kürzer?}}\end{merke}
\vfill
\begin{tcolorbox}[enhanced,colback=white,colframe=navy!60,boxrule=0.8pt,arc=2mm,left=4mm,right=4mm]
\begin{minipage}[c]{0.75\linewidth}\textbf{In den Mathe-Werkzeugen ansehen}\par\small Der QR-Code öffnet \enquote{Teilen am Rechteck} in den Seifferts Mathe-Werkzeugen. Dort kannst du eigene Zahlen und Terme eingeben.\end{minipage}\hfill
\begin{minipage}[c]{0.2\linewidth}\raggedleft\qrcode[height=2.2cm]{""" + url().replace("#", r"\#") + r"""}\end{minipage}
\end{tcolorbox}
\newpage
""")

# ================================================================ Forschen 1: Begründen
sec = "Forschen 1"
P.append(r"\label{f1}" + kopf(1, "Warum das Rechteck funktioniert", "Begründe mit Worten und mit einer Skizze. Ein Satz mit \\enquote{weil} hilft."))
P.append(r"""\aufg{1}\textbf{Warum ist der Rest immer kleiner als die Höhe?} Zeichne ein Rechteck mit Rest und erkläre.\par\smallskip""" + kfeld(2.5) + antwort(2) + r"\par\vspace{5mm}")
sol(sec, "f1", "1)", "Wäre der Rest so groß wie die Höhe oder größer, könnte man noch ein Stück mit der Breite 1 legen. Dann wäre die Breite um 1 größer und der Rest kleiner.")
P.append(r"""\aufg{2}\textbf{Warum stimmt die Probe Höhe\mal Breite + Rest = Fläche?}\par\smallskip""" + kfeld(2.0) + antwort(1) + r"\par\vspace{4mm}")
sol(sec, "f1", "2)", "Die Stücke bilden zusammen ein Rechteck mit Höhe mal Breite. Was nicht mehr hineinpasst, ist der Rest. Beides zusammen ist die ganze Fläche.")
P.append(r"""\aufg{3}\textbf{Warum darf man bei 7,5 : 0,3 das Komma verschieben?} Vergleiche die beiden Rechtecke 7,5 : 0,3 und 75 : 3.\par\smallskip""" + kfeld(2.5) + antwort(1) + r"\par\vspace{4mm}")
sol(sec, "f1", "3)", "Höhe und Fläche werden beide 10-mal so groß: Das Rechteck wird nur in der Höhe gestreckt, die Breite bleibt gleich: 75 : 3 = 25, also auch 7,5 : 0,3 = 25.")
P.append(r"""\aufg{4}\textbf{Stimmt das?} \enquote{Wenn ich die Fläche verdopple und die Höhe auch, bleibt die Breite gleich.} Prüfe an zwei Beispielen und begründe.\par\smallskip""" + kfeld(2.0) + antwort(1) + r"\newpage")
sol(sec, "f1", "4)", "Ja, z.\\,B. 84 : 4 = 21 und 168 : 8 = 21. Das Rechteck wird doppelt so hoch, jedes Stück auch, die Breite ändert sich nicht.")

# ================================================================ Forschen 2: Wege vergleichen
sec = "Forschen 2"
P.append(r"\label{f2}" + kopf(2, "Wege vergleichen", "Drei Kinder rechnen 384 : 16 mit unterschiedlichen Stücken."))
W = [("Ali", [10, 10, 4]), ("Bea", [20, 4]), ("Can", [20, 5])]
def zeilen(A, m, ws):
    rem = A; z = []
    for w in ws:
        rem -= m * w; z.append(r"\hoe{%d}\mal\brt{%d} = \fla{%d}, übrig %s" % (m, w, m * w, str(rem).replace("-", "−")))
    return r"\\ ".join(z)
cells = []
for name, ws in W:
    cells.append(r"\begin{tcolorbox}[enhanced,colback=white,colframe=black!45,boxrule=0.6pt,arc=1.5mm,left=2mm,right=2mm,width=0.32\linewidth,nobeforeafter]\textbf{%s}\par\smallskip{\small %s}\par\smallskip Breite: %s\end{tcolorbox}" % (name, zeilen(384, 16, ws), " + ".join(map(str, ws)) + " = %d" % sum(ws)))
P.append(r"\noindent" + r"\hfill".join(cells) + r"\par\medskip")
P.append(r"\aufg{1}Wer hat richtig gerechnet? Woran erkennst du einen Fehler, ohne neu zu rechnen?" + antwort(2) + r"\par\medskip")
sol(sec, "f2", "1)", "Ali und Bea: 24 ist richtig. Can: 16\\mal5 = 80 ist größer als der Rest 64, übrig wäre negativ (−16). Ein Stück darf nie größer sein als das, was übrig ist.")
P.append(r"\aufg{2}Welcher richtige Weg ist kürzer? Warum?" + antwort(1) + r"\par\medskip")
sol(sec, "f2", "2)", "Bea: zwei Stücke statt drei, weil sie gleich das größte Zehnerstück 20 nimmt.")
P.append(r"\aufg{3}Finde für 1008 : 24 einen Weg mit möglichst wenigen Stücken und einen zweiten Weg mit anderen Stücken. Rechne beide mit Probe.\par\smallskip" + kfeld(5.0) + r"\par\medskip")
sol(sec, "f2", "3)", "Kurz: 24\\mal40 = 960, übrig 48; 24\\mal2 = 48, übrig 0; Breite 42. Anders z.\\,B. 24\\mal20 = 480, 24\\mal20 = 480, 24\\mal2 = 48; Breite 42. Probe: 24\\mal42 = 1008")
P.append(r"\aufg{4}\textbf{Geschickt teilen:} Rechne mit einem Trick und schreibe den Trick auf. \enspace a) 1599 : 13 \enspace (Tipp: 1599 = 1300 + 299) \enspace b) 495 : 15 \enspace c) 2475 : 25\par\smallskip" + kfeld(4.0) + r"\newpage")
sol(sec, "f2", "4a)", "1599 = 1300 + 299; 13\\mal100 = 1300; 13\\mal23 = 299; Breite 123.")
sol(sec, "f2", "4b)", "15\\mal30 = 450, übrig 45; 15\\mal3 = 45; Breite 33. Oder: 495 : 5 = 99, 99 : 3 = 33")
sol(sec, "f2", "4c)", "Höhe und Fläche mal 4: 9900 : 100 = 99. Probe: 25\\mal99 = 2475")

# ================================================================ Forschen 3: Ziffernrätsel
sec = "Forschen 3"
P.append(r"\label{f3}" + kopf(3, "Ziffernrätsel in der Stück-Tabelle", "In jeder Tabelle fehlen Zahlen. Finde sie. Schreibe auf, wie du sie gefunden hast."))
def rtab(m, ws, A, hide):
    rows = []; rem = A
    for j, w in enumerate(ws):
        rem -= m * w; v = [str(w), str(m * w), str(rem)]
        rows.append(["%d." % (j + 1)] + [None if (j, k) in hide else v[k] for k in range(3)])
    return rows
R3 = [(7, [100, 30, 6], 952, {(0, 1), (1, 0), (2, 1), (2, 2)}, "Fläche 952, Höhe 7"),
      (12, [50, 4], 648, {(0, 2), (1, 0), (1, 1)}, "Fläche 648, Höhe ?"),
      (None, [200, 30, 1], 1386, {(0, 1), (1, 1), (2, 1), (2, 2)}, "Fläche 1386, im 1. Stück übrig 186")]
for i, (m, ws, A, hide, txt) in enumerate(R3):
    mm = m if m else 6
    rows = rtab(mm, ws, A, hide)
    P.append(r"\aufg{%s)} %s\par\smallskip" % (ABC[i], txt) + row(table(rows), r"Mein Weg:\par" + kfeld(2.5, 6.5), "0.55") + r"\par\vspace{6mm}")
sol(sec, "f3", "a)", "7\\mal100 = 700, übrig 252; 7\\mal30 = 210, übrig 42; 7\\mal6 = 42, übrig 0; Breite 136")
sol(sec, "f3", "b)", "Höhe: 648 : 54 = 12, denn 12\\mal50 = 600, übrig 48; 12\\mal4 = 48, übrig 0; Breite 54")
sol(sec, "f3", "c)", "1386 − 186 = 1200 = Höhe\\mal200, also Höhe 6; 6\\mal30 = 180, übrig 6; 6\\mal1 = 6, übrig 0; Breite 231")
P.append(r"\aufg{d)} \textbf{Ziffern ergänzen:} Setze passende Ziffern ein. \enspace \luecke[0.6cm]\,\luecke[0.6cm]\,\luecke[0.6cm] : 8 = 1\,\luecke[0.6cm]\,7 ohne Rest. Finde alle Möglichkeiten.\par\smallskip" + kfeld(3.0) + r"\newpage")
sols_d = [(8 * (100 + 10 * z + 7), 100 + 10 * z + 7) for z in range(10) if 8 * (100 + 10 * z + 7) < 1000]
sol(sec, "f3", "d)", "; ".join("%d : 8 = %d" % s for s in sols_d))

# ================================================================ Forschen 4: Rückwärts denken
sec = "Forschen 4"
P.append(r"\label{f4}" + kopf(4, "Rückwärts denken", "Manchmal fehlt nicht die Breite, sondern die Fläche oder die Höhe. Zeichne eine Skizze."))
R4 = [("Ein Rechteck hat die Höhe 9, die Breite 37 und den Rest 5. Wie groß ist die Fläche?", "9\\mal37 + 5 = 333 + 5 = 338"),
      ("Die Fläche ist 500, die Breite ist 23, der Rest ist 17. Wie groß ist die Höhe?", "500 − 17 = 483; 483 : 23 = 21; Höhe 21"),
      ("Lea teilt eine Zahl durch 6 und erhält 48 Rest 5. Welche Zahl war es?", "6\\mal48 + 5 = 293"),
      ("Welche Reste sind beim Teilen durch 9 möglich? Welcher Rest ist der größte?", "0, 1, 2, …, 8; größter Rest 8, weil der Rest kleiner als die Höhe ist")]
for i, (t, s) in enumerate(R4):
    P.append(r"\aufg{%d}%s\par\smallskip" % (i + 1, t) + kfeld(1.5) + antwort(1) + r"\par\vspace{3mm}")
    sol(sec, "f4", "%d)" % (i + 1), s)
P.append(r"\aufg{5}\textbf{Zahlendetektiv:} Finde alle Zahlen von 100 bis 150, die beim Teilen durch 7 den Rest 3 lassen. Wie findest du sie schnell?\par\smallskip" + kfeld(2.0) + antwort(1) + r"\newpage")
z5 = [n for n in range(100, 151) if n % 7 == 3]
sol(sec, "f4", "5)", ", ".join(map(str, z5)) + ". Erste Zahl suchen (7\\mal14 + 3 = 101), dann immer + 7")

# ================================================================ Forschen 5: Rechteck-Familien
sec = "Forschen 5"
P.append(r"\label{f5}" + kopf(5, "Rechteck-Familien und Teiler", "Zu einer Fläche gibt es oft viele Rechtecke ohne Rest. Die Höhen sind die Teiler der Zahl."))
P.append(r"\aufg{1}Finde alle Rechtecke mit ganzen Seiten und der Fläche 36. Schreibe Höhe\mal Breite. Wie weißt du, dass du alle hast?\par\smallskip" + kfeld(3.5) + antwort(2) + r"\par\vspace{4mm}")
d36 = [(a, 36 // a) for a in range(1, 7) if 36 % a == 0]
sol(sec, "f5", "1)", ", ".join("%d\\mal%d" % p for p in d36) + " (und umgekehrt). Man prüft die Höhen 1, 2, 3, … bis 6, denn danach wiederholen sich die Paare.")
P.append(r"\aufg{2}Welche Zahl zwischen 1 und 50 hat die meisten Rechtecke? Welche Zahlen haben nur ein einziges Rechteck (1\mal Zahl)?\par\smallskip" + kfeld(3.0) + antwort(2) + r"\par\vspace{4mm}")
nd = {n: sum(1 for a in range(1, n + 1) if n % a == 0) for n in range(1, 51)}
mx = max(nd.values()); best = [n for n in nd if nd[n] == mx]; prim = [n for n in nd if nd[n] == 2]
sol(sec, "f5", "2)", "Am meisten Teiler (%d): %s. Nur ein Rechteck: die Primzahlen %s (und 1 = 1\\mal1)" % (mx, " und ".join(map(str, best)), ", ".join(map(str, prim))))
P.append(r"\aufg{3}Ein Quadrat ist ein besonderes Rechteck. Welche Flächen unter 150 kann man als Quadrat legen? Was ist an ihrer Rechteck-Familie besonders?\par\smallskip" + kfeld(2.5) + antwort(2) + r"\newpage")
sol(sec, "f5", "3)", "1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144. Sie haben eine ungerade Anzahl Teiler, weil ein Rechteck (das Quadrat) kein Partner-Rechteck hat.")

# ================================================================ Forschen 6: Rest deuten, Rest als Bruch
sec = "Forschen 6"
P.append(r"\label{f6}" + kopf(6, "Was bedeutet der Rest?", "Bei Sachaufgaben entscheidet die Situation, was mit dem Rest passiert: aufrunden, weglassen, als Bruch oder als Kommazahl."))
R6 = [("100 Personen fahren mit Booten. In ein Boot passen 8 Personen. Wie viele Boote braucht man?", "100 : 8 = 12 Rest 4; aufrunden: 13 Boote"),
      ("Ein Band ist 100 cm lang. Für eine Schleife braucht man 8 cm. Wie viele Schleifen kann man machen?", "100 : 8 = 12 Rest 4; Rest weglassen: 12 Schleifen"),
      ("8 Kinder teilen 100 € gerecht. Wie viel bekommt jedes Kind?", "100 : 8 = 12,5; als Kommazahl: 12,50 €"),
      ("8 Kinder teilen 3 Pizzen gerecht. Wie viel bekommt jedes Kind?", "3 : 8 = \\(\\frac{3}{8}\\); als Bruch: drei Achtel Pizza")]
for i, (t, s) in enumerate(R6):
    P.append(r"\aufg{%d}%s\par\smallskip" % (i + 1, t) + kfeld(1.5) + antwort(1) + r"\par\vspace{3mm}")
    sol(sec, "f6", "%d)" % (i + 1), s)
P.append(r"\aufg{5}Alle vier Aufgaben haben die Zahlen 100 und 8 (oder 3 und 8). Erfinde selbst eine Aufgabe zu 50 : 6, bei der man aufrunden muss, und eine, bei der man den Rest weglässt.\par\smallskip" + kfeld(2.0) + r"\newpage")
sol(sec, "f6", "5)", "z.\\,B. 50 Kinder, 6 pro Tisch: 9 Tische (aufrunden). 50 €, ein Buch kostet 6 €: 8 Bücher (Rest 2 € weglassen)")

# ================================================================ Forschen 7: Faktorisieren
sec = "Forschen 7"
P.append(r"\label{f7}" + kopf(7, "Faktorisieren am Rechteck", "Faktorisieren heißt: Die Fläche ist gegeben, Höhe und Breite werden gesucht."))
fig = rect([{"lab": "x", "h": 3}, {"lab": "3", "h": 1.3}], [{"lab": "x", "w": 3, "cells": [SQ, "3x"]}, {"lab": "4", "w": 1.7, "cells": ["4x", "12"]}], W=5.6, H=3.4, minw=1.6)
P.append(r"""\begin{erklaer}
\begin{minipage}[c]{0.56\linewidth}
\textbf{Beispiel:} \fla{%s + 7x + 12}\par\smallskip
Das Rechteck hat vier Teile: \fla{%s}, zwei Streifen \fla{x}-Teile und eine Zahl \fla{12}.\par\smallskip
Gesucht sind zwei Zahlen mit \textbf{Produkt 12} und \textbf{Summe 7}: 3 und 4.\par\smallskip
Also \fla{%s + 7x + 12} = \hoe{(x + 3)}\mal\brt{(x + 4)}.
\end{minipage}\hfill
\begin{minipage}[c]{0.4\linewidth}\centering %s\end{minipage}
\end{erklaer}""" % (SQ, SQ, SQ, fig))
F7 = [(5, 6), (2, 5), (1, 6), (3, 7)]
cells = []
for i, (p, q) in enumerate(F7):
    D = poly(1, p + q, p * q)
    cells.append(mini(r"\aufg{%s)} \textbf{%s}%sProdukt %d, Summe %d:\par Zahlen %s und %s%s= (x + %s)\mal(x + %s)%sProbe: \linie" % (ABC[i], D, SP, p * q, p + q, B(1), B(1), SP, B(1), B(1), SP)))
    sol(sec, "f7", "1%s) %s" % (ABC[i], D), "Zahlen %d und %d; (x + %d)\\mal(x + %d); Probe: %s + %dx + %dx + %d = %s" % (min(p, q), max(p, q), min(p, q), max(p, q), SQ, min(p, q), max(p, q), p * q, D))
P.append(r"\aufg{1}Faktorisiere mit Produkt und Summe.\par\medskip" + zwei(cells, "5mm") + r"\par\medskip")
P.append(r"\aufg{2}\textbf{Quadrat oder nicht?} Welche Fläche ergibt ein Quadrat? Begründe am Rechteck.\par\smallskip\hspace*{6mm}\textbf{%s + 6x + 9} \qquad \textbf{%s + 10x + 16} \qquad \textbf{%s + 10x + 25}\par\smallskip" % (SQ, SQ, SQ) + kfeld(1.5) + antwort(1) + r"\newpage")
sol(sec, "f7", "2)", "%s + 6x + 9 = (x + 3)\\mal(x + 3) und %s + 10x + 25 = (x + 5)\\mal(x + 5) sind Quadrate (Höhe = Breite). %s + 10x + 16 = (x + 2)\\mal(x + 8) ist kein Quadrat." % (SQ, SQ, SQ))

P.append(r"\label{f7b}" + kopf(7, "Faktorisieren mit Minus und Faktor", "Erst den gemeinsamen Faktor ausklammern, dann das Rechteck für den Rest suchen."))
F7b = [("3x\\textsuperscript{2} + 15x + 18", "3\\mal(x + 2)\\mal(x + 3)", "3, dann Produkt 6, Summe 5"),
       ("%s $-$ 5x + 6" % SQ, "(x − 2)\\mal(x − 3)", "Produkt 6, Summe −5: −2 und −3"),
       ("%s + x $-$ 12" % SQ, "(x − 3)\\mal(x + 4)", "Produkt −12, Summe 1: −3 und 4"),
       ("2x\\textsuperscript{2} $-$ 18", "2\\mal(x − 3)\\mal(x + 3)", "2, dann %s − 9: Produkt −9, Summe 0" % SQ),
       ("%s $-$ 49" % SQ, "(x − 7)\\mal(x + 7)", "Produkt −49, Summe 0: −7 und 7"),
       ("5x\\textsuperscript{2} $-$ 20x + 20", "5\\mal(x − 2)\\mal(x − 2)", "5, dann Produkt 4, Summe −4: −2 und −2")]
cells = []
for i, (t, r_, h_) in enumerate(F7b):
    cells.append(mini(r"\aufg{%s)} \textbf{%s}%s" % (ABC[i], t, SP) + kfeld(2.0, 7.5) + r"\par\smallskip = \linie"))
    sol(sec, "f7b", "3%s) %s" % (ABC[i], t.replace("$-$", "−")), "%s; %s" % (h_, r_))
P.append(r"\aufg{3}Faktorisiere vollständig. Schreibe die Probe in das Rechenfeld.\par\medskip" + zwei(cells, "6mm") + r"\par\medskip")
P.append(r"\aufg{4}\textbf{Fehler finden:} Mia schreibt %s $-$ 5x $-$ 6 = (x $-$ 2)\mal(x $-$ 3). Prüfe und verbessere." % SQ + antwort(2) + r"\newpage")
sol(sec, "f7b", "4) Mia", "Falsch: (x − 2)\\mal(x − 3) = %s − 5x + 6. Gesucht Produkt −6, Summe −5: 1 und −6, also (x + 1)\\mal(x − 6)" % SQ)

# ================================================================ Forschen 8: Polynomdivision
sec = "Forschen 8"
def poldiv(num, den):
    """num, den: Koeffizientenlisten, höchste Potenz zuerst; liefert Quotient, Rest, Stücke"""
    num = [Fraction(c) for c in num]; den = [Fraction(c) for c in den]; q = []; st = []
    r = num[:]
    while len(r) >= len(den):
        c = r[0] / den[0]; q.append(c); deg = len(r) - len(den)
        sub = [c * d for d in den] + [0] * deg
        st.append((c, deg, sub)); r = [a - b for a, b in zip(r, sub)][1:]
    return q, r, st
def pstr(co):
    n = len(co) - 1; t = []
    for i, c in enumerate(co):
        e = n - i; c = int(c) if Fraction(c).denominator == 1 else c
        if c == 0: continue
        v = "" if e == 0 else ("x" if e == 1 else "x\\textsuperscript{%d}" % e)
        a = abs(c); s = (str(a) if (a != 1 or e == 0) else "") + v
        t.append((("−" if c < 0 else "") + s) if not t else ((" − " if c < 0 else " + ") + s))
    return "".join(t) if t else "0"
P.append(r"\label{f8}" + kopf(8, "Polynomdivision", "Wie bei Zahlen: Schreibe für jedes Stück eine Zeile mit Breite, Fläche und übrig. Am Ende die Probe."))
P.append(r"""\begin{erklaer}
\textbf{Beispiel:} \fla{(2x\textsuperscript{2} + 7x + 3)} : \hoe{(x + 3)}\par\smallskip
\begin{tabular}{@{}lll@{}}
1.\,Stück: Breite \brt{2x} & Fläche \hoe{(x + 3)}\mal\brt{2x} = \fla{2x\textsuperscript{2} + 6x} & übrig: x + 3\\
2.\,Stück: Breite \brt{1} & Fläche \hoe{(x + 3)}\mal\brt{1} = \fla{x + 3} & übrig: 0\\
\end{tabular}\par\smallskip
Ergebnis: \brt{2x + 1}. \enspace Probe: (x + 3)\mal(2x + 1) = 2x\textsuperscript{2} + x + 6x + 3 = 2x\textsuperscript{2} + 7x + 3
\end{erklaer}""")
F8 = [([1, 9, 20], [1, 4]), ([2, 11, 12], [1, 4]), ([3, -1, -10], [1, -2]), ([1, 5, 9], [1, 2]), ([1, 0, -16], [1, 4]), ([1, 6, 11, 6], [1, 1])]
cells = []
for i, (nu, de_) in enumerate(F8):
    q, r, st = poldiv(nu, de_)
    cells.append(mini(r"\aufg{%s)} \textbf{(%s) : (%s)}%s" % (ABC[i], pstr(nu), pstr(de_), SP) + kfeld(4.5, 7.5) + r"\par\smallskip Ergebnis: \linie\par\smallskip Probe: \linie"))
    lines = []
    rem = [Fraction(c) for c in nu]
    for c, deg, sub in st:
        b = pstr([c] + [0] * deg); f = pstr([s for s in sub])
        rem = [a - s for a, s in zip(rem, sub)][1:]
        lines.append("Breite %s, Fläche %s, übrig %s" % (b, f, pstr(rem)))
    rr = pstr(r) if any(r) else "0"
    res = pstr(q) + ((" Rest %s" % rr) if any(r) else "")
    lines.append("Ergebnis %s" % res)
    lines.append("Probe: (%s)\\mal(%s)%s = %s" % (pstr(de_), pstr(q), (" + " + rr) if any(r) else "", pstr(nu)))
    sol(sec, "f8", "%s)" % ABC[i], "; ".join(lines))
P.append(zwei(cells[:4], "6mm") + r"\newpage")
P.append(r"\label{f8b}" + kopf(8, "Polynomdivision mit Rest und höherem Grad", "Bleibt etwas übrig, das kleiner ist als die Höhe, ist es der Rest, genau wie bei Zahlen."))
P.append(zwei(cells[4:], "6mm") + r"\par\vspace{6mm}")
P.append(r"\aufg{g)} \textbf{Vergleiche:} Rechne 121 : 11 als Zahl und (%s + 2x + 1) : (x + 1) als Term. Was fällt dir auf? Was passiert, wenn du x = 10 einsetzt?\par\smallskip" % SQ + kfeld(3.0) + antwort(2) + r"\par\vspace{4mm}")
sol(sec, "f8b", "g)", "121 : 11 = 11 und (%s + 2x + 1) : (x + 1) = x + 1. Mit x = 10: 121 und 11. Zahlen im Zehnersystem sind Terme mit x = 10." % SQ)
P.append(r"\aufg{h)} \textbf{Rest erklären:} Warum muss der Rest bei der Polynomdivision durch (x + 2) eine Zahl ohne x sein?" + antwort(2) + r"\newpage")
sol(sec, "f8b", "h)", "Solange noch ein x-Teil übrig ist, passt noch ein Stück mit einer Zahl als Breite hinein. Erst wenn nur eine Zahl übrig ist, ist der Rest kleiner als die Höhe (x + 2).")
# Lösungen für e), f) gehören zur Seite f8b
L[sec] = [(("f8b" if a in ("e)", "f)") else lab), a, s) for lab, a, s in L[sec]]

# ================================================================ Forschen 9: Grenzen
sec = "Forschen 9"
P.append(r"\label{f9}" + kopf(9, "Grenzen des Modells", "Jedes Modell hat Grenzen. Finde heraus, wo das Rechteck nicht mehr hilft."))
R9 = [("Was ist 12 : 0? Versuche ein Rechteck mit der Fläche 12 und der Höhe 0 zu zeichnen. Was passiert?",
       "Ein Rechteck mit Höhe 0 hat immer die Fläche 0, egal wie breit. Fläche 12 ist unmöglich: Durch 0 kann man nicht teilen."),
      ("Was ist 0 : 12? Gibt es dieses Rechteck?", "Ja: Höhe 12, Breite 0, Fläche 0. Also 0 : 12 = 0."),
      ("Wie kann man 3 : 4 am Rechteck zeigen, obwohl kein ganzes Stück passt?", "Man teilt in Zehntel oder Hundertstel: 3 = 300 Hundertstel; 4\\mal75 Hundertstel = 300 Hundertstel; 0,75"),
      ("Kann eine Seite negativ sein? Wo hilft das Rechteck bei (−12) : 4 nicht mehr, und wie rechnest du trotzdem?", "Längen sind nicht negativ, das Bild hilft nicht. Man rechnet mit Zahlen und Vorzeichen: 4\\mal(−3) = −12, also −3.")]
for i, (t, s) in enumerate(R9):
    P.append(r"\aufg{%d}%s\par\smallskip" % (i + 1, t) + kfeld(2.0) + antwort(2) + r"\par\vspace{4mm}")
    sol(sec, "f9", "%d)" % (i + 1), s)
P.append(r"\newpage")

# ================================================================ Forschen 10: Offene Aufgaben
sec = "Forschen 10"
P.append(r"\label{f10}" + kopf(10, "Offene Aufgaben", "Hier gibt es mehrere richtige Lösungen. Schreibe deine Annahmen auf."))
P.append(r"\aufg{1}\textbf{Beet planen:} Ein rechteckiges Beet soll 6,3\,m\textsuperscript{2} groß werden. Eine Seite soll 1,8\,m lang sein. Wie lang wird die andere Seite? Finde noch zwei andere Beete mit 6,3\,m\textsuperscript{2}.\par\smallskip" + kfeld(4.0) + r"\par\vspace{4mm}")
sol(sec, "f10", "1)", "6,3 : 1,8 = 63 : 18 = 3,5 m (18\\mal3 = 54, übrig 9 = 90 Zehntel, 18\\mal5 Zehntel = 90 Zehntel). Andere z.\\,B. 2,1\\,m\\mal3\\,m, 0,9\\,m\\mal7\\,m")
P.append(r"\aufg{2}\textbf{Sitzplätze:} In der Aula stehen 432 Stühle in gleich langen Reihen. Wie könnten die Reihen aussehen? Welche Anordnung findest du am besten und warum?\par\smallskip" + kfeld(4.0) + r"\par\vspace{4mm}")
d432 = [(a, 432 // a) for a in range(8, 40) if 432 % a == 0 and 432 // a >= 8]
sol(sec, "f10", "2)", "z.\\,B. " + ", ".join("%d Reihen zu %d" % p for p in d432) + ". Begründung über Platz, Sicht und Gänge.")
P.append(r"\aufg{3}\textbf{Selbst erfinden:} Erfinde eine Teilaufgabe mit Rest, deren Ergebnis 25 Rest 3 ist. Erfinde eine Sachaufgabe dazu und tausche mit einem anderen Kind.\par\smallskip" + kfeld(4.0) + r"\newpage")
sol(sec, "f10", "3)", "z.\\,B. 203 : 8 = 25 Rest 3 (8\\mal25 + 3 = 203) oder 128 : 5 = 25 Rest 3. Die Höhe muss größer als 3 sein.")

ORDER = ["Forschen %d" % k for k in range(1, 11)]
P.append(notizen())
P.append(loesungen([(k, L[k]) for k in ORDER], HEFT))
P.append(ende())
build(os.path.join(HERE, "Konzeptheft_1_Plus_Teilen_am_Rechteck.tex"), P)
SOLS = L
