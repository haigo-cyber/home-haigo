# Konzeptheft 1 Basis (●○○): Teilen am Rechteck – Verstehen mit Bild, Üben mit Bild, Legematerial
from common import *

N = 1; HEFT = "Basis"; TITEL = "Teilen am Rechteck"
L = {}   # Lösungen: Abschnitt -> Liste (label, Aufgabe, Lösung)
def sol(sec, lab, a, s): L.setdefault(sec, []).append((lab, a, s))
P = [preamble(N, HEFT, TITEL)]

def schritt(nr, titel):
    return r"\schritt{Stufe %d}{%s}{\niveau{%d}}" % (nr, titel, N)

def q_int(A, m):
    """Lösungstext Rechenweg mit Probe (Höhe · Breite)"""
    pc = stuecke(A, m); Q, R = divmod(A, m)
    t = "; ".join("%d\\mal%d = %d, übrig %d" % (m, w, a, r) for w, a, r in pc)
    br = " + ".join(str(w) for w, a, r in pc) + (" = %d" % Q if len(pc) > 1 else "")
    pr = "Probe: %d\\mal%d%s = %d" % (m, Q, (" + %d" % R) if R else "", A)
    return "%s; Breite %s%s; %s" % (t, br, (" Rest %d" % R) if R else "", pr)

def ger(A, m, rest=False):
    """Gerüst mit Stück-Zeilen (Höhe · Breite = Fläche), passende Kästchenbreiten"""
    pc = stuecke(A, m); z = []
    for j, (w, a, r) in enumerate(pc):
        z.append(r"%d.\,Stück: \hoe{%d}\mal%s = %s" % (j + 1, m, B(len(str(w))), B(len(str(a)))))
        z.append(r"\hspace*{6mm}übrig: %s $-$ %s = %s" % (str(A) if j == 0 else B(len(str(pc[j - 1][2]))), B(len(str(a))), B(len(str(r)))))
    Q, R = divmod(A, m)
    if len(pc) > 1: z.append("Breite: " + " + ".join(B(len(str(w))) for w, a, r in pc) + " = " + B(len(str(Q))))
    else: z.append("Breite: " + B(len(str(Q))))
    if rest: z[-1] += r" \enspace Rest " + B(len(str(R)))
    return SP.join(z)

def bild_aufg(A, m, W=6.4):
    return rect([{"lab": str(m), "h": 1}], [], rest={"w": 1, "lab": str(A)}, W=W, H=1.8, fs=r"\large")

# ================================================================ Titel, Impressum, Lehrkraft, Einführung
cov = rect([{"lab": "12", "h": 1}], [{"lab": "10", "w": 10, "cells": ["120"]}, {"lab": "3", "w": 3, "cells": ["36"]}], total="13", W=11, H=4.2, minw=2.2, fs=r"\huge")
P.append(cover(N, HEFT, TITEL, "Halbschriftlich teilen mit Bild:\\\\Stück für Stück zur Breite.", cov, "Verstehen mit Bild \\enspace·\\enspace Üben mit Bild \\enspace·\\enspace Legematerial \\enspace·\\enspace Lösungen"))
P.append(impressum(HEFT, TITEL))

STUFEN = [(1, "Malnehmen ist Fläche", "Kl. 2/3"), (2, "Teilen heißt: die Breite suchen", "Kl. 2/3"), (3, "Erst ein großes Stück", "Kl. 3/4"),
          (4, "Was ist noch übrig?", "Kl. 3/4"), (5, "Die Stück-Tabelle", "Kl. 4"), (6, "Es fehlt ein Stück: die Null", "Kl. 4"),
          (7, "Teilen mit Rest", "Kl. 4/5"), (8, "Kommazahlen teilen", "Kl. 5/6"), (9, "Ausklammern", "Kl. 7/8"), (10, "Terme teilen", "Kl. 9/10")]
P.append(r"""\thispagestyle{info}
\section*{\sffamily\color{navy}Für Lehrkräfte}
\textbf{Ziel.} Das Heft baut ein einziges Bild auf: Teilen heißt, zu einer bekannten \textbf{Fläche} (Dividend) und \textbf{Höhe} (Divisor) die \textbf{Breite} (Quotient) zu finden. Die Breite wird Stück für Stück gelegt, nach Stellenwerten von links. Dasselbe Bild trägt bis zu Kommazahlen, zum Ausklammern und zum Teilen von Termen.\par
\textbf{Aufbau jeder Stufe.} Erklärung mit Bild, Merksatz zum Nachsprechen, „Jetzt du“ mit Bild. Ab Stufe 3 folgt eine Seite „Üben mit Bild“. Unten auf diesen Seiten stehen die Ergebnisse ungeordnet zur Selbstkontrolle. Am Ende: Legematerial, Selbstcheck, Lösungen mit Rechenweg.\par
\textbf{Lesen des Bildes ohne Farbe.} Die Bedeutung hängt an der Position: Höhe links, Breite oben, Fläche innen, Rest schraffiert. So bleibt alles auch auf der Schwarz-Weiß-Kopie eindeutig.\par
\textbf{Hilfsmittel (auch im Nachteilsausgleich).} Einmaleinstafel und Vielfachenleiste sind erlaubt. Ein Taschenrechner höchstens für die Probe. Das Legematerial (S.\,\pageref{lege}) ist für den Übergang von zählbaren Kästchen zu Stücken gedacht.\par
\textbf{Mathe-Werkzeuge.} Der QR-Code auf S.\,\pageref{einf} öffnet das Konzept „Teilen am Rechteck“ in den Seifferts Mathe-Werkzeugen: Schritt-für-Schritt-Darstellung, eigene Zahlen, Vorlesefunktion, Quiz.\par
\begin{tabular}{@{}l@{\quad}p{8.4cm}@{\quad}l@{\quad}r@{}}
\textbf{Stufe} & \textbf{Inhalt} & \textbf{Richtwert} & \textbf{Seite}\\[1mm]
""" + "\n".join(r"%d & %s & %s & \pageref{st%d}\\" % (n, t, k, n) for n, t, k in STUFEN) + r"""
\end{tabular}\par\medskip
\textbf{Eingangscheck (S.\,\pageref{check}).} Das Kind rechnet, so weit es kommt. Begonnen wird mit der ersten Stufe, deren Aufgabe nicht sicher gelöst ist. Typische Fehler: Fläche und Höhe vertauscht (Stufe 2), zu kleines oder zu großes erstes Stück (Stufe 3), Abziehfehler beim Rest (Stufe 4), fehlende Null im Ergebnis (Stufe 6), Rest größer als die Höhe (Stufe 7), Komma falsch gesetzt (Stufe 8).
\newpage
""")

P.append(r"""\thispagestyle{info}\label{einf}
\section*{\sffamily\Huge\color{navy}Dein Konzeptheft}
\begin{merke}\large
\textbf{Teilen heißt:} Ich kenne die \fla{Fläche} und die \hoe{Höhe} eines Rechtecks. Ich suche die \brt{Breite}. Ich lege Stück für Stück, bis die Fläche voll ist.
\end{merke}
\subsection*{\sffamily\color{navy}So liest du das Rechteck}
\begin{minipage}[c]{0.5\linewidth}
""" + rect([{"lab": "12", "h": 1}], [{"lab": "10", "w": 10, "cells": ["120"]}], rest={"w": 3, "lab": "36"}, out="Rest", W=5.4, H=2.2) + r"""
\end{minipage}\hfill
\begin{minipage}[c]{0.46\linewidth}
\textbf{Links} steht die \hoe{Höhe}.\par
\textbf{Oben} steht die \brt{Breite}.\par
\textbf{Innen} steht die \fla{Fläche}.\par
Was noch \textbf{frei} ist, ist gestrichelt.\par
Der \rst{Rest} ist kariert.
\end{minipage}
\subsection*{\sffamily\color{navy}So arbeitest du}
\begin{enumerate}[label=\protect\nummer{\arabic*},leftmargin=10mm,itemsep=1mm]
\item Lies die Stufe. Schau dir das Bild genau an.
\item Sprich den Merksatz halblaut nach.
\item Übe bei \textbf{Jetzt du} und \textbf{Üben mit Bild}. Schreibe in die Kästchen.
\item Vergleiche unten auf der Seite mit der Selbstkontrolle.
\end{enumerate}
\subsection*{\sffamily\color{navy}Wörter}
\begin{tabular}{@{}p{4.6cm}p{11cm}@{}}
die Fläche, die Höhe, die Breite & das Stück, der Rest, die Probe\\
\small\color{black!70}Fachwörter: & \small\color{black!70}der Dividend (= Fläche), der Divisor (= Höhe), der Quotient (= Breite)\\
\end{tabular}
\vfill
\begin{tcolorbox}[enhanced,colback=white,colframe=navy,arc=2mm,boxrule=1pt]
\begin{minipage}{0.7\linewidth}
{\sffamily\bfseries\large\color{navy}In den Mathe-Werkzeugen ansehen}\\[1mm]
Scanne den QR-Code. Dort siehst du jede Aufgabe Schritt für Schritt. Du kannst dir alles vorlesen lassen und eigene Zahlen eingeben.
\end{minipage}\hfill
\begin{minipage}{0.24\linewidth}\raggedleft
\qrcode[height=3cm]{""" + URL.replace("#", r"\#") + r"""}
\end{minipage}
\end{tcolorbox}
\newpage
""")

# ================================================================ Eingangscheck
chk = [("1", r"Welche Malaufgabe passt? \par" + grid(5, 3, None, None, u=0.5) + r"\par \luecke[1cm]\mal\luecke[1cm] = \luecke[1.2cm]", "3\\mal5 = 15"),
       ("2", r"20 : 4 = " + B(2), "5"),
       ("3", r"84 : 4. Wie breit ist das erste Stück? " + B(2), "20 (4\\mal20 = 80)"),
       ("4", r"84 $-$ 80 = " + B(1) + r" \quad 4\mal" + B(1) + " = 4", "4; 1"),
       ("5", r"91 : 7 = " + B(2), "13"),
       ("6", r"412 : 4 = " + B(3), "103"),
       ("7", r"47 : 4 = " + B(2) + " Rest " + B(1), "11 Rest 3"),
       ("8", r"7,5 : 3 = " + B(3), "2,5"),
       ("9", r"6x + 18 = " + B(1) + r"\mal(x + " + B(1) + ")", "6\\mal(x + 3)"),
       ("10", r"(x\textsuperscript{2} + 5x + 6) : (x + 2) = x + " + B(1), "x + 3")]
P.append(r"""\label{check}
\section*{\sffamily\Huge\color{navy}Wo fange ich an?}
Rechne so weit du kannst. Wenn du eine Aufgabe nicht sicher kannst, beginnst du bei dieser Stufe.\par\medskip
{\renewcommand{\arraystretch}{1.9}\begin{tabular}{|c|p{13.2cm}|}\hline
\textbf{Stufe} & \textbf{Aufgabe}\\\hline
""" + "\n".join(r"%s & %s\\\hline" % (n, a) for n, a, s in chk) + r"""
\end{tabular}}
\newpage
""")
for n, a, s in chk: sol("Eingangscheck", "check", "Stufe " + n, s)

def jetzt(text, cells, label, gap="7mm"):
    return r"\begin{jetztdu}\label{%s}%s\par\medskip" % (label, text) + "\n" + zwei(cells, gap) + r"\end{jetztdu}"

# ================================================================ Stufe 1
s = [r"\label{st1}" + schritt(1, "Malnehmen ist Fläche")]
s.append(r"""\begin{erklaer}
\begin{minipage}[c]{0.55\linewidth}
Das Rechteck ist \brt{4} Kästchen breit und \hoe{3} Kästchen hoch.\par
Es hat 3 Reihen mit je 4 Kästchen.\par\medskip
\hoe{3}\mal\brt{4} = \fla{12}\par
Die Fläche ist \fla{12} Kästchen.
\end{minipage}\hfill
\begin{minipage}[c]{0.4\linewidth}\centering
""" + grid(4, 3, "4", "3", u=0.85, flab="12") + r"""
\end{minipage}
\end{erklaer}
\begin{merke}\large \hoe{Höhe}\mal\brt{Breite} = \fla{Fläche}\end{merke}""")
ex = [(2, 5), (3, 6), (4, 4), (5, 3)]
cells = [mini(r"\aufg{%s)}\par\smallskip %s\par\medskip \hoe{\luecke[1cm]}\mal\brt{\luecke[1cm]} = \fla{\luecke[1.3cm]}" % (ABC[i], grid(w, h, None, None, u=0.75))) for i, (h, w) in enumerate(ex)]
s.append(jetzt("Zähle. Schreibe die Malaufgabe: \\hoe{Höhe}\\mal\\brt{Breite} = \\fla{Fläche}.", cells, "j1"))
for i, (h, w) in enumerate(ex): sol("Stufe 1", "j1", "%s)" % ABC[i], "%d\\mal%d = %d" % (h, w, h * w))
P += s + [r"\newpage"]

# ================================================================ Stufe 2
s = [r"\label{st2}" + schritt(2, "Teilen heißt: die Breite suchen")]
s.append(r"""\begin{erklaer}
\begin{minipage}[c]{0.55\linewidth}
Rechne \fla{12} : \hoe{3}.\par
Das Rechteck hat die Fläche \fla{12} und die Höhe \hoe{3}.\par
Ich lege die 12 Kästchen in 3 Reihen. Jede Reihe hat \brt{4} Kästchen.\par\medskip
\fla{12} : \hoe{3} = \brt{4}, \enspace denn \hoe{3}\mal\brt{4} = \fla{12}.
\end{minipage}\hfill
\begin{minipage}[c]{0.4\linewidth}\centering
""" + grid(4, 3, "?", "3", u=0.85, flab="12") + r"""
\end{minipage}
\end{erklaer}
\begin{merke}\large \fla{Fläche} : \hoe{Höhe} = \brt{Breite}\par\normalsize Die Probe ist die Malaufgabe: \hoe{Höhe}\mal\brt{Breite} = \fla{Fläche}.\end{merke}""")
ex = [(15, 3), (20, 4), (18, 6), (24, 8)]
cells = [mini(r"\aufg{%s)} \fla{%d} : \hoe{%d} = %s\par\smallskip %s\par\smallskip Probe: \hoe{%d}\mal%s = \fla{%d}" % (ABC[i], A, m, B(1), grid(A // m, m, "?", str(m), u=0.6, flab=str(A)), m, B(1), A)) for i, (A, m) in enumerate(ex)]
s.append(jetzt("Wie breit ist das Rechteck? Zähle die Kästchen in einer Reihe.", cells, "j2", "5mm"))
for i, (A, m) in enumerate(ex): sol("Stufe 2", "j2", "%s) %d : %d" % (ABC[i], A, m), "%d; Probe: %d\\mal%d = %d" % (A // m, m, A // m, A))
P += s + [r"\newpage"]

# ================================================================ Stufe 3
def jetzt_rows(text, rows, label, gap="6mm"):
    return r"\begin{jetztdu}\label{%s}%s\par\medskip" % (label, text) + "\n" + (r"\par\vspace{%s}" % gap + "\n").join(rows) + r"\end{jetztdu}"
def ueben(nr, titel, hinweis, rows, label, kontr, gap="8mm"):
    return [r"\schritt{Stufe %d · Üben mit Bild}{%s}{\niveau{%d}}" % (nr, titel, N), r"{\large %s}\par\medskip\label{%s}" % (hinweis, label), (r"\par\vspace{%s}" % gap + "\n").join(rows), kontrolle(kontr, nr), r"\newpage"]
def kopf_a(k, A, m, extra=""): return r"\aufg{%s)} \fla{%s} : \hoe{%s}%s\par\smallskip " % (ABC[k], A, m, extra)

s = [r"\label{st3}" + schritt(3, "Erst ein großes Stück")]
s.append(r"""\begin{erklaer}
Rechne \fla{156} : \hoe{12}. So viele Kästchen kann man nicht zählen. Ich lege das Rechteck in \textbf{Stücken}.\par\medskip
\begin{minipage}[c]{0.5\linewidth}
Ich nehme ein Stück mit der Breite \brt{10}.\par
Seine Fläche: \hoe{12}\mal\brt{10} = \fla{120}.\par
Das passt, denn 120 ist kleiner als 156.\par\medskip
Breite 20 passt nicht:\par \hoe{12}\mal 20 = 240. Das ist zu viel.
\end{minipage}\hfill
\begin{minipage}[c]{0.46\linewidth}\centering
""" + rect([{"lab": "12", "h": 1}], [{"lab": "10", "w": 10, "cells": ["120"], "hl": True}], rest={"w": 3, "lab": ""}, W=6.4, H=2.4) + r"""
\end{minipage}
\end{erklaer}
\begin{merke}\large Nimm zuerst ein Stück mit der Breite 10, 20, 30 \dots{} oder 100, 200 \dots\par Das Stück soll \textbf{so breit wie möglich} sein, aber nicht zu viel Fläche haben.\end{merke}""")
def kreuz(opts): return r" \quad ".join(r"\tikz[baseline=-0.6ex]\draw[line width=0.7pt] (0,-0.2) rectangle (0.45,0.25); %d" % o for o in opts)
def a3(k, A, m):
    w1 = stuecke(A, m)[0][0]; st = 10 ** (len(str(w1)) - 1)
    opts = [w1 - st if w1 > st else max(1, st // 10), w1, w1 + st]
    right = r"Welches erste Stück passt?\par\medskip Breite: \enspace %s%sFläche: \hoe{%d}\mal%s = %s%sZu viel? \enspace \hoe{%d}\mal%d = %s" % (kreuz(opts), SP, m, B(2), B(3), SP, m, w1 + st, B(3))
    sol(SEC, LAB, "%s) %d : %d" % (ABC[k], A, m), "erstes Stück Breite %d: %d\\mal%d = %d; %d\\mal%d = %d ist zu viel" % (w1, m, w1, m * w1, m, w1 + st, m * (w1 + st)))
    return row(kopf_a(k, A, m) + bild_aufg(A, m, 5.8), right)
S34 = [(84, 4), (72, 6)]
SEC, LAB = "Stufe 3", "j3"
s.append(jetzt_rows("Welches erste Stück passt? Kreuze an. Rechne seine Fläche aus.", [a3(k, A, m) for k, (A, m) in enumerate(S34)], "j3"))
P += s + [r"\newpage"]
U3 = [(78, 6), (92, 4), (75, 5)]
SEC, LAB = "Stufe 3 · Üben", "u3"
P += ueben(3, "Erst ein großes Stück", "Finde das erste Stück. Prüfe auch: Ist das nächstgrößere Stück zu viel?", [a3(k, A, m) for k, (A, m) in enumerate(U3)], "u3", [str(stuecke(A, m)[0][0]) for A, m in U3] + [str(stuecke(A, m)[0][1]) for A, m in U3])

# ================================================================ Stufe 4
s = [r"\label{st4}" + schritt(4, "Was ist noch übrig?")]
s.append(r"""\begin{erklaer}
\begin{minipage}[c]{0.5\linewidth}
Von \fla{156} sind \fla{120} belegt.\par
Übrig sind 156 $-$ 120 = \fla{36}.\par\medskip
Zweites Stück: \hoe{12}\mal\brt{3} = \fla{36}.\par
Jetzt ist die Fläche voll.\par\medskip
Die ganze Breite: \brt{10} + \brt{3} = \brt{13}.\par
\textbf{156 : 12 = 13}
\end{minipage}\hfill
\begin{minipage}[c]{0.46\linewidth}\centering
""" + rect([{"lab": "12", "h": 1}], [{"lab": "10", "w": 10, "cells": ["120"]}, {"lab": "3", "w": 3, "cells": ["36"], "hl": True}], total="13", W=6.4, H=2.4) + r"""
\end{minipage}
\end{erklaer}
\begin{merke}\large Ziehe ab, was schon belegt ist. Lege für den Rest das nächste Stück. Zum Schluss zählst du alle Breiten zusammen.\end{merke}""")
def a4(k, A, m, note=""):
    pc = stuecke(A, m); (w1, a1, r1) = pc[0]
    pic = rect([{"lab": str(m), "h": 1}], [{"lab": str(w1), "w": w1, "cells": [str(a1)]}], rest={"w": sum(w for w, a, r in pc[1:]) or 1, "lab": "?"}, W=5.8, H=1.8)
    right = r"übrig: %d $-$ %d = %s%s2.\,Stück: \hoe{%d}\mal%s = %s%sBreite: %d + %s = %s" % (A, a1, B(2), SP, m, B(1), B(2), SP, w1, B(1), B(2))
    sol(SEC, LAB, "%s) %d : %d" % (ABC[k], A, m), q_int(A, m))
    return row(kopf_a(k, A, m, note) + pic, right)
SEC, LAB = "Stufe 4", "j4"
s.append(jetzt_rows("Das erste Stück ist schon gelegt. Was ist übrig? Finde das zweite Stück.", [a4(k, A, m, r" \enspace{\small(wie Stufe 3)}") for k, (A, m) in enumerate(S34)], "j4"))
P += s + [r"\newpage"]
SEC, LAB = "Stufe 4 · Üben", "u4"
P += ueben(4, "Was ist noch übrig?", "Das erste Stück ist schon gelegt. Was ist übrig? Finde das zweite Stück.", [a4(k, A, m) for k, (A, m) in enumerate(U3)], "u4", [str(A // m) for A, m in U3])

# ================================================================ Stufe 5
A0, m0 = 744, 6; pc0 = stuecke(A0, m0)
s = [r"\label{st5}" + schritt(5, "Die Stück-Tabelle")]
s.append(r"""\begin{erklaer}
Bei großen Zahlen schreibe ich die Stücke in eine Tabelle. Beispiel: \fla{744} : \hoe{6}.\par\medskip
\begin{minipage}[c]{0.52\linewidth}
""" + table([(str(i + 1) + ".", str(w), str(a), str(r)) for i, (w, a, r) in enumerate(pc0)], total=("124", "744", None)) + r"""
\end{minipage}\hfill
\begin{minipage}[c]{0.44\linewidth}\centering
""" + rect([{"lab": "6", "h": 1}], [{"lab": str(w), "w": w, "cells": [str(a)]} for (w, a, r) in pc0], total="124", W=6.0, H=2.0) + r"""
\end{minipage}\par\medskip
Probe: Alle Flächen zusammen: 600 + 120 + 24 = \fla{744}. Das ist die ganze Fläche.
\end{erklaer}
\begin{merke}\large Die Zahlen stehen \textbf{stellengerecht}: Einer unter Einern, Zehner unter Zehnern.\par Erst Hunderter-Stücke, dann Zehner-Stücke, dann Einer-Stücke.\end{merke}""")
def a5(k, A, m, pic=True):
    pc = stuecke(A, m)
    left = kopf_a(k, A, m) + (bild_aufg(A, m, 5.8) if pic else "")
    right = table([], blank_rows=len(pc)) + SP + r"Breite: %s%sProbe: %s = %d" % (B(3), SP, " + ".join(B(3) for _ in pc), A)
    sol(SEC, LAB, "%s) %d : %d" % (ABC[k], A, m), q_int(A, m) + "; Flächen: " + " + ".join(str(a) for w, a, r in pc) + " = %d" % A)
    return row(left, right, "0.36")
SEC, LAB = "Stufe 5", "j5"
s.append(jetzt_rows("Fülle die Stück-Tabelle aus. Probe: Zähle alle Flächen zusammen.", [a5(k, A, m) for k, (A, m) in enumerate([(91, 7), (138, 6)])], "j5"))
P += s + [r"\newpage"]
U5 = [(84, 7), (195, 5), (276, 12)]
SEC, LAB = "Stufe 5 · Üben", "u5"
P += ueben(5, "Die Stück-Tabelle", "Fülle die Tabelle aus. Schreibe jedes Stück in eine neue Zeile.", [a5(k, A, m) for k, (A, m) in enumerate(U5)], "u5", [str(A // m) for A, m in U5])

# ================================================================ Stufe 6 (Null)
s = [r"\label{st6}" + schritt(6, "Es fehlt ein Stück: die Null")]
s.append(r"""\begin{erklaer}
\begin{minipage}[c]{0.52\linewidth}
Rechne \fla{412} : \hoe{4}.\par
1.\,Stück: \hoe{4}\mal\brt{100} = 400. Übrig: 12.\par
Ein Zehner-Stück? \hoe{4}\mal 10 = 40. Das ist mehr als 12.\par
Es passt \textbf{kein} Zehner-Stück: \textbf{0 Zehner}.\par
2.\,Stück: \hoe{4}\mal\brt{3} = 12. Übrig: 0.\par\medskip
Breite: 100 + 3 = \brt{103}. \enspace\textbf{412 : 4 = 103}
\end{minipage}\hfill
\begin{minipage}[c]{0.44\linewidth}\centering
""" + rect([{"lab": "4", "h": 1}], [{"lab": "100", "w": 100, "cells": ["400"]}, {"lab": "3", "w": 3, "cells": ["12"]}], total="103", W=6.0, H=2.0) + r"""
\end{minipage}
\end{erklaer}
\begin{merke}\large Passt kein Zehner-Stück, schreibst du im Ergebnis eine \textbf{0} für die Zehner.\par Kontrolle: 400 : 4 ist schon 100. Das Ergebnis muss also über 100 liegen.\end{merke}""")
cb = r"\tikz[baseline=-0.6ex]\draw[line width=0.7pt] (0,-0.2) rectangle (0.45,0.25);"
def a6(k, A, m):
    right = r"Passt ein Zehner-Stück? \enspace %s ja \enspace %s nein%s%s" % (cb, cb, SP, ger(A, m))
    sol(SEC, LAB, "%s) %d : %d" % (ABC[k], A, m), q_int(A, m) + "; kein Zehner-Stück")
    return row(kopf_a(k, A, m) + bild_aufg(A, m, 5.6), right)
SEC, LAB = "Stufe 6", "j6"
s.append(jetzt_rows("Teile. Achte auf die Null.", [a6(k, A, m) for k, (A, m) in enumerate([(624, 6)])], "j6"))
P += s + [r"\newpage"]
U6 = [(735, 7), (909, 9)]
SEC, LAB = "Stufe 6 · Üben", "u6"
P += ueben(6, "Es fehlt ein Stück: die Null", "Teile. Prüfe bei jeder Aufgabe, ob ein Zehner-Stück passt.", [a6(k, A, m) for k, (A, m) in enumerate(U6)], "u6", [str(A // m) for A, m in U6])

# ================================================================ Stufe 7 (Rest)
s = [r"\label{st7}" + schritt(7, "Teilen mit Rest")]
s.append(r"""\begin{erklaer}
\begin{minipage}[c]{0.52\linewidth}
Rechne \fla{161} : \hoe{12}.\par
Stücke: \hoe{12}\mal\brt{10} = 120, \enspace \hoe{12}\mal\brt{3} = 36.\par
Übrig: 161 $-$ 120 $-$ 36 = \rst{5}.\par\medskip
5 ist kleiner als \hoe{12}. Schon ein Stück mit der Breite 1 hätte die Fläche 12. Darum bleibt ein \rst{Rest}.\par\medskip
\textbf{161 : 12 = 13 Rest 5}\par
Probe: \hoe{12}\mal\brt{13} + \rst{5} = 156 + 5 = \fla{161}
\end{minipage}\hfill
\begin{minipage}[c]{0.44\linewidth}\centering
""" + rect([{"lab": "12", "h": 1}], [{"lab": "10", "w": 10, "cells": ["120"]}, {"lab": "3", "w": 3, "cells": ["36"]}], total="13", out="Rest 5", W=5.2, H=2.4) + r"""
\end{minipage}
\end{erklaer}
\begin{merke}\large Der \rst{Rest} ist immer \textbf{kleiner als die Höhe}.\par Probe: \hoe{Höhe}\mal\brt{Breite} + \rst{Rest} = \fla{Fläche}\end{merke}""")
def a7(k, A, m):
    right = ger(A, m, rest=True) + SP + r"Probe: \hoe{%d}\mal%s = %s" % (m, B(2), B(3)) + SP + r"\hspace*{14mm}%s + %s = %d" % (B(3), B(1), A)
    sol(SEC, LAB, "%s) %d : %d" % (ABC[k], A, m), q_int(A, m))
    pic = rect([{"lab": str(m), "h": 1}], [], rest={"w": 1, "lab": str(A)}, out="?", W=5.0, H=1.8)
    return row(kopf_a(k, A, m) + pic, right)
SEC, LAB = "Stufe 7", "j7"
s.append(jetzt_rows("Teile. Schreibe den Rest auf. Rechne die Probe aus.", [a7(k, A, m) for k, (A, m) in enumerate([(47, 4)])], "j7"))
P += s + [r"\newpage"]
SEC, LAB = "Stufe 7 · Üben", "u7"
rows7 = [a7(k, A, m) for k, (A, m) in enumerate([(59, 5)])]
rows7.append(r"\aufg{b)} \textbf{Sachaufgabe:} 50 Kinder fahren mit Kleinbussen. In einen Bus passen 8 Kinder. Wie viele Busse braucht man?%s Die \fla{Fläche} ist %s. \enspace Die \hoe{Höhe} ist %s.%s50 : 8 = %s Rest %s%sAntwort: \linie" % (SP, B(2), B(1), SP, B(1), B(1), SP))
sol(SEC, LAB, "b) Busse", "Fläche 50, Höhe 8; 8\\mal6 = 48, Rest 2; für die 2 übrigen Kinder braucht man noch einen Bus: 7 Busse")
P += ueben(7, "Teilen mit Rest", "Teile mit Rest. Bei der Sachaufgabe überlegst du: Was ist die Fläche, was ist die Höhe?", rows7, "u7", ["11 Rest 4", "7 Busse"])

# ================================================================ Stufe 8 (Kommazahlen)
s = [r"\label{st8}" + schritt(8, "Kommazahlen teilen")]
s.append(r"""\begin{erklaer}
\begin{minipage}[c]{0.54\linewidth}
Rechne \fla{7,5} : \hoe{3}.\par
1.\,Stück: \hoe{3}\mal\brt{2} = \fla{6}. Übrig: 7,5 $-$ 6 = 1,5.\par\medskip
Ich tausche: 1,5 sind \textbf{15 Zehntel}.\par
\hoe{3}\mal\brt{5 Zehntel} = 15 Zehntel.\par
2.\,Stück: Breite \brt{0,5}. Übrig: 0.\par\medskip
\textbf{7,5 : 3 = 2,5}\par
Probe: \hoe{3}\mal\brt{2,5} = 6 + 1,5 = \fla{7,5}
\end{minipage}\hfill
\begin{minipage}[c]{0.42\linewidth}\centering
""" + rect([{"lab": "3", "h": 1}], [{"lab": "2", "w": 20, "cells": ["6"]}, {"lab": "0,5", "w": 5, "cells": ["1,5"]}], total="2,5", W=5.2, H=2.2) + r"""\par\medskip
""" + table([("1.", "2,0", "6,0", "1,5"), ("2.", "0,5", "1,5", "0,0")], dec=True) + r"""
\end{minipage}
\end{erklaer}
\begin{merke}\large Ist etwas übrig, \textbf{tausche} in die nächstkleinere Einheit: 1 Einer = 10 Zehntel, 1 Zehntel = 10 Hundertstel.\par Komma unter Komma!\end{merke}""")
def ger_dez(A, m):
    Q = A // m; e, z = divmod(Q, 10); r1 = A - m * e * 10
    zz = [r"1.\,Stück: \hoe{%d}\mal%s = %s" % (m, B(1), B(2)),
          r"\hspace*{6mm}übrig: %s $-$ %s = %s" % (dez(A, 1), B(2), B(3)),
          r"Ich tausche: %s = %s Zehntel" % (B(3), B(2)),
          r"2.\,Stück: \hoe{%d}\mal%s Zehntel = %s Zehntel" % (m, B(1), B(2)),
          r"Breite: %s + %s = %s" % (B(1), B(3), B(3))]
    lo = "%d\\mal%d = %d, übrig %s = %d Zehntel; %d\\mal%d Zehntel = %d Zehntel, Breite 0,%d; %d + 0,%d = %s; Probe: %d\\mal%s = %s" % (m, e, m * e, dez(r1, 1), r1, m, z, r1, z, e, z, dez(Q, 1), m, dez(Q, 1), dez(A, 1))
    return SP.join(zz), lo
def a8(k, A, m, first=False):
    g, lo = ger_dez(A, m); Q = A // m; e = Q // 10
    if first: pic = rect([{"lab": str(m), "h": 1}], [{"lab": str(e), "w": 10, "cells": [""]}], rest={"w": 4, "lab": "?"}, W=5.4, H=1.8)
    else: pic = bild_aufg(dez(A, 1), m, 5.4)
    sol(SEC, LAB, "%s) %s : %d" % (ABC[k], dez(A, 1), m), lo)
    return row(kopf_a(k, dez(A, 1), m) + pic, g)
SEC, LAB = "Stufe 8", "j8"
s.append(jetzt_rows("Teile mit Stücken. Tausche, wenn etwas übrig ist.", [a8(k, A, m) for k, (A, m) in enumerate([(45, 3)])], "j8"))
P += s + [r"\newpage"]
U8 = [(78, 6), (96, 8), (56, 4)]
SEC, LAB = "Stufe 8 · Üben", "u8"
P += ueben(8, "Kommazahlen teilen", "Das erste Stück ist schon eingezeichnet. Wie breit ist es? Dann tauschst du in Zehntel.", [a8(k, A, m, True) for k, (A, m) in enumerate(U8)], "u8", [dez(A // m, 1) for A, m in U8])

# ================================================================ Stufe 9 (Ausklammern)
s = [r"\label{st9}" + schritt(9, "Ausklammern")]
s.append(r"""\begin{erklaer}
\begin{minipage}[c]{0.54\linewidth}
Schreibe \fla{6x + 18} als Malaufgabe (Produkt).\par
Ich denke mir ein Rechteck aus zwei Teilen: \fla{6x} und \fla{18}.\par
Diesmal suche ich die \hoe{Höhe}: Welche Zahl steckt in 6x und in 18? \hoe{6}.\par
Dann teile ich: 6x : 6 = \brt{x}, \enspace 18 : 6 = \brt{3}.\par\medskip
\textbf{6x + 18 = 6\mal(x + 3)}
\end{minipage}\hfill
\begin{minipage}[c]{0.42\linewidth}\centering
""" + rect([{"lab": "6", "h": 1}], [{"lab": "x", "w": 3, "cells": ["6x"]}, {"lab": "3", "w": 1.4, "cells": ["18"]}], total="x + 3", W=5.2, H=2.2) + r"""
\end{minipage}
\end{erklaer}
\begin{merke}\large Ausklammern: Die \hoe{Höhe} ist der größte gemeinsame Faktor: die größte Zahl, die in beiden Teilen steckt. Teile beide Teile durch die Höhe. Die \brt{Breiten} kommen in die Klammer.\par\normalsize Distributivgesetz rückwärts: a\mal b + a\mal c = a\mal(b + c)\end{merke}""")
def a9(k, mm, nn):
    g = r"""\begin{minipage}[t]{\linewidth}"""
    kk = math.gcd(mm, nn); a, b = mm // kk, nn // kk; T1 = cx(mm, "x")
    pic = rect([{"lab": r"\luecke[0.9cm]", "h": 1}], [{"lab": r"\luecke[0.9cm]", "w": 3, "cells": [T1]}, {"lab": r"\luecke[0.9cm]", "w": 1.6, "cells": [str(nn)]}], W=5.0, H=1.8, minw=1.9, fs=r"\large", lo=0.6)
    right = r"Höhe (gemeinsamer Faktor): %s%s%s : %s = %s%s%d : %s = %s%s%s + %d = %s\mal(%s + %s)" % (B(1), SP, T1, B(1), B(2), SP, nn, B(1), B(1), SP, T1, nn, B(1), B(2), B(1))
    sol(SEC, LAB, "%s) %s + %d" % (ABC[k], T1, nn), "Höhe %d; %s : %d = %s, %d : %d = %d; %d\\mal(%s + %d)" % (kk, T1, kk, cx(a, "x"), nn, kk, b, kk, cx(a, "x"), b))
    return row(r"\aufg{%s)} \fla{%s + %d}\par\smallskip " % (ABC[k], T1, nn) + pic, right, "0.42")
SEC, LAB = "Stufe 9", "j9"
s.append(jetzt_rows("Finde die Höhe. Teile beide Teile durch die Höhe. Schreibe die Malaufgabe.", [a9(k, mm, nn) for k, (mm, nn) in enumerate([(4, 12), (5, 35)])], "j9"))
P += s + [r"\newpage"]
U9 = [(3, 21), (8, 20), (10, 15)]
SEC, LAB = "Stufe 9 · Üben", "u9"
P += ueben(9, "Ausklammern", "Finde die Höhe. Teile beide Teile durch die Höhe. Schreibe die Malaufgabe.", [a9(k, mm, nn) for k, (mm, nn) in enumerate(U9)], "u9", ["%d\\mal(%s + %d)" % (math.gcd(mm, nn), cx(mm // math.gcd(mm, nn), "x"), nn // math.gcd(mm, nn)) for mm, nn in U9])

# ================================================================ Stufe 10 (Terme teilen)
s = [r"\label{st10}" + schritt(10, "Terme teilen")]
s.append(r"""\begin{erklaer}
\begin{minipage}[c]{0.56\linewidth}
Rechne \fla{(x\textsuperscript{2} + 5x + 6)} : \hoe{(x + 2)}.\par
Die Höhe hat zwei Reihen: \hoe{x} und \hoe{2}.\par\medskip
1.\,Stück: Für x\textsuperscript{2} brauche ich x\mal x. Breite \brt{x}.\par
Fläche: (x + 2)\mal x = x\textsuperscript{2} + 2x.\par
Übrig: (x\textsuperscript{2} + 5x + 6) $-$ (x\textsuperscript{2} + 2x) = 3x + 6.\par\medskip
2.\,Stück: Für 3x brauche ich x\mal 3. Breite \brt{3}.\par
Fläche: (x + 2)\mal 3 = 3x + 6. Übrig: 0.\par\medskip
\textbf{(x\textsuperscript{2} + 5x + 6) : (x + 2) = x + 3}
\end{minipage}\hfill
\begin{minipage}[c]{0.4\linewidth}\centering
""" + rect([{"lab": "x", "h": 7}, {"lab": "2", "h": 2}], [{"lab": "x", "w": 7, "cells": [SQ, "2x"]}, {"lab": "3", "w": 3, "cells": ["3x", "6"]}], total="x + 3", W=5.0, H=2.8, minh=0.9) + r"""
\end{minipage}
\end{erklaer}
\begin{merke}\large Wie bei Zahlen: Stück legen, abziehen, nächstes Stück.\par Probe: (x + 2)\mal(x + 3) = x\textsuperscript{2} + 3x + 2x + 6 = x\textsuperscript{2} + 5x + 6\end{merke}""")
def a10(k, q, p):
    b, c = q + p, q * p; D = poly(1, b, c)
    pic = rect([{"lab": "x", "h": 7}, {"lab": str(q), "h": 2}], [{"lab": "x", "w": 7, "cells": [SQ, r"\luecke[1.1cm]"]}, {"lab": r"\luecke[0.9cm]", "w": 3.5, "cells": [r"\luecke[1.1cm]", r"\luecke[1.1cm]"]}], W=4.8, H=2.6, minh=1.0, minw=2.0, fs=r"\large", lo=0.6)
    right = r"1.\,Stück: Fläche (x + %d)\mal x = %s%sübrig: %s%s2.\,Stück: Breite %s%sBreite: x + %s" % (q, B(5), SP, B(5), SP, B(1), SP, B(1))
    sol(SEC, LAB, "%s) (%s) : (x + %d)" % (ABC[k], D, q), "1. Stück Breite x, Fläche %s; übrig %s; 2. Stück Breite %d; Ergebnis x + %d; Probe: (x + %d)\\mal(x + %d) = %s" % (poly(1, q, 0), poly(0, p, c), p, p, q, p, D))
    return row(r"\aufg{%s)} \fla{(%s)} : \hoe{(x + %d)}\par\smallskip " % (ABC[k], D, q) + pic, right, "0.44")
SEC, LAB = "Stufe 10", "j10"
s.append(jetzt_rows("Fülle das Rechteck aus. Schreibe auf, was übrig ist. Finde die Breite.", [a10(k, q, p) for k, (q, p) in enumerate([(3, 4), (2, 4)])], "j10"))
P += s + [r"\newpage"]
U10 = [(5, 3), (1, 6), (4, 4)]
SEC, LAB = "Stufe 10 · Üben", "u10"
P += ueben(10, "Terme teilen", "Fülle das Rechteck aus. Die Fläche oben links ist schon eingetragen.", [a10(k, q, p) for k, (q, p) in enumerate(U10)], "u10", ["x + %d" % p for q, p in U10])

# ================================================================ Legematerial
strips = []
for r in range(12):
    strips.append(r"\draw[line width=0.8pt] (0,%.2f) rectangle (10,%.2f);" % (-r * 1.2, -r * 1.2 - 1))
    strips.append(r"\draw[black!50,line width=0.4pt,shift={(0,%.2f)}] (0,0) grid (10,1);" % (-r * 1.2 - 1))
cubes = []
for r in range(12):
    for c in range(4):
        cubes.append(r"\draw[line width=0.8pt] (%.2f,%.2f) rectangle (%.2f,%.2f);" % (11 + c * 1.3, -r * 1.2, 12 + c * 1.3, -r * 1.2 - 1))
P.append(r"""\label{lege}
\schritt{Legematerial}{Zehnerstreifen und Einer}{\niveau{1}}
Schneide aus: links \textbf{Zehnerstreifen} (10 Kästchen), rechts \textbf{Einer} (1 Kästchen). Am besten auf festes Papier kopieren.\par\medskip
\begin{tikzpicture}[scale=1]
""" + "\n".join(strips + cubes) + r"""
\end{tikzpicture}
\newpage
\schritt{Legematerial}{Der Legeplan}{\niveau{1}}
\textbf{So legst du \fla{36} : \hoe{3}:} Lege 3 Zehnerstreifen untereinander. Das ist ein Stück mit der Höhe \hoe{3} und der Breite \brt{10}. Seine Fläche ist 30. Für die übrigen 6 legst du Einer in 3 Reihen dazu: 2 in jede Reihe. Die Breite ist \brt{12}.\par\medskip
\begin{tikzpicture}
\draw[black!45,line width=0.4pt] (0,0) grid (16,-10);
\draw[line width=1.2pt] (0,0) -- (16,0); \draw[line width=1.2pt] (0,0) -- (0,-10);
\foreach \y in {1,...,10}{\node[anchor=east,text=hoeheD,font=\sffamily\bfseries] at (-0.15,-\y+0.5) {\y};}
\foreach \x in {1,...,16}{\node[text=breiteD,font=\sffamily\bfseries\small] at (\x-0.5,0.35) {\x};}
\node[anchor=south west,text=hoeheD,font=\sffamily\bfseries] at (-1.1,0.55) {Höhe};
\node[anchor=south,text=breiteD,font=\sffamily\bfseries] at (8,0.8) {Breite};
\end{tikzpicture}\par\medskip
\textbf{Lege auch:} \enspace 48 : 4 \enspace·\enspace 26 : 2 \enspace·\enspace 55 : 5 \enspace·\enspace 39 : 3 \enspace·\enspace 28 : 2. Schreibe zu jeder Aufgabe die Stücke auf.
\newpage
""")
for a, (A, m) in zip("abcde", [(48, 4), (26, 2), (55, 5), (39, 3), (28, 2)]): sol("Legeplan", "lege", "%d : %d" % (A, m), q_int(A, m))

# ================================================================ Selbstcheck mit Prüfaufgaben
items = [("1", "Ich schreibe die Fläche als Malaufgabe.", "4\\mal7 = " + B(2), "28"),
         ("2", "Teilen heißt: die Breite suchen.", "35 : 5 = " + B(1), "7"),
         ("3", "Ich finde das erste Stück.", "92 : 4, erstes Stück: " + B(2), "20"),
         ("4", "Ich rechne, was übrig ist.", "92 $-$ 80 = " + B(2), "12"),
         ("5", "Ich fülle die Stück-Tabelle aus.", "184 : 8 = " + B(2), "23"),
         ("6", "Ich denke an die Null.", "721 : 7 = " + B(3), "103"),
         ("7", "Ich teile mit Rest.", "38 : 5 = " + B(1) + " Rest " + B(1), "7 Rest 3"),
         ("8", "Ich teile Kommazahlen.", "9,6 : 3 = " + B(3), "3,2"),
         ("9", "Ich klammere aus.", "5x + 20 = " + B(3), "5\\mal(x + 4)"),
         ("10", "Ich teile Terme.", "(x\\textsuperscript{2} + 7x + 10) : (x + 2) = " + B(3), "x + 5")]
face = {"g": r"\tikz[baseline=-0.7ex]{\draw[line width=1.1pt] (0,0) circle (0.3); \fill (-0.11,0.09) circle (0.04) (0.11,0.09) circle (0.04); \draw[line width=1pt] (-0.15,-0.07) arc (200:340:0.16);}",
        "m": r"\tikz[baseline=-0.7ex]{\draw[line width=1.1pt] (0,0) circle (0.3); \fill (-0.11,0.09) circle (0.04) (0.11,0.09) circle (0.04); \draw[line width=1pt] (-0.15,-0.1) -- (0.15,-0.1);}",
        "s": r"\tikz[baseline=-0.7ex]{\draw[line width=1.1pt] (0,0) circle (0.3); \fill (-0.11,0.09) circle (0.04) (0.11,0.09) circle (0.04); \draw[line width=1pt] (-0.15,-0.17) arc (160:20:0.16);}"}
box = r"\tikz[baseline=-0.7ex]\draw[line width=0.9pt] (-0.25,-0.25) rectangle (0.25,0.25);"
P.append(r"""\label{selbst}
\section*{\sffamily\Huge\color{navy}Selbstcheck}
Löse die Prüfaufgabe. Kreuze dann an, wie sicher du bist. Bei """ + face["m"] + " oder " + face["s"] + r""" schaust du dir die Stufe noch einmal an.\par\medskip
{\renewcommand{\arraystretch}{2.05}
\begin{tabular}{|c|>{\raggedright\arraybackslash}p{5.0cm}|>{\raggedright\arraybackslash}p{6.2cm}|c|c|c|}\hline
\textbf{Stufe} & \textbf{Ich kann \dots} & \textbf{Prüfaufgabe} & """ + face["g"] + " & " + face["m"] + " & " + face["s"] + r"""\\\hline
""" + "\n".join(r"%s & %s & %s & %s & %s & %s\\\hline" % (n, t, a, box, box, box) for n, t, a, s in items) + r"""
\end{tabular}}
\newpage
""")
for n, t, a, s in items: sol("Selbstcheck", "selbst", "Stufe " + n, s)

ORDER = ["Eingangscheck", "Stufe 1", "Stufe 2", "Stufe 3", "Stufe 3 · Üben", "Stufe 4", "Stufe 4 · Üben", "Stufe 5", "Stufe 5 · Üben", "Stufe 6", "Stufe 6 · Üben", "Stufe 7", "Stufe 7 · Üben",
         "Stufe 8", "Stufe 8 · Üben", "Stufe 9", "Stufe 9 · Üben", "Stufe 10", "Stufe 10 · Üben", "Legeplan", "Selbstcheck"]
P.append(notizen())
P.append(loesungen([(k, L[k]) for k in ORDER], HEFT))
P.append(ende())
build(os.path.join(HERE, "Konzeptheft_1_Basis_Teilen_am_Rechteck.tex"), P)
SOLS = L
