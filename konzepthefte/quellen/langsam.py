# "Langsam anfangen": Einstiegsseiten zur Vektorrechnung in kleinen Schritten, zuerst in der Ebene, dann im Raum.
# Genutzt von den Konzeptheften Extended (extlib.et(..., langsam=[...])) und den Grundkonzepten 79 bis 85 (hefte.py).
# seite(schluessel) -> (Titel, LaTeX-Rumpf, Lösung zu "Jetzt du")
from extlib import v, V, m, raum, pic

ROT, BLAU, GRUEN, ORA = "restD", "breiteD", "hoeheD", "flaecheD"
PF = "line width=1.6pt,-{Latex[length=3mm]}"
def gitter(x0, x1, y0, y1, body, u=0.7):
    t = [r"\begin{tikzpicture}[x=%.2fcm,y=%.2fcm,font=\sffamily]\draw[black!28,line width=0.4pt] (%d,%d) grid[xstep=1,ystep=1] (%d,%d);" % (u, u, x0, y0, x1, y1)]
    t.append(r"\draw[line width=0.9pt,-{Latex}] (%d,0)--(%.1f,0) node[right]{$x$};\draw[line width=0.9pt,-{Latex}] (0,%d)--(0,%.1f) node[above]{$y$};" % (x0, x1 + .5, y0, y1 + .5))
    t += [r"\node[below,font=\sffamily\footnotesize] at (%d,0) {%s};" % (i, str(i).replace("-", "$-$")) for i in range(x0, x1 + 1) if i]
    t += [r"\node[left,font=\sffamily\footnotesize] at (0,%d) {%s};" % (i, str(i).replace("-", "$-$")) for i in range(y0, y1 + 1) if i]
    return pic("".join(t) + body + r"\end{tikzpicture}")
def pfeil(a, b, farbe=BLAU, lab="", pos="above", extra=""): return r"\draw[%s,%s,%s] (%s)--node[%s,inner sep=2pt]{%s}(%s);" % (farbe, PF, extra, a, pos, lab, b)
def punkt(p, lab, pos="above right"): return r"\fill (%s) circle (0.09cm) node[%s]{%s};" % (p, pos, lab)
def treppe(x, y, dx, dy, a, b, pa="below", pb="right"):
    return (r"\draw[%s,line width=1.1pt,dashed] (%s,%s)--node[%s]{%s}++(%s,0) coordinate(tr);\draw[%s,line width=1.1pt,dashed] (tr)--node[%s]{%s}++(0,%s);" % (ORA, x, y, pa, a, dx, GRUEN, pb, b, dy))

def block(nr, titel, text, bild=None, lw=0.5):
    kopf = r"\nummer{%d}\enspace\textbf{\color{navy}%s}\par\smallskip " % (nr, titel)
    if bild is None: return r"\begin{erklaer}" + kopf + text + r"\end{erklaer}"
    return r"\begin{erklaer}\begin{minipage}[c]{%.2f\linewidth}\raggedright %s%s\end{minipage}\hfill\begin{minipage}[c]{%.2f\linewidth}\centering %s\end{minipage}\end{erklaer}" % (lw, kopf, text, 0.96 - lw, bild)
def merke(t): return r"\begin{merke}" + t + r"\end{merke}"
def du(t): return r"\begin{jetztdu}" + t + r"\end{jetztdu}"
L = r"\luecke[1cm]"
S = {}

# ---------------------------------------------------------------- 1 Vektor in der Ebene
S["weg"] = ("Ein Vektor ist ein Weg",
  block(1, "Von A nach B gehen", r"Du startest in $A(1|1)$ und willst nach $B(5|3)$.\par Du gehst \textcolor{%s}{4 nach rechts} und \textcolor{%s}{2 nach oben}.\par Diesen Weg schreibt man untereinander:\par\smallskip {\centering$\overrightarrow{AB}=%s$\quad\begin{tabular}{@{}l@{}}rechts\\hoch\end{tabular}\par}" % (ORA, GRUEN, v(4, 2)),
        gitter(0, 6, 0, 4, treppe(1, 1, 4, 2, "4", "2") + pfeil("1,1", "5,3") + punkt("1,1", "$A$", "above left") + punkt("5,3", "$B$", "above"), 0.75))
  + block(2, "Rückwärts heißt Minus", r"Nach links: Die obere Zahl ist negativ. Nach unten: Die untere Zahl ist negativ.\par $%s$ heißt: 3 nach links und 1 nach oben." % v(-3, 1))
  + block(3, "Den Weg ausrechnen", r"Du brauchst kein Bild. Rechne in jeder Zeile \textbf{Ziel minus Start}:\enspace $\overrightarrow{AB}=%s=%s$" % (v("5-1", "3-1"), v(4, 2)))
  + block(4, "Punkt und Vektor sind nicht dasselbe", r"$(4|2)$ ist ein \textbf{Ort}. Dort kannst du stehen.\par $%s$ ist ein \textbf{Weg}. Du kannst ihn von jedem Ort aus gehen. Alle Pfeile im Bild sind derselbe Vektor $%s$." % (v(4, 2), v(2, 1)),
          gitter(0, 6, 0, 3, pfeil("0,0", "2,1") + pfeil("1,2", "3,3") + pfeil("4,1", "6,2"), 0.65), 0.52)
  + du(r"Gehe von $P(2|5)$ nach $Q(6|2)$. \enspace Oben: $6-2=$ %s \quad Unten: $2-5=$ %s \par\medskip Das heißt: %s nach rechts und %s nach unten." % (L, L, L, L)),
  "4 und −3; 4 nach rechts und 3 nach unten")

# ---------------------------------------------------------------- 2 In den Raum
def r3(body, L_=(4, 5, 4), u=0.8, **k): return raum(L=L_, u=u, **k)
S["raum"] = ("Vom Blatt in den Raum",
  block(1, "Schau in eine Zimmerecke", r"Unten in der Ecke ist der Nullpunkt. Drei Kanten laufen von dort weg:\par die \textbf{x-Achse} nach vorn (zu dir),\par die \textbf{y-Achse} nach rechts,\par die \textbf{z-Achse} nach oben.\par Auf dem Papier ist die x-Achse schräg. In Wirklichkeit stehen alle drei senkrecht aufeinander.",
        raum(n=4, u=0.68, L=(4, 4, 3)), 0.6)
  + block(2, "Den Punkt P(2|4|3) finden", r"Starte immer im Nullpunkt.\par \textcolor{%s}{2 nach vorn}, dann \textcolor{%s}{4 nach rechts}, dann \textcolor{%s}{3 nach oben}.\par\smallskip Die dritte Zahl ist also die \textbf{Höhe} über dem Boden." % (ORA, BLAU, GRUEN),
          raum(pts=[(2, 4, 3, "$P$", "right")], n=4, u=0.7, L=(4, 5, 4)).replace(r"\end{tikzpicture}", "".join(r"\draw[%s,line width=1.6pt] (%.3f,%.3f)--(%.3f,%.3f);" % (f, *[c * 0.7 for c in (a[1] - .5 * a[0], a[2] - .35 * a[0], b[1] - .5 * b[0], b[2] - .35 * b[0])]) for f, a, b in ((ORA, (0, 0, 0), (2, 0, 0)), (BLAU, (2, 0, 0), (2, 4, 0)), (GRUEN, (2, 4, 0), (2, 4, 3)))) + r"\end{tikzpicture}"), 0.5)
  + block(3, "Rechnen wie vorher, nur mit drei Zeilen", r"Weg von $A(1|2|3)$ nach $B(4|1|5)$: \enspace $\overrightarrow{AB}=%s=%s$\par\smallskip Das heißt: 3 nach vorn, 1 nach links, 2 nach oben." % (v("4-1", "1-2", "5-3"), v(3, -1, 2)))
  + merke(r"Zeile 1: vorn und hinten. \enspace Zeile 2: rechts und links. \enspace Zeile 3: oben und unten.")
  + du(r"a) Wie hoch über dem Boden liegt $(5|1|2)$? %s \par b) Weg von $C(2|0|1)$ nach $D(3|4|1)$: \enspace $%s$" % (L, v(r"\ \ \ ", r"\ \ \ ", r"\ \ \ "))),
  "a) 2; b) " + V(1, 4, 0))

# ---------------------------------------------------------------- 3 Rechnen mit Wegen
S["rechnen"] = ("Wege hintereinander gehen",
  block(1, "Zwei Wege: addieren", r"Erst $\vec a=%s$, dann $\vec b=%s$.\par Zusammen: 4 nach rechts, 4 nach oben.\par\smallskip $%s+%s=%s$\par\smallskip Oben plus oben, unten plus unten." % (v(3, 1), v(1, 3), v(3, 1), v(1, 3), v(4, 4)),
        gitter(0, 5, 0, 5, pfeil("0,0", "3,1", BLAU, r"$\vec a$", "above,pos=0.72") + pfeil("3,1", "4,4", GRUEN, r"$\vec b$", "right") + pfeil("0,0", "4,4", ROT, r"$\vec a+\vec b$", "above left", "dashed"), 0.75))
  + block(2, "Einen Weg mehrmals gehen: malnehmen", r"$3\cdot%s=%s$. \enspace Du gehst den Weg dreimal hintereinander. Der Pfeil wird dreimal so lang, die Richtung bleibt.\par\smallskip $-1\cdot%s=%s$. \enspace Das ist der Rückweg." % (v(2, 1), v(6, 3), v(2, 1), v(-2, -1)))
  + block(3, "Den halben Weg gehen: der Mittelpunkt", r"$A(1|2)$, $B(5|4)$. Der ganze Weg ist $%s$, der halbe Weg ist $%s$.\par\smallskip Von $A$ aus: $1+2=3$ und $2+1=3$. Der Mittelpunkt ist $M(3|3)$." % (v(4, 2), v(2, 1)),
          gitter(0, 6, 0, 5, pfeil("1,2", "5,4", BLAU) + punkt("1,2", "$A$", "below") + punkt("3,3", "$M$", "above") + punkt("5,4", "$B$", "above"), 0.62), 0.56)
  + du(r"a) $%s+%s=%s$ \qquad b) $2\cdot%s=%s$" % (v(2, 5, 1), v(3, -1, 4), v(r"\ \ \ ", r"\ \ \ ", r"\ \ \ "), v(4, 0, -3), v(r"\ \ \ ", r"\ \ \ ", r"\ \ \ "))),
  "a) " + V(5, 4, 5) + "; b) " + V(8, 0, -6))

# ---------------------------------------------------------------- 4 Länge
S["laenge"] = ("Wie lang ist ein Vektor?",
  block(1, "In der Ebene: Pythagoras", r"Der Weg $%s$ geht 3 nach rechts und 4 nach oben. Der Pfeil ist die \textbf{längste Seite} in einem rechtwinkligen Dreieck.\par\smallskip $3^2+4^2=9+16=25$\par $\sqrt{25}=5$. Der Pfeil ist 5 lang." % v(3, 4),
        gitter(0, 5, 0, 4, treppe(0, 0, 3, 4, "3", "4") + pfeil("0,0", "3,4", BLAU, "5", "above left"), 0.75))
  + block(2, "Im Raum: zweimal Pythagoras", r"Der Weg $%s$ geht 2 nach vorn, 3 nach rechts, 6 nach oben.\par\smallskip \textbf{Auf dem Boden:} $2^2+3^2=13$, der Weg auf dem Boden ist $\sqrt{13}$ lang.\par \textbf{Dann nach oben:} Das zweite Dreieck steht aufrecht. $\left(\sqrt{13}\right)^2+6^2=13+36=49$\par\smallskip $\sqrt{49}=7$. Der Pfeil ist 7 lang." % v(2, 3, 6),
          raum(n=3, u=0.62, L=(3, 4, 6)).replace(r"\end{tikzpicture}", r"\draw[%s,line width=1.3pt,dashed] (0,0)--node[pos=0.8,left,inner sep=4pt]{2}(-0.62,-0.434)--node[below]{3}(1.24,-0.434);\draw[%s,line width=1.5pt] (0,0)--node[pos=0.55,below,inner sep=2pt,fill=white]{\footnotesize$\sqrt{13}$}(1.24,-0.434);\draw[%s,line width=1.5pt,dashed] (1.24,-0.434)--node[right]{6}(1.24,3.286);\draw[%s,%s] (0,0)--node[above left,inner sep=2pt]{7}(1.24,3.286);\end{tikzpicture}" % (ORA, ORA, GRUEN, BLAU, PF)), 0.58)
  + merke(r"Alle Zahlen quadrieren, addieren, Wurzel ziehen. Minuszeichen verschwinden dabei, denn $(-3)^2=9$.\par Man schreibt $|\vec a|$ und liest: Länge von $\vec a$.")
  + du(r"Wie lang ist $%s$? \enspace Quadrate: $4+1+$ %s $=$ %s \quad Wurzel: %s" % (v(2, -1, 2), L, L, L)),
  r"$4+1+4=9$; $\sqrt9=3$")

# ---------------------------------------------------------------- 5 Skalarprodukt
S["skalar"] = ("Rechter Winkel oder nicht?",
  block(1, "Eine Rechnung mit zwei Vektoren", r"Nimm Zeile mal Zeile und addiere:\par\smallskip $%s\cdot%s=3\cdot 1+2\cdot 4=3+8=11$\par\smallskip Heraus kommt eine \textbf{Zahl}, kein Vektor. Diese Rechnung heißt \textbf{Skalarprodukt}." % (v(3, 2), v(1, 4)))
  + block(2, "Kommt 0 heraus, ist der Winkel 90°", r"$\vec a=%s$ und $\vec b=%s$ stehen senkrecht aufeinander.\par\smallskip $3\cdot(-1)+1\cdot 3=-3+3=0$\par\smallskip Das Bild zeigt es: Der eine Pfeil ist der andere, um eine Viertelumdrehung gedreht." % (v(3, 1), v(-1, 3)),
        gitter(-2, 4, 0, 4, pfeil("0,0", "3,1", BLAU, r"$\vec a$", "above,pos=0.75") + pfeil("0,0", "-1,3", ROT, r"$\vec b$", "left") + r"\draw[line width=0.8pt] (0.38,0.127)--(0.253,0.507)--(-0.127,0.38);", 0.72))
  + block(3, "Das Vorzeichen verrät den Winkel", r"{\centering\begin{tikzpicture}[font=\sffamily,x=0.85cm,y=0.85cm]\foreach \x/\w/\t in {0/40/{spitzer Winkel: Zahl größer als 0},5.6/90/{rechter Winkel: genau 0},11.6/130/{stumpfer Winkel: Zahl kleiner als 0}} {\draw[breiteD,line width=1.5pt,-{Latex}] (\x,0)--++(2,0);\draw[restD,line width=1.5pt,-{Latex}] (\x,0)--++(\w:1.8);\draw (\x+0.6,0) arc (0:\w:0.6);\node[font=\sffamily\small] at (\x+0.8,-0.5) {\t};}\end{tikzpicture}\par}")
  + block(4, "Im Raum genauso, nur mit drei Zeilen", r"$%s\cdot%s=1\cdot 2+2\cdot 1+2\cdot(-2)=2+2-4=0$. \enspace Also senkrecht." % (v(1, 2, 2), v(2, 1, -2)))
  + du(r"$%s\cdot%s=2\cdot 1+$ \luecke[1.2cm] $+$ \luecke[1.2cm] $=$ %s \qquad Senkrecht? \luecke[1.4cm]" % (v(2, -1, 3), v(1, 5, 1), L)),
  "2 + (−5) + 3 = 0; ja, senkrecht")

# ---------------------------------------------------------------- 6 Gerade
S["gerade"] = ("Eine Gerade ist ein Spaziergang",
  block(1, "Starten und immer denselben Schritt gehen", r"Start: $P(1|1)$. \enspace Schritt: $\vec u=%s$\par\smallskip {\renewcommand{\arraystretch}{1.05}\begin{tabular}{|l|l|}\hline 0 Schritte & $(1|1)$\\\hline 1 Schritt & $(3|2)$\\\hline 2 Schritte & $(5|3)$\\\hline halber Schritt & $(2|1,5)$\\\hline 1 Schritt zurück & $(-1|0)$\\\hline\end{tabular}}" % v(2, 1),
        gitter(-2, 6, -1, 4, r"\draw[black!55,line width=0.8pt] (-2,-0.5)--(6,3.5);" + pfeil("1,1", "3,2", BLAU, r"$\vec u$", "above") + pfeil("3,2", "5,3", BLAU, r"$\vec u$", "above") + "".join(punkt(p, "") for p in ("1,1", "3,2", "5,3", "2,1.5", "-1,0")) + r"\node[below right] at (1,1) {$P$};", 0.72), 0.42)
  + block(2, "Kurz aufschreiben", r"Die Anzahl der Schritte heißt $r$. Dann steht der ganze Spaziergang in einer Zeile:\par\smallskip {\centering$g:\ \vec x=%s+r\cdot%s$\par}\smallskip $\vec x$ ist der Ort, an dem du ankommst. Der Start heißt \textbf{Stützvektor}, der Schritt heißt \textbf{Richtungsvektor}." % (v(1, 1), v(2, 1)))
  + block(3, "Liegt der Punkt (9|5) auf dem Weg?", r"Obere Zeile: $1+2r=9$, also $r=4$. \enspace Untere Zeile: $1+4\cdot 1=5$. Passt!\par Und $(9|6)$? Die obere Zeile braucht wieder 4 Schritte. Unten kommt dann aber 5 heraus, nicht 6. Der Punkt liegt \textbf{nicht} auf der Geraden.")
  + merke(r"Im Raum gibt es drei Zeilen. Es muss für \textbf{alle} Zeilen dasselbe $r$ passen.")
  + du(r"$g$: $\vec x=%s+r\cdot%s$. \enspace a) Wo bist du nach 2 Schritten? $($ %s $|$ %s $|$ %s $)$ \par b) Wie viele Schritte sind es bis $(4|3|10)$? $r=$ %s" % (v(1, 0, 4), v(1, 1, 2), L, L, L, L)),
  "a) $(3|2|8)$; b) $r=3$")

# ---------------------------------------------------------------- 7 Lage von Geraden
S["lage"] = ("Zwei Spaziergänge: Trefft ihr euch?",
  block(1, "Zwei Personen, zwei Buchstaben", r"Du gehst $r$ Schritte, die andere Person geht $s$ Schritte. Ihr dürft verschieden viele Schritte brauchen. Darum brauchst du \textbf{zwei} Buchstaben.\par\smallskip $g$: $\vec x=%s+r%s$ \quad $h$: $\vec x=%s+s%s$" % (v(0, 1), v(1, 1), v(6, 1), v(-2, 1)),
        gitter(0, 6, 0, 5, r"\draw[breiteD,line width=0.8pt] (0,1)--(4,5);\draw[restD,line width=0.8pt] (6,1)--(0,4);" + pfeil("0,1", "1,2", BLAU) + pfeil("6,1", "4,2", ROT) + punkt("2,3", "$S$", "above") + r"\node[breiteD,right] at (3.8,4.6) {$g$};\node[restD,above] at (5.3,1.4) {$h$};", 0.72), 0.52)
  + block(2, "Derselbe Ort: gleichsetzen", r"Am Treffpunkt muss jede Zeile gleich sein:\par oben: $0+r=6-2s$ \qquad unten: $1+r=1+s$\par\smallskip Aus der unteren Zeile: $r=s$. Oben eingesetzt: $s=6-2s$, also $s=2$ und $r=2$.\par Treffpunkt: $0+2=2$ und $1+2=3$, also $S(2|3)$.")
  + block(3, "Im Raum kann man sich verpassen", r"Halte zwei Stifte schräg übereinander, ohne dass sie sich berühren. Sie sind nicht parallel und treffen sich trotzdem nicht. Das heißt \textbf{windschief}. Auf einem Blatt Papier gibt es das nicht.",
          r"\begin{tikzpicture}[font=\sffamily\small]\draw[fill=stueckA,draw=black!50] (0,0)--(4,0)--(5,1.2)--(1,1.2)--cycle;\draw[restD,line width=2pt] (0.7,0.2)--(4.3,1);\draw[breiteD,line width=2pt] (1.2,2.6)--(4.2,1.7);\draw[dashed] (2.6,2.18)--(2.6,0.62);\node[right] at (4.2,1.8) {oben};\node[right] at (4.6,0.6) {unten};\end{tikzpicture}", 0.56)
  + merke(r"Im Raum bestimmst du $r$ und $s$ aus zwei Zeilen. Die \textbf{dritte Zeile} ist die Probe: Stimmt sie, trefft ihr euch. Stimmt sie nicht, geht ihr aneinander vorbei.")
  + du(r"Zwei Zeilen ergeben $r=1$ und $s=2$. Die dritte Zeile heißt $3+r=2+s$.\par Links: %s \enspace Rechts: %s \par\medskip Treffen sich die Geraden? \luecke[1.6cm]" % (L, L)),
  "links 4, rechts 4; ja, sie schneiden sich")

# ---------------------------------------------------------------- 8 Ebene
S["ebene"] = ("Eine Ebene ist wie eine Tischplatte",
  block(1, "Zwei Richtungen spannen eine Fläche auf", r"Bei einer Geraden gibt es eine Richtung. Bei einer Ebene gibt es zwei. Vom Start aus gehst du $r$ Schritte in Richtung $\vec u$ und $s$ Schritte in Richtung $\vec v$. So erreichst du jeden Punkt der Tischplatte.\par\smallskip Im Bild: $\vec x=\vec p+2\cdot\vec u+1\cdot\vec v$",
        r"\begin{tikzpicture}[font=\sffamily,x={(1.35cm,0.12cm)},y={(0.55cm,0.75cm)}]\fill[stueckA] (-0.3,-0.3)--(3.4,-0.3)--(3.4,2.4)--(-0.3,2.4)--cycle;\foreach \i in {0,...,3} \draw[black!45] (\i,0)--(\i,2);\foreach \i in {0,1,2} \draw[black!45] (0,\i)--(3,\i);\draw[breiteD,line width=1.6pt,-{Latex}] (0,0)--node[below]{$\vec u$}(1,0);\draw[breiteD,line width=1.6pt,-{Latex}] (1,0)--node[below]{$\vec u$}(2,0);\draw[hoeheD,line width=1.6pt,-{Latex}] (2,0)--node[right]{$\vec v$}(2,1);\fill (0,0) circle (0.08cm) node[left]{$P$};\fill (2,1) circle (0.08cm) node[above]{$X$};\end{tikzpicture}", 0.52)
  + block(2, "Das Tischbein: der Normalenvektor", r"Ein Tischbein steht senkrecht auf der Platte, egal in welche Richtung du auf der Platte schaust. Dieser senkrechte Vektor heißt \textbf{Normalenvektor} $\vec n$. Er sagt, wie die Ebene im Raum gekippt ist.",
          r"\begin{tikzpicture}[font=\sffamily]\draw[fill=stueckA,draw=breiteD,line width=1pt] (0,0)--(3.8,0)--(5,1.2)--(1.2,1.2)--cycle;\draw[hoeheD,line width=1.6pt,-{Latex}] (2.4,0.6)--(2.4,2.2) node[right]{$\vec n$};\draw (2.4,0.85)--(2.65,0.85)--(2.65,0.6);\end{tikzpicture}", 0.58)
  + block(3, "Daraus wird eine kurze Gleichung", r"Die Zahlen von $\vec n=%s$ schreibst du vor $x$, $y$ und $z$: \enspace $1x+2y+1z=d$\par Welche Zahl ist $d$? Setze einen Punkt der Ebene ein, zum Beispiel $P(1|0|2)$: \enspace $1+0+2=3$\par\smallskip Fertig: $E$: $x+2y+z=3$" % v(1, 2, 1))
  + merke(r"Ein Punkt liegt in der Ebene, wenn beim Einsetzen genau die rechte Zahl herauskommt.")
  + du(r"$E$: $x+2y+z=3$. \enspace a) Setze $(0|1|1)$ ein: %s \enspace Liegt der Punkt in $E$? \luecke[1.4cm] \par\medskip b) Setze $(2|1|0)$ ein: %s \enspace Liegt der Punkt in $E$? \luecke[1.4cm]" % (L, L)),
  "a) 3, ja; b) 4, nein")

# ---------------------------------------------------------------- 9 Normalenvektor
S["normale"] = ("Den Normalenvektor finden",
  block(1, "Was gesucht ist", r"Gegeben sind $\vec u=%s$ und $\vec v=%s$. Gesucht ist ein Vektor $\vec n$, der auf \textbf{beiden} senkrecht steht. Dafür gibt es ein festes Rechenschema, das \textbf{Kreuzprodukt}." % (v(1, 2, 0), v(0, 1, 1)))
  + block(2, "Das Schema", r"Schreibe beide Vektoren zweimal untereinander.\par Streiche die oberste und die unterste Zeile.\par Rechne dreimal über Kreuz: \textcolor{%s}{schräg nach unten} minus \textcolor{%s}{schräg nach oben}.\par\smallskip $2\cdot 1-0\cdot 1=2$\par $0\cdot 0-1\cdot 1=-1$\par $1\cdot 1-2\cdot 0=1$\par\smallskip Also $\vec n=%s$." % (BLAU, ROT, v(2, -1, 1)),
          r"\begin{tikzpicture}[font=\sffamily\large,x=2.4cm,y=0.95cm]\foreach \a/\b [count=\i] in {1/0,2/1,0/1,1/0,2/1,0/1} {\node (a\i) at (0,-\i) {\a};\node (b\i) at (1,-\i) {\b};}\node at (0,-0.1) {$\vec u$};\node at (1,-0.1) {$\vec v$};\foreach \i in {1,6} \draw[black!60,line width=1pt] (-0.25,-\i)--(1.25,-\i);\foreach \i/\j in {2/3,3/4,4/5} {\draw[breiteD,line width=1.3pt] (a\i)--(b\j);\draw[restD,line width=1.3pt,dashed] (a\j)--(b\i);}\foreach \y/\w in {2.5/2,3.5/$-1$,4.5/1} \node[right] at (1.35,-\y) {\w};\end{tikzpicture}", 0.55)
  + block(3, "Immer prüfen: senkrecht heißt Skalarprodukt 0", r"Zeile mal Zeile, dann addieren:\par $\vec n\cdot\vec u=2\cdot 1+(-1)\cdot 2+1\cdot 0=0$ \checkmark \qquad $\vec n\cdot\vec v=2\cdot 0+(-1)\cdot 1+1\cdot 1=0$ \checkmark")
  + merke(r"Haben alle drei Zahlen einen gemeinsamen Teiler, darfst du durch ihn teilen: Aus 18, 12, 6 wird 3, 2, 1. Der Vektor wird kürzer, die Richtung bleibt.")
  + du(r"$\vec u=%s$, $\vec v=%s$. \enspace Zeile 1: $0\cdot 3-2\cdot 1=$ %s \par\medskip Zeile 2: $2\cdot 0-1\cdot 3=$ %s \qquad Zeile 3: $1\cdot 1-0\cdot 0=$ %s \qquad Mache die Probe." % (v(1, 0, 2), v(0, 1, 3), L, L, L)),
  "−2, −3 und 1; Probe: $-2+0+2=0$ und $0-3+3=0$")

# ---------------------------------------------------------------- 10 Abstand
S["abstand"] = ("Der kürzeste Weg zur Ebene",
  block(1, "Der einfache Fall: der Boden", r"Eine Lampe hängt in $L(4|2|3)$. Wie weit ist es bis zum Boden? Du misst gerade nach unten: 3. Schräg wäre jeder Weg länger.\par\smallskip Der kürzeste Weg steht immer \textbf{senkrecht} auf der Ebene.",
        r"\begin{tikzpicture}[font=\sffamily]\draw[fill=stueckA,draw=black!50] (0,0)--(4,0)--(5.2,1.3)--(1.2,1.3)--cycle;\fill (2.6,3.1) circle (0.09) node[right]{$L$};\draw[hoeheD,line width=1.6pt] (2.6,3.1)--node[right]{3}(2.6,0.65);\draw[restD,dashed,line width=1pt] (2.6,3.1)--node[left]{länger}(1.2,0.5);\draw (2.6,0.9)--(2.85,0.9)--(2.85,0.65);\end{tikzpicture}", 0.56)
  + block(2, "Die Ebene ist gekippt: Wie viel ist es zu viel?", r"$E$: $x+2y+2z=9$ und $P(4|3|4)$. Setze $P$ ein: \enspace $4+6+8=18$\par Richtig wäre 9. Es sind also \textbf{9 zu viel}.")
  + block(3, "Schritte zur Ebene gehen", r"Der Schritt $\vec n=%s$ zeigt senkrecht zur Ebene. Er ist $\sqrt{1+4+4}=3$ lang.\par Gehst du einen solchen Schritt zurück, wird die Summe um $1\cdot 1+2\cdot 2+2\cdot 2=9$ kleiner.\par\smallskip 9 sind zu viel, also reicht \textbf{ein} Schritt. Er ist 3 lang. Der Abstand ist 3.\par Du landest bei $F(4-1|3-2|4-2)$, also $F(3|1|2)$. Probe: $3+2+4=9$ \checkmark" % v(1, 2, 2))
  + merke(r"Das macht auch die Formel: \enspace $\text{Abstand}=\dfrac{\text{zu viel (ohne Vorzeichen)}}{\text{Länge von }\vec n}=\dfrac93=3$")
  + block(4, "Winkel zwischen zwei Ebenen", r"Klappe ein Buch auf. Kippst du eine Seite, kippt ihr Tischbein genauso weit mit. Darum misst man den Winkel zwischen den beiden \textbf{Normalenvektoren}.")
  + du(r"$E$: $2x+y+2z=3$ und $P(4|1|3)$. \enspace Einsetzen: %s \enspace zu viel: %s \par\medskip Länge von $\vec n$: %s \enspace Abstand: %s : %s = %s" % (L, L, L, L, L, L)),
  "15; 12; 3; 12 : 3 = 4")

# ---------------------------------------------------------------- 11 Gauß
S["gauss"] = ("Erst eine Treppe, dann von unten lesen",
  block(1, "Das Ziel: eine Treppe", r"Dieses System ist schon fast gelöst. In jeder Zeile kommt eine Unbekannte weniger vor.\par\smallskip {\centering$\begin{array}{rrrl}x&+y&+z&=6\\&y&+2z&=8\\&&2z&=6\end{array}$\par}\smallskip Lies von \textbf{unten} nach oben:\par $2z=6$, also $z=3$.\par $y+2\cdot 3=8$, also $y=2$.\par $x+2+3=6$, also $x=1$.",
        r"\begin{tikzpicture}[font=\sffamily,x=0.9cm,y=0.9cm]\draw[fill=stueckA] (0,0)--(0,3)--(3,3)--(3,2)--(3,0)--(2,0)--(2,1)--(1,1)--(1,2)--(0,2)--cycle;\foreach \x/\y/\t in {0.5/2.5/x,1.5/2.5/y,2.5/2.5/z,1.5/1.5/y,2.5/1.5/z,2.5/0.5/z} \node at (\x,\y) {$\t$};\draw[restD,line width=1.5pt,-{Latex}] (3.6,0.2)--(3.6,2.8);\node[restD,rotate=90] at (4,1.5) {lesen};\end{tikzpicture}", 0.6)
  + block(2, "Wie entsteht die Treppe?", r"Du ziehst Zeilen so voneinander ab, dass eine Unbekannte verschwindet:\par\smallskip I: $x+y+z=6$ \qquad II: $x+2y+3z=14$\par II $-$ I: \enspace $x-x=0$, \enspace $2y-y=y$, \enspace $3z-z=2z$, \enspace $14-6=8$ \qquad Neue Zeile: $y+2z=8$\par\smallskip Steht vor dem $x$ eine 2, ziehst du die erste Zeile \textbf{zweimal} ab.")
  + block(3, "Kurz schreiben: die Matrix", r"Die Buchstaben stehen immer in derselben Reihenfolge. Darum lässt man sie weg und schreibt nur die Zahlen. Fehlt eine Unbekannte, steht dort eine 0.\par\smallskip {\centering$\left(\begin{array}{rrr|r}1&1&1&6\\0&1&2&8\\0&0&2&6\end{array}\right)$\par}")
  + du(r"Lies von unten: \enspace $x+y+z=9$, \enspace $y-z=1$, \enspace $3z=6$ \par\medskip $z=$ %s \qquad $y=$ %s \qquad $x=$ %s" % (L, L, L)),
  "$z=2$, $y=3$, $x=4$")

PRUEF = ["(6-2,2-5)==(4,-3)", "M(4,1,5)-M(1,2,3)==M(3,-1,2)", "M(3,4,1)-M(2,0,1)==M(1,4,0)", "M(2,5,1)+M(3,-1,4)==M(5,4,5)", "M(2,3,6).norm()==7", "M(2,-1,2).norm()==3",
         "M(1,2,2).dot(M(2,1,-2))==0", "M(2,-1,3).dot(M(1,5,1))==0", "M(1,0,4)+2*M(1,1,2)==M(3,2,8)", "M(1,0,4)+3*M(1,1,2)==M(4,3,10)", "M(1,2,0).cross(M(0,1,1))==M(2,-1,1)",
         "M(1,0,2).cross(M(0,1,3))==M(-2,-3,1)", "0+2+1==3", "2+2+0==4", "4+6+8-9==9", "M(1,2,2).norm()==3", "M(4,3,4)-M(1,2,2)==M(3,1,2)", "8+1+6-3==12", "M(2,1,2).norm()==3", "solve([x+y+z-6,y+2*z-8,2*z-6],[x,y,z])=={x:1,y:2,z:3}",
         "solve([x+y+z-9,y-z-1,3*z-6],[x,y,z])=={x:4,y:3,z:2}", "solve([r-6+2*s,r-s],[r,s])=={r:2,s:2}"]


def seite(k):
    t, rumpf, l = S[k]
    return m(t), m(rumpf), m(l)
