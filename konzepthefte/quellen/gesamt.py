# Gesamtheft Extended: alle zehn Konzepte in einem Heft. Zuerst GESAMT=1 python3 extNN.py für alle zehn (macht gesamt.sh).
import pickle
from extlib import *
common.CFG.update(nr="0", key="krd")
T = [pickle.load(open("teil%d.pkl" % i, "rb")) for i in range(1, 11)]
FELD = [("Analysis", {1: (3, 4, 5, 6, 7), 2: (3, 4, 5), 4: (5, 6), 5: (4, 5, 6, 7), 6: (3, 4, 7), 7: (6,), 9: (3,), 10: (3, 4, 5, 6)}),
        ("Vektoren und Geometrie", {2: (6,), 6: (5,), 8: (5, 6), 9: (4, 5, 6, 7)}),
        ("Stochastik", {2: (7,), 3: (5, 6, 7), 4: (7,), 6: (6,), 7: (4, 5, 7), 8: (7,), 10: (7,)})]
alle = {(t["nr"], w[0]) for t in T for w in t["wege"] if w[1] == "Oberstufe"}
assert alle == {(k, e) for _, d in FELD for k, z in d.items() for e in z}, "Themenübersicht unvollständig"

bild = graph(-1, 4.2, -1, 6, [(lambda x: 4*x - x*x, K1), (lambda x: 1.3**x, K2)], W=9, H=6, fl=[(lambda x: 4*x - x*x, lambda x: 0, 1, 3)], lines=[(0.4, 4, 3.6, 4, K3)], pts=[(2, 4, "")])
P = [preamble(4, "Extended", "Gesamtheft"), RESTKARO + "\n",
     cover(4, "Extended", "Zehn Konzepte", "Gesamtheft bis zur Oberstufe: vom Teilen am Rechteck\\\\bis zu Integral, Vektor und Verteilung.", m(bild), "Analysis \\enspace·\\enspace Vektoren \\enspace·\\enspace Stochastik"),
     impressum("Extended", "Gesamtheft")]
P[0] = P[0].replace(r"\begin{document}", RESTKARO + r"\begin{document}"); del P[1]
P.append(r"""\thispagestyle{info}
\section*{\sffamily\color{navy}Für Lehrkräfte}
\textbf{Ziel.} Zehn Konzepte tragen den Mathematikunterricht von Klasse 5 bis zum Abitur. Dieses Heft zeigt jedes Konzept in sieben Etappen: vom Kern über die Mittelstufe bis zu den Themen der Oberstufe. Die Jugendlichen erkennen, dass Neues auf Bekanntem aufbaut.\par\smallskip
\textbf{Aufbau.} Jedes Konzept beginnt mit der Seite \enquote{Der Weg}. Dann folgen sieben Etappen mit Erklärung, Bild, Beispiel, geführter Aufgabe (\enquote{Jetzt du}) und drei Aufgaben zum Üben. Ein Selbstcheck schließt jedes Konzept ab. Alle Lösungen stehen am Ende des Hefts.\par\smallskip
\textbf{Zwei Wege durch das Heft.} Entweder ein Konzept von Etappe 1 bis 7 verfolgen oder zu einem Thema der Oberstufe die passenden Etappen aus mehreren Konzepten auswählen. Dafür gibt es die Themenübersicht auf Seite \pageref{themen}.\par\smallskip
\textbf{Einsatz.} Zum Auffrischen beim Übergang in die Oberstufe, als roter Faden neben dem Kurs, für Förder- und Vertiefungsstunden. Welche Etappe im Grund- oder Leistungskurs gebraucht wird, richtet sich nach dem eigenen Lehrplan.\par\smallskip
\textbf{Hilfsmittel.} Ein Taschenrechner ist nur bei Aufgaben mit gerundeten Ergebnissen (≈) nötig. Zeitbedarf: etwa 7 bis 10 Unterrichtsstunden je Konzept.\par\smallskip
\textbf{Einzelhefte.} Jedes Konzept gibt es auch als eigenes Heft. Die Inhalte sind gleich.
\par\bigskip{\renewcommand{\arraystretch}{1.35}\begin{tabular}{@{}r@{\quad}p{12.2cm}r@{}}\multicolumn{2}{@{}l}{\textbf{Inhalt}} & \textbf{Seite}\\
""" + "\n".join(r"%d & %s & \pageref{konz%d}\\" % (t["nr"], t["titel"], t["nr"]) for t in T) + r"""
& Themenübersicht Oberstufe & \pageref{themen}\\ & Lösungen & \pageref{loesungen}\\\end{tabular}}\newpage""")
W = {(t["nr"], w[0]): (w, t["titel"]) for t in T for w in t["wege"]}
def tab(name, d):
    z = [r"%s & %s, Etappe %d & \pageref{%s}\\" % (W[k, e][0][2], W[k, e][1], e, W[k, e][0][4]) for k, es in d.items() for e in es]
    return r"\subsection*{\sffamily\color{navy}%s}{\small\renewcommand{\arraystretch}{1.1}\begin{tabular}{@{}p{8.0cm}p{7.1cm}r@{}}\textbf{Thema} & \textbf{Konzept} & \textbf{Seite}\\\hline " % name + "\n".join(z) + r"\end{tabular}}"
P.append(r"\pagestyle{info}\section*{\sffamily\color{navy}Themenübersicht Oberstufe}\label{themen}" + "\n".join(tab(*f) for f in FELD) + r"\newpage\pagestyle{aufgabe}")
for t in T:
    w = t["seiten"][0].replace(r"\section*{\sffamily\color{navy}Der Weg: ein Konzept, sieben Etappen}",
        r"\label{konz%d}\pdfbookmark[0]{%d %s}{konz%d}\schritt{Konzept %d}{%s}{\niveau{4}}" % (t["nr"], t["nr"], t["titel"], t["nr"], t["nr"], t["titel"])).replace("dieses Hefts", "dieses Konzepts")
    assert "konz" in w
    P += [w] + t["seiten"][1:]
loes = []
for t in T:
    teil = loesungen(t["L"], "Extended", spalten=2)
    a = teil.index(r"{\fontsize"); kopf, rumpf = teil[:a], teil[a:]
    if t["nr"] == 1: loes.append(kopf)
    loes.append(r"\messen\ifdim\frei<60mm\relax\newpage\fi\par\bigskip{\sffamily\bfseries\Large\color{flaecheD}Konzept %d \enspace·\enspace %s\par}\nopagebreak" % (t["nr"], t["titel"]) + rumpf)
P.append("\n".join(loes))
P.append(rueckseite(type("H", (), dict(nr=0, N=4))).replace(r"\textbf{Die Reihe der Konzepthefte}", r"\textbf{Die zehn Konzepte in diesem Heft}"))
P.append(ende())
P = [q.replace("Konzeptheft 0 · Extended", "Konzepthefte · Extended Gesamtheft").replace(r"Mathematik\\Konzeptheft 0", r"Mathematik\\Hefte 1 bis 10").replace("Konzeptheft 0 Extended: Gesamtheft", "Konzepthefte 1 bis 10, Extended, Gesamtheft").replace("Konzeptheft 0", "Konzepthefte") for q in P]
base = "Konzepthefte_Extended_Gesamtheft"
build(os.path.join(HERE, base + ".tex"), P)
print(base)
