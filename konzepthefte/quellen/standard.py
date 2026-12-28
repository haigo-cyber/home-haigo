# Konzeptheft 1 Standard (●●○): Teilen am Rechteck – Trainieren ohne Bild, Brücken zum Fachunterricht
import os
os.environ.setdefault("BF", "0.48")
from common import *

N = 2; HEFT = "Standard"; TITEL = "Teilen am Rechteck"
L = {}
def sol(sec, lab, a, s): L.setdefault(sec, []).append((lab, a, s))
P = [preamble(N, HEFT, TITEL)]
R = random.Random(2026121902)

def kopf(nr, titel, hinweis, art="Training"):
    return r"\schritt{%s %s}{%s}{\niveau{%d}}" % (art, nr, titel, N) + "\n" + r"{\large %s}\par\medskip" % hinweis

def ueberschlag(A, m):
    Q = A / m; k = 10 ** max(0, len(str(int(Q))) - 1); Q0 = max(1, round(Q / k)) * k
    return "%d : %d = %d" % (m * Q0, m, Q0)

def q_int(A, m):
    pc = stuecke(A, m); Q, Rr = divmod(A, m)
    t = "; ".join("%d\\mal%d = %d, übrig %d" % (m, w, a, r) for w, a, r in pc)
    br = " + ".join(str(w) for w, a, r in pc) + (" = %d" % Q if len(pc) > 1 else "")
    pr = "Probe: %d\\mal%d%s = %d" % (m, Q, (" + %d" % Rr) if Rr else "", A)
    return "Überschlag z.\\,B. %s; %s; Breite %s%s; %s" % (ueberschlag(A, m), t, br, (" Rest %d" % Rr) if Rr else "", pr)

def ger(A, m, rest=False):
    pc = stuecke(A, m); z = [r"Überschlag: %s : %s \(\approx\) %s" % (B(3), B(1), B(3))]
    for j, (w, a, r) in enumerate(pc):
        z.append(r"%d.\,Stück: \hoe{%d}\mal%s = %s" % (j + 1, m, B(len(str(w))), B(len(str(a)))))
        z.append(r"\hspace*{6mm}übrig: %s $-$ %s = %s" % (str(A) if j == 0 else B(len(str(pc[j - 1][2]))), B(len(str(a))), B(len(str(r)))))
    Q, Rr = divmod(A, m)
    z.append(("Breite: " + " + ".join(B(len(str(w))) for w, a, r in pc) + " = " + B(len(str(Q)))) if len(pc) > 1 else "Breite: " + B(len(str(Q))))
    if rest: z.append(r"Rest: " + B(len(str(Rr))))
    z.append(r"Probe: \hoe{%d}\mal%s = %s" % (m, B(len(str(Q))), B(len(str(Q * m)))))
    if rest: z.append(r"\hspace*{6mm}%s + %s = %d" % (B(3), B(1), A))
    return SP.join(z)

def zwei_s(cells, gap="8mm"): return zwei(cells, gap)

# ================================================================ Titel, Impressum, Lehrkräfte, Kurzwiederholung
cov = rect([{"lab": "12", "h": 1}], [{"lab": "10", "w": 10, "cells": ["120"]}, {"lab": "3", "w": 3, "cells": ["36"]}], total="13", W=11, H=4.2, minw=2.2, fs=r"\huge")
P.append(cover(N, HEFT, TITEL, "Halbschriftlich teilen ohne Bild,\\\\mit Brücken zum Fachunterricht.", cov, "Trainieren ohne Bild \\enspace·\\enspace Brücken zum Fachunterricht \\enspace·\\enspace Lösungen"))
P.append(impressum(HEFT, TITEL))
INH = [("Kurz und bündig: das Rechteck", "kurz", "–"), ("Training 1: Malnehmen mit Zehnerzahlen", "t1", "Kl. 4/5"), ("Training 2: Halbschriftlich teilen", "t2", "Kl. 4/5"),
       ("Training 3: Teilen mit Rest", "t3", "Kl. 5"), ("Training 4: Kommazahlen teilen", "t4", "Kl. 5/6"), ("Brücke A: Vom Rechteck zum Normalverfahren", "ba", "Kl. 5"),
       ("Brücke B: Rest als Bruch und als Kommazahl", "bb", "Kl. 6"), ("Brücke C: Durch Kommazahlen teilen", "bc", "Kl. 6"), ("Training 5: Ausklammern", "t5", "Kl. 7/8"),
       ("Brücke D: Ausklammern mit Minus und Variablen", "bd", "Kl. 7/8"), ("Training 6: Terme teilen", "t6", "Kl. 9/10")]
P.append(r"""\thispagestyle{info}
\section*{\sffamily\color{navy}Für Lehrkräfte}
\textbf{Ziel.} Das Standardheft übt das Teilen am Rechteck ohne Bild: Die Kinder stellen sich das Rechteck vor oder skizzieren es. Alle Aufgaben verlangen die Zwischenschritte. Das Gerüst wird von Seite zu Seite zurückgenommen: erst vorgegebene Zeilen, dann die leere Stück-Tabelle, dann nur das Kästchenfeld.\par
\textbf{Brücken zum Fachunterricht.} Vier Brücken schließen an Lehrwerk und Klassenarbeit an: das schriftliche Normalverfahren der Division (Klasse 5), der Rest als Bruch und als Kommazahl, die Division durch Kommazahlen (Klasse 6) und das Ausklammern mit Minuszeichen und Variablen (Klasse 7/8).\par
\textbf{Fachwörter.} Fläche = Dividend, Höhe = Divisor, Breite = Quotient. Im Heft steht immer zuerst die Höhe: \enquote{Höhe\mal Breite = Fläche}.\par
\textbf{Überschlag und Probe.} Jede Rechnung beginnt mit einem Überschlag und endet mit einer Probe, die wirklich gerechnet wird.\par
\textbf{Zeitbedarf.} Etwa 10 bis 13 Unterrichtsstunden, wenn alles bearbeitet wird. Die Trainings und Brücken sind auch einzeln einsetzbar.\par
\textbf{Voraussetzung.} Das Basisheft \niveau{1} oder sicheres Verständnis von Stufe 1 bis 8 dort. Für Begründungs- und Knobelaufgaben gibt es das Plusheft \niveau{3}.\par\medskip
\begin{tabular}{@{}p{11.2cm}@{\quad}l@{\quad}r@{}}
\textbf{Inhalt} & \textbf{Richtwert} & \textbf{Seite}\\[1mm]
""" + "\n".join(r"%s & %s & \pageref{%s}\\" % (t, k, l) for t, l, k in INH) + r"""
\end{tabular}
\newpage
""".replace(r"\enquote{", "„").replace("Breite = Fläche}", "Breite = Fläche“"))

P.append(r"""\label{kurz}
\schritt{Kurz und bündig}{Das Rechteck}{\niveau{2}}
\begin{erklaer}
\begin{minipage}[c]{0.52\linewidth}
\fla{156} : \hoe{12} heißt: Ein Rechteck hat die Fläche \fla{156} und die Höhe \hoe{12}. Wie breit ist es?\par\medskip
Ich lege Stück für Stück, so breit wie möglich, und schreibe auf, was übrig bleibt.\par\medskip
\begin{tabular}{@{}ll@{}}
\fla{Fläche} & = der Dividend\\
\hoe{Höhe} & = der Divisor\\
\brt{Breite} & = der Quotient
\end{tabular}
\end{minipage}\hfill
\begin{minipage}[c]{0.44\linewidth}\centering
""" + rect([{"lab": "12", "h": 1}], [{"lab": "10", "w": 10, "cells": ["120"]}, {"lab": "3", "w": 3, "cells": ["36"]}], total="13", W=6.0, H=2.2) + r"""
\end{minipage}
\end{erklaer}
\begin{merke}\large Vier Schritte, immer gleich:\par
\textbf{1. Überschlag:} 156 : 12 \(\approx\) 120 : 12 = 10, also etwas mehr als 10.\par
\textbf{2. Stücke:} \hoe{12}\mal\brt{10} = 120, übrig 36; \enspace \hoe{12}\mal\brt{3} = 36, übrig 0.\par
\textbf{3. Breite:} 10 + 3 = \brt{13}.\par
\textbf{4. Probe:} \hoe{12}\mal\brt{13} = 120 + 36 = \fla{156}.\end{merke}
\vfill
\begin{tcolorbox}[enhanced,colback=white,colframe=navy,arc=2mm,boxrule=1pt]
\begin{minipage}{0.7\linewidth}
{\sffamily\bfseries\large\color{navy}In den Mathe-Werkzeugen ansehen}\\[1mm]
Der QR-Code öffnet \enquote{Teilen am Rechteck} in den Seifferts Mathe-Werkzeugen: jede Aufgabe Schritt für Schritt, eigene Zahlen, Vorlesefunktion, Quiz.
\end{minipage}\hfill
\begin{minipage}{0.24\linewidth}\raggedleft
\qrcode[height=3cm]{""" + URL.replace("#", r"\#") + r"""}
\end{minipage}
\end{tcolorbox}
\newpage
""".replace(r"\enquote{Teilen am Rechteck}", "„Teilen am Rechteck“"))

# ================================================================ Training 1: Malnehmen mit Zehnerzahlen
sec = "Training 1"
pg = [r"\label{t1}" + kopf(1, "Malnehmen mit Zehnerzahlen", "Diese Malaufgaben brauchst du für die Stücke. Schreibe den Zwischenschritt auf.")]
it = [(12, 20), (24, 30), (15, 40), (18, 50), (13, 200), (25, 60), (16, 300), (21, 40)]
cells = []
for i, (m, w) in enumerate(it):
    d = w // (10 ** (len(str(w)) - 1)); z = 10 ** (len(str(w)) - 1)
    cells.append(mini(r"\aufg{%s)}%d\mal%d = %d\mal%d\mal%d\par\smallskip\hspace*{1.9cm}= %s\mal%d = %s" % (ABC[i], m, w, m, d, z, B(3), z, B(4))))
    sol(sec, "t1", "1%s) %d\\mal%d" % (ABC[i], m, w), "%d\\mal%d\\mal%d = %d\\mal%d = %d" % (m, d, z, m * d, z, m * w))
pg.append(r"\aufg{1}Rechne mit Zwischenschritt.\par\medskip" + zwei(cells, "5mm") + r"\par\bigskip")
vl = [17, 23]
cells = []
for i, m in enumerate(vl):
    cells.append(mini(r"\aufg{%s)} Vielfachenleiste für \hoe{%d}%s" % (ABC[i], m, SP) + SP.join(r"%d\mal%d = %s" % (f, m, B(4)) for f in (1, 2, 5, 10, 20, 50))))
    sol(sec, "t1", "2%s) Vielfachenleiste %d" % (ABC[i], m), ", ".join("%d\\mal%d = %d" % (f, m, f * m) for f in (1, 2, 5, 10, 20, 50)))
pg.append(r"\aufg{2}Rechne die Vielfachenleiste aus: die Zahl mal 1, 2, 5, 10, 20 und 50. Sie hilft dir beim Teilen.\par\medskip" + zwei(cells, "5mm"))
P += pg + [r"\newpage"]

# ================================================================ Training 2: Halbschriftlich teilen (4 Seiten)
sec = "Training 2"
T2a = [(72, 6), (91, 7), (84, 4), (96, 8)]
pg = [r"\label{t2}" + kopf(2, "Halbschriftlich teilen mit Gerüst", "Erst der Überschlag. Dann Stück für Stück, mit allem, was übrig bleibt. Zum Schluss die Probe.")]
pg.append(zwei([mini(r"\aufg{%s)} \textbf{%d : %d}%s" % (ABC[i], A, m, SP) + ger(A, m)) for i, (A, m) in enumerate(T2a)], "9mm"))
for i, (A, m) in enumerate(T2a): sol(sec, "t2", "%s) %d : %d" % (ABC[i], A, m), q_int(A, m))
P += pg + [r"\newpage"]
T2b = [(744, 6), (618, 6), (952, 7), (836, 4)]
pg = [r"\label{t2b}" + kopf(2, "Halbschriftlich teilen mit Stück-Tabelle", "Schreibe den Überschlag, fülle die Stück-Tabelle aus, rechne die Probe. Achte auf Nullen im Ergebnis.")]
cells = []
for i, (A, m) in enumerate(T2b):
    cells.append(mini(r"\aufg{%s)} \textbf{%d : %d}%sÜberschlag: %s%s%s%sBreite: %s%sProbe: \hoe{%d}\mal%s = %s" % (ABC[i], A, m, SP, B(1, 5.0), SP, table([], blank_rows=3), SP, B(3), SP, m, B(3), B(3))))
    sol(sec, "t2b", "%s) %d : %d" % (ABC[i], A, m), q_int(A, m))
pg.append(zwei(cells, "7mm"))
P += pg + [r"\newpage"]
T2c = [(1464, 24), (897, 23), (612, 17), (1105, 13)]
pg = [r"\label{t2c}" + kopf(2, "Durch zweistellige Zahlen teilen", "Schreibe zuerst die Vielfachenleiste der Höhe. Dann Stück-Tabelle oder Stück-Zeilen, dann die Probe.")]
cells = []
for i, (A, m) in enumerate(T2c):
    cells.append(mini(r"\aufg{%s)} \textbf{%d : %d}%sVielfache: \hoe{%d}\mal10 = %s \par\smallskip\hspace*{1.75cm}\hoe{%d}\mal20 = %s%s%s%sProbe: %s" % (ABC[i], A, m, SP, m, B(3), m, B(3), SP, kfeld(3.5, 7.8), SP, B(1, 5.4))))
    sol(sec, "t2c", "%s) %d : %d" % (ABC[i], A, m), q_int(A, m))
pg.append(zwei(cells, "7mm"))
P += pg + [r"\newpage"]
pg = [r"\label{t2d}" + kopf(2, "Sachaufgaben und Begründen", "Übersetze die Sachaufgabe ins Rechteck: Was ist die Fläche, was ist die Höhe?")]
sa = [("Für ein Schulfest werden 168 Stühle in 12 gleich langen Reihen aufgestellt. Wie viele Stühle stehen in einer Reihe?", "168", "12", "Fläche 168, Höhe 12; " + q_int(168, 12) + "; In einer Reihe stehen 14 Stühle."),
      ("Familie Öztürk packt 375 Eier in Kartons zu je 15 Eiern. Wie viele Kartons füllt sie?", "375", "15", "Fläche 375, Höhe 15; " + q_int(375, 15) + "; Sie füllt 25 Kartons.")]
for i, s_ in enumerate(sa):
    pg.append(r"\aufg{%s)}%s%sDie \fla{Fläche} ist %s. \enspace Die \hoe{Höhe} ist %s.%s{\small Rechnung mit Überschlag, Stücken und Probe:}\par%s%sAntwort: \linie\par\bigskip" % (ABC[i], s_[0], SP, B(3), B(2), SP, kfeld(2.5), SP))
    sol(sec, "t2d", "%s)" % ABC[i], s_[3])
pg.append(r"\aufg{c)} \textbf{Begründe:} Lena rechnet 156 : 12 mit den Stücken \hoe{12}\mal 6, \hoe{12}\mal 6 und \hoe{12}\mal 1. Ist ihr Ergebnis richtig? Was ist an deinem Weg mit 10 und 3 einfacher?\par" + kfeld(2.0) + r"\par Antwort: \linie")
sol(sec, "t2d", "c)", "12\\mal6 = 72, 12\\mal6 = 72, 12\\mal1 = 12; 72 + 72 + 12 = 156, Breite 6 + 6 + 1 = 13: richtig. Mit 10 und 3 braucht man nur zwei Stücke, und 12\\mal10 rechnet man sofort.")
P += pg + [r"\newpage"]

# ================================================================ Training 3: Rest (2 Seiten)
sec = "Training 3"
T3 = [(47, 4), (157, 12), (235, 7), (301, 14)]
pg = [r"\label{t3}" + kopf(3, "Teilen mit Rest", "Der Rest muss kleiner als die Höhe sein. Probe: Höhe\\mal Breite + Rest = Fläche.")]
pg.append(zwei([mini(r"\aufg{%s)} \textbf{%d : %d}%s" % (ABC[i], A, m, SP) + ger(A, m, rest=True)) for i, (A, m) in enumerate(T3)], "8mm"))
for i, (A, m) in enumerate(T3): sol(sec, "t3", "%s) %d : %d" % (ABC[i], A, m), q_int(A, m))
P += pg + [r"\newpage"]
pg = [r"\label{t3b}" + kopf(3, "Probe und Rest deuten", "Rechne die Probe aus und entscheide dann. Bei Sachaufgaben: Was bedeutet der Rest?")]
cases = [(98, 8, 11, 10), (89, 6, 14, 6), (412, 15, 27, 7), (130, 11, 11, 9)]
cells = []
for i, (A, m, Q, r) in enumerate(cases):
    right = (Q * m + r == A and r < m); Qc, rc = divmod(A, m)
    cells.append(mini(r"\aufg{%s)}%d : %d = %d Rest %d%sProbe: \hoe{%d}\mal%s + %s = %s%s\tikz[baseline=-0.6ex]\draw (0,-0.2) rectangle (0.45,0.25); richtig \enspace \tikz[baseline=-0.6ex]\draw (0,-0.2) rectangle (0.45,0.25); falsch%sRichtig ist: %s" % (ABC[i], A, m, Q, r, SP, m, B(2), B(2), B(3), SP, SP, B(1, 3.0))))
    if right: sol(sec, "t3b", "1%s)" % ABC[i], "Probe: %d\\mal%d + %d = %d, richtig" % (m, Q, r, A))
    else: sol(sec, "t3b", "1%s)" % ABC[i], ("Probe stimmt, aber Rest %d ist nicht kleiner als %d" % (r, m) if Q * m + r == A else "Probe: %d\\mal%d + %d = %d, nicht %d" % (m, Q, r, Q * m + r, A)) + "; richtig: %d Rest %d" % (Qc, rc))
pg.append(r"\aufg{1}Richtig oder falsch?\par\medskip" + zwei(cells, "6mm") + r"\par\bigskip")
pg.append(r"\aufg{2}130 Kinder fahren mit Kleinbussen. In einen Bus passen 12 Kinder. Wie viele Busse braucht man?\par" + kfeld(2.0) + r"\par Antwort: \linie\par\bigskip")
sol(sec, "t3b", "2)", "Fläche 130, Höhe 12; 12\\mal10 = 120, Rest 10; für die 10 übrigen Kinder noch ein Bus: 11 Busse")
pg.append(r"\aufg{3}\textbf{Begründe mit dem Rechteck:} Warum ist der Rest immer kleiner als die Höhe?\par" + kfeld(1.5) + r"\par Antwort: \linie")
sol(sec, "t3b", "3)", "Wäre der Rest so groß wie die Höhe oder größer, passte noch ein Stück mit der Breite 1 hinein. Dann wäre die Breite um 1 größer.")
P += pg + [r"\newpage"]

# ================================================================ Training 4: Kommazahlen (2 Seiten)
sec = "Training 4"
def ger_dez(A, m):
    Q = A // m; e, z = divmod(Q, 10); r1 = A - m * e * 10
    zz = [r"Überschlag: %s : %d \(\approx\) %s" % (B(2), m, B(2)),
          r"1.\,Stück: \hoe{%d}\mal%s = %s" % (m, B(1), B(2)),
          r"\hspace*{6mm}übrig: %s $-$ %s = %s" % (dez(A, 1), B(2), B(3)),
          r"Ich tausche: %s = %s Zehntel" % (B(3), B(2)),
          r"2.\,Stück: \hoe{%d}\mal%s Zehntel" % (m, B(1)),
          r"\hspace*{6mm}= %s Zehntel" % B(2),
          r"Breite: %s + %s = %s" % (B(1), B(3), B(3)),
          r"Probe: \hoe{%d}\mal%s = %s" % (m, B(3), B(3))]
    lo = "%d\\mal%d = %d, übrig %s = %d Zehntel; %d\\mal%d Zehntel = %d Zehntel, Breite 0,%d; %d + 0,%d = %s; Probe: %d\\mal%s = %s" % (m, e, m * e, dez(r1, 1), r1, m, z, r1, z, e, z, dez(Q, 1), m, dez(Q, 1), dez(A, 1))
    return SP.join(zz), lo
T4 = [(78, 6), (96, 8), (126, 6), (238, 7)]
pg = [r"\label{t4}" + kopf(4, "Kommazahlen teilen", "Ist etwas übrig, tausche in Zehntel. Schreibe den Tausch auf. Komma unter Komma!")]
cells = []
for i, (A, m) in enumerate(T4):
    g, lo = ger_dez(A, m); cells.append(mini(r"\aufg{%s)} \textbf{%s : %d}%s" % (ABC[i], dez(A, 1), m, SP) + g)); sol(sec, "t4", "%s) %s : %d" % (ABC[i], dez(A, 1), m), lo)
pg.append(zwei(cells, "8mm"))
P += pg + [r"\newpage"]
T4b = [(420, 2, 4), (320, 2, 8), (1356, 2, 4), (450, 2, 6)]   # 4,2:4 ; 3,2:8 ; 13,56:4 ; 4,5:6
def lo_h(A, p, m):
    pc = stuecke(A, m); Q = A // m
    t = "; ".join("%d\\mal%s = %s, übrig %s" % (m, dez(w, p), dez(a, p), dez(r, p)) for w, a, r in pc)
    return "%s : %d = %s; %s; Probe: %d\\mal%s = %s" % (dez(A, p), m, dez(Q, p), t, m, dez(Q, p), dez(A, p))
pg = [r"\label{t4b}" + kopf(4, "Hundertstel und Nullen", "Tausche auch in Hundertstel: 1 Zehntel = 10 Hundertstel. Hänge eine Null an, wenn es nicht aufgeht: 4,2 = 4,20.")]
cells = []
for i, (A, p, m) in enumerate(T4b):
    cells.append(mini(r"\aufg{%s)} \textbf{%s : %d}%s%s%sBreite: %s%sProbe: \hoe{%d}\mal%s = %s" % (ABC[i], dez(A, p), m, SP, table([], dec=True, blank_rows=3), SP, B(4), SP, m, B(4), B(4))))
    sol(sec, "t4b", "1%s)" % ABC[i], lo_h(A, p, m))
pg.append(r"\aufg{1}Fülle die Stück-Tabelle aus.\par\medskip" + zwei(cells, "6mm") + r"\par\bigskip")
pg.append(r"\aufg{2}\textbf{Begründe:} Warum beginnt das Ergebnis von 3,2 : 8 mit 0,\dots? Denke an das erste Stück.\par" + kfeld(1.5) + r"\par Antwort: \linie")
sol(sec, "t4b", "2)", "Schon 8\\mal1 = 8 ist mehr als 3,2. Es passt kein Einer-Stück, die Breite ist kleiner als 1. Man tauscht 3,2 in 32 Zehntel: 8\\mal4 Zehntel = 32 Zehntel, also 0,4.")
P += pg + [r"\newpage"]

# ================================================================ Brücke A: Normalverfahren (2 Seiten)
def normal(A, m, show=True):
    """Schriftliche Division (Normalverfahren), Ziffern spaltengenau"""
    d = str(A); n = len(d); i = 0; cur = int(d[0])
    while cur < m and i < n - 1: i += 1; cur = cur * 10 + int(d[i])
    rows = []; q = ""
    while True:
        qq = cur // m; prod = qq * m; q += str(qq)
        rows.append((i, str(prod), True)); rem = cur - prod
        if i < n - 1:
            i += 1; cur = rem * 10 + int(d[i]); rows.append((i, str(cur) if rem else "0" + d[i], False))
        else:
            rows.append((i, str(rem), False)); break
    u = 0.52; t = [r"\begin{tikzpicture}[font=\sffamily\large]"]
    for k, ch in enumerate(d): t.append(r"\node at (%.2f,0) {%s};" % ((k + 1) * u, ch))
    t.append(r"\node[anchor=west] at (%.2f,0) {: %d = %s};" % ((n + 0.6) * u, m, r"\textbf{%s}" % str(int(q)) if show else r"\luecke[%.1fcm]" % (0.6 * len(str(int(q))) + 0.4)))
    for r_, (end, txt, line) in enumerate(rows):
        y = -(r_ + 1) * 0.62
        if not show: continue
        st = end - len(txt) + 1
        for k, ch in enumerate(txt): t.append(r"\node at (%.2f,%.2f) {%s};" % ((st + k + 1) * u, y, ch))
        if line:
            t.append(r"\node at (%.2f,%.2f) {$-$};" % ((st) * u + 0.05, y))
            t.append(r"\draw[line width=0.8pt] (%.2f,%.2f) -- (%.2f,%.2f);" % ((st + 0.5) * u - 0.1, y - 0.3, (end + 1.5) * u, y - 0.3))
    t.append(r"\end{tikzpicture}")
    return "\n".join(t), str(int(q)), rows
nv, q0, _ = normal(744, 6)
pc0 = stuecke(744, 6)
P.append(r"""\label{ba}
\schritt{Brücke A}{Vom Rechteck zum Normalverfahren}{\niveau{2}}
{\large Im Lehrbuch und in der Klassenarbeit steht oft das schriftliche Normalverfahren. Es ist dieselbe Rechnung wie die Stück-Tabelle, nur kürzer geschrieben.}\par\medskip
\begin{erklaer}
\begin{minipage}[t]{0.5\linewidth}
\textbf{Stück-Tabelle}\par\medskip
""" + table([(str(i + 1) + ".", str(w), str(a), str(r)) for i, (w, a, r) in enumerate(pc0)], total=("124", "744", None)) + r"""
\end{minipage}\hfill
\begin{minipage}[t]{0.44\linewidth}
\textbf{Normalverfahren}\par\medskip
""" + nv + r"""
\end{minipage}\par\bigskip
\begin{tabular}{@{}>{\raggedright\arraybackslash}p{7.6cm}>{\raggedright\arraybackslash}p{7.6cm}@{}}
1.\,Stück: \hoe{6}\mal\brt{100} = 600 & $-$6 heißt: 6 \textbf{Hunderter} weg, also 600.\\
2.\,Stück: \hoe{6}\mal\brt{20} = 120 & $-$12 heißt: 12 \textbf{Zehner} weg, also 120.\\
3.\,Stück: \hoe{6}\mal\brt{4} = 24 & $-$24 heißt: 24 \textbf{Einer} weg.\\
\end{tabular}
\end{erklaer}
\begin{merke}\large Das Normalverfahren lässt die Nullen der Stücke weg. Darum gehört jede Ziffer im Ergebnis zu genau einer Stelle: erst die Hunderter, dann die Zehner, dann die Einer.\par Man rechnet immer von links nach rechts, Stelle für Stelle. Fehlt ein Stück, steht im Ergebnis eine 0.\end{merke}
\newpage
""")
TA = [(952, 7), (618, 6), (1464, 24), (836, 4)]
pg = [r"\label{bab}" + kopf("A", "Beide Wege nebeneinander", "Rechne jede Aufgabe mit der Stück-Tabelle und im Normalverfahren. Verbinde jedes Stück mit seiner Zeile im Normalverfahren.", "Brücke")]
for i, (A, m) in enumerate(TA):
    if i == 2: pg.append(r"\newpage")
    pg.append(r"\par\noindent\begin{minipage}{\linewidth}\aufg{%s)} \textbf{%d : %d}\par\smallskip Überschlag: %s\par\smallskip" % (ABC[i], A, m, B(1, 5.0)) + row(table([], blank_rows=3), r"Normalverfahren:\par\medskip " + kfeld(4.0, 7.5), "0.5") + r"\par\smallskip Probe: \hoe{%d}\mal%s = %s\end{minipage}\par\vspace{8mm}" % (m, B(3), B(4)))
    nvt, qq, rows = normal(A, m)
    sol("Brücke A", "bab", "%s) %d : %d" % (ABC[i], A, m), q_int(A, m) + "; Normalverfahren: " + ", ".join(("−" + t) if line else t for e, t, line in rows))
P += pg + [r"\newpage"]

# ================================================================ Brücke B: Rest als Bruch und Kommazahl
pg = [r"\label{bb}" + kopf("B", "Rest als Bruch und als Kommazahl", "In Klasse 6 schreibst du den Rest nicht mehr extra. Du teilst ihn weiter.", "Brücke")]
pg.append(r"""\begin{erklaer}
\begin{minipage}[c]{0.56\linewidth}
\fla{7} : \hoe{4} = 1 Rest \rst{3}.\par\medskip
\textbf{Als Bruch:} Der Rest 3 wird auch noch durch 4 geteilt: \enspace 3 : 4 = \(\tfrac{3}{4}\). Also 7 : 4 = 1\(\tfrac{3}{4}\).\par\medskip
\textbf{Als Kommazahl:} Ich tausche den Rest: 3 Einer = 30 Zehntel. \hoe{4}\mal\brt{7 Zehntel} = 28 Zehntel, übrig 2 Zehntel = 20 Hundertstel. \hoe{4}\mal\brt{5 Hundertstel} = 20 Hundertstel.\par Also 7 : 4 = \brt{1,75}.
\end{minipage}\hfill
\begin{minipage}[c]{0.4\linewidth}\centering
""" + rect([{"lab": "4", "h": 1}], [{"lab": "1", "w": 10, "cells": ["4"]}], rest={"w": 7.5, "lab": "3"}, W=5.0, H=2.0) + r"""
\end{minipage}
\end{erklaer}""")
TB = [(9, 4), (11, 4), (13, 5), (17, 8)]
cells = []
for i, (A, m) in enumerate(TB):
    Q, r = divmod(A, m); g = math.gcd(r, m)
    val = A * 1000 // m; dv = dez(val, 3)
    cells.append(mini(r"\aufg{%s)} \textbf{%d : %d}%s= %s Rest %s%sals Bruch: %s%sals Kommazahl: %s%sRechnung:\par%s" % (ABC[i], A, m, SP, B(1), B(1), SP, B(3), SP, B(4), SP, kfeld(2.0, 7.5))))
    sol("Brücke B", "bb", "%s) %d : %d" % (ABC[i], A, m), "%d Rest %d; %d\\(\\tfrac{%d}{%d}\\)%s; %s" % (Q, r, Q, r // g, m // g, (" = %d\\(\\tfrac{%d}{%d}\\)" % (Q, r, m)) if g > 1 else "", dv))
pg.append(zwei(cells, "6mm"))
P += pg + [r"\newpage"]

# ================================================================ Brücke C: Durch Kommazahlen teilen
pg = [r"\label{bc}" + kopf("C", "Durch Kommazahlen teilen", "Mit dem Rechteck siehst du, warum man das Komma verschieben darf.", "Brücke")]
r1 = rect([{"lab": "0,3", "h": 1}], [], rest={"w": 1, "lab": "7,5"}, W=3.6, H=0.9, minh=0.9, minw=3.2)
r2 = rect([{"lab": "3", "h": 1}], [], rest={"w": 1, "lab": "75"}, W=3.6, H=2.6, minw=3.2)
pg.append(r"""\begin{erklaer}
\begin{minipage}[c]{0.52\linewidth}
Rechne \fla{7,5} : \hoe{0,3}.\par
Durch 0,3 teilen ist schwer. Ich mache das Rechteck \textbf{10-mal so hoch}. Damit die Breite gleich bleibt, braucht es dann auch \textbf{10-mal so viel Fläche}.\par\medskip
7,5 : 0,3 = 75 : 3 = \brt{25}\par\medskip
Probe: \hoe{0,3}\mal\brt{25} = 7,5
\end{minipage}\hfill
\begin{minipage}[c]{0.44\linewidth}\centering
""" + r1 + r"""\par\smallskip {\small Höhe und Fläche \(\cdot\)10}\par\smallskip
""" + r2 + r"""
\end{minipage}
\end{erklaer}
\begin{merke}\large Verschiebe das Komma bei Höhe \textbf{und} Fläche um gleich viele Stellen nach rechts, bis die Höhe eine ganze Zahl ist. Die Breite bleibt gleich.\end{merke}""")
TC = [(75, 1, 3, 1), (48, 1, 6, 1), (126, 2, 3, 1), (36, 0, 12, 1), (91, 1, 13, 2), (252, 2, 6, 2)]   # (A, pA, m, pm): A/10^pA : m/10^pm
cells = []
for i, (A, pA, m, pm) in enumerate(TC):
    a_s, m_s = dez(A, pA), dez(m, pm)
    k = pm; A2 = A * 10 ** (k - pA) if k >= pA else None
    a2 = dez(A * 10 ** k, pA); m2 = str(m)
    from fractions import Fraction
    res = Fraction(A, 10 ** pA) / Fraction(m, 10 ** pm)
    rs = (str(res.numerator) if res.denominator == 1 else de(float(res)))
    cells.append(mini(r"\aufg{%s)} %s : %s\par\smallskip = %s : %s = %s%sProbe: %s\mal%s = %s" % (ABC[i], a_s, m_s, B(3), B(2), B(3), SP, m_s, B(3), a_s)))
    sol("Brücke C", "bc", "%s) %s : %s" % (ABC[i], a_s, m_s), "%s : %s = %s; Probe: %s\\mal%s = %s" % (a2, m2, rs, m_s, rs, a_s))
pg.append(r"\aufg{1}Verschiebe das Komma. Schreibe die neue Aufgabe auf.\par\medskip" + zwei(cells, "6mm"))
P += pg + [r"\newpage"]

# ================================================================ Training 5: Ausklammern + Brücke D
sec = "Training 5"
def ger_aus(mm, nn):
    k = math.gcd(mm, nn); a, b = mm // k, nn // k; T1 = cx(mm, "x")
    g = r"Höhe (gemeinsamer Faktor): %s%s%s : %s = %s \quad %d : %s = %s%s%s + %d = %s\mal(%s + %s)%sProbe: %s" % (B(1), SP, T1, B(1), B(2), nn, B(1), B(1), SP, T1, nn, B(1), B(2), B(1), SP, B(1, 5.6))
    lo = "Höhe %d; %s : %d = %s, %d : %d = %d; %d\\mal(%s + %d); Probe: %d\\mal%s + %d\\mal%d = %s + %d" % (k, T1, k, cx(a, "x"), nn, k, b, k, cx(a, "x"), b, k, cx(a, "x"), k, b, T1, nn)
    return g, lo
T5 = [(12, 18), (15, 35), (16, 24), (9, 21), (14, 49), (20, 8)]
pg = [r"\label{t5}" + kopf(5, "Ausklammern", "Finde die Höhe (größter gemeinsamer Faktor), teile beide Teile, schreibe das Produkt, mache die Probe.")]
cells = []
for i, (mm, nn) in enumerate(T5):
    g, lo = ger_aus(mm, nn); cells.append(mini(r"\aufg{%s)} \textbf{%s + %d}%s" % (ABC[i], cx(mm, "x"), nn, SP) + g)); sol(sec, "t5", "%s) %s + %d" % (ABC[i], cx(mm, "x"), nn), lo)
pg.append(zwei(cells, "7mm"))
P += pg + [r"\newpage"]
pg = [r"\label{bd}" + kopf("D", "Ausklammern mit Minus und Variablen", "Wie im Lehrbuch: Auch bei Minus und bei Variablen suchst du den größten gemeinsamen Faktor.", "Brücke")]
pg.append(r"""\begin{erklaer}
\textbf{Mit Minus:} \enspace 12x $-$ 18: Gemeinsamer Faktor 6. \enspace 12x : 6 = 2x, \enspace 18 : 6 = 3. \enspace Das Minus bleibt in der Klammer:\par
\hspace*{6mm}\textbf{12x $-$ 18 = 6\mal(2x $-$ 3)} \qquad Probe: 6\mal 2x $-$ 6\mal 3 = 12x $-$ 18\par\medskip
\textbf{Mit Variablen:} \enspace 6ab + 9a: In beiden Teilen steckt 3 und a. Höhe \hoe{3a}.\par
\hspace*{6mm}\textbf{6ab + 9a = 3a\mal(2b + 3)} \qquad Probe: 3a\mal 2b + 3a\mal 3 = 6ab + 9a
\end{erklaer}""")
TD = [("10x $-$ 15", "5\\mal(2x − 3)", "5"), ("8a + 12ab", "4a\\mal(2 + 3b)", "4a"), ("14y $-$ 21", "7\\mal(2y − 3)", "7"), ("6xy + 15x", "3x\\mal(2y + 5)", "3x"),
      ("9" + SQ + " $-$ 12x", "3x\\mal(3x − 4)", "3x"), ("20ab $-$ 30b", "10b\\mal(2a − 3)", "10b")]
SQ2 = r"\par\vspace{1.5mm}"
cells = []
for i, (t_, r_, h_) in enumerate(TD):
    cells.append(mini(r"\aufg{%s)} \textbf{%s}%sHöhe: %s%s%s = %s\mal(%s)%sProbe: %s" % (ABC[i], t_, SQ2, B(2), SQ2, t_, B(2), B(1, 2.6), SQ2, B(1, 5.6))))
    sol("Brücke D", "bd", "%s) %s" % (ABC[i], t_.replace("$-$", "−")), "Höhe %s; %s" % (h_, r_))
pg.append(r"\aufg{1}Klammere aus und mache die Probe.\par\medskip" + zwei(cells, "3mm") + r"\par\medskip")
pg.append(r"\aufg{2}\textbf{Fehler finden:} Tim schreibt 8x + 12 = 2\mal(4x + 6). Ist das falsch, richtig oder nicht ganz fertig? Begründe.\par Antwort: \linie")
sol("Brücke D", "bd", "2) Tim", "Richtig gerechnet (Probe 8x + 12), aber nicht ganz fertig: Der größte gemeinsame Faktor ist 4, also 4\\mal(2x + 3).")
P += pg + [r"\newpage"]

# ================================================================ Training 6: Terme teilen (2 Seiten)
sec = "Training 6"
def ger_pol(a, q, p, voll=True):
    D = poly(a, a * q + p, q * p); S = "x + %d" % q
    if voll:
        zz = [r"1.\,Stück: Breite %s \enspace Fläche: (%s)\mal%s = %s" % (B(2), S, B(2), B(5)),
              r"\hspace*{6mm}übrig: (%s) $-$ (%s) = %s" % (D, B(5), B(4)),
              r"2.\,Stück: Breite %s \enspace Fläche: (%s)\mal%s = %s \enspace übrig: %s" % (B(1), S, B(1), B(4), B(1)),
              r"Ergebnis: %s \qquad Probe: (%s)\mal(%s) = %s" % (B(4), S, B(4), B(1, 4.6))]
    else:
        zz = [kfeld(3.0), r"Ergebnis: %s \qquad Probe: \linie" % B(4)]
    lo = "Breite %s, Fläche %s, übrig %s; Breite %d, Fläche %s, übrig 0; Ergebnis %s + %d; Probe: (%s)\\mal(%s + %d) = %s" % (
        cx(a, "x"), poly(a, a * q, 0), poly(0, p, q * p), p, poly(0, p, q * p), cx(a, "x"), p, S, cx(a, "x"), p, D)
    return r"\textbf{(%s) : (%s)}" % (D, S) + SP + SP.join(zz), lo
T6 = [(1, 3, 4), (1, 5, 2), (2, 3, 1)]
pg = [r"\label{t6}" + kopf(6, "Terme teilen", "Wie bei Zahlen: Stück legen, Fläche ausrechnen, abziehen, nächstes Stück, Probe.")]
for i, (a, q, p) in enumerate(T6):
    g, lo = ger_pol(a, q, p); pg.append(r"\aufg{%s)} " % ABC[i] + g + r"\par\vspace{7mm}"); sol(sec, "t6", "1%s)" % ABC[i], lo)
P += pg + [r"\newpage"]
T6b = [(1, 4, 6), (3, 2, 5), (2, 6, 3)]
pg = [r"\label{t6b}" + kopf(6, "Terme teilen ohne Gerüst", "Schreibe die Stück-Zeilen selbst auf: Breite, Fläche, übrig.")]
for i, (a, q, p) in enumerate(T6b):
    g, lo = ger_pol(a, q, p, voll=False); pg.append(r"\aufg{%s)} " % ABC[i] + g + r"\par\vspace{6mm}"); sol(sec, "t6b", "2%s)" % ABC[i], lo)
P += pg + [r"\newpage"]

ORDER = ["Training 1", "Training 2", "Training 3", "Training 4", "Brücke A", "Brücke B", "Brücke C", "Training 5", "Brücke D", "Training 6"]
P.append(notizen())
P.append(loesungen([(k, L[k]) for k in ORDER], HEFT))
P.append(ende())
build(os.path.join(HERE, "Konzeptheft_1_Standard_Teilen_am_Rechteck.tex"), P)
SOLS = L
