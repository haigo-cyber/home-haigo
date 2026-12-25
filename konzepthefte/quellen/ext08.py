# Konzeptheft 8 Extended: Waage
from extlib import *
H = Ext(8, "kwa", "Waage", "Auf beiden Seiten dasselbe tun:\\\\von der Box bis zum Gauß-Verfahren.",
        waage(["x", "x", "3"], ["11"], W=11),
        "Gleichungen \\enspace·\\enspace Gleichungssysteme \\enspace·\\enspace Gauß \\enspace·\\enspace Geraden \\enspace·\\enspace Erwartungswert",
        "Die Jugendlichen erkennen das Gleichgewicht als roten Faden: Was auf beiden Seiten gleich geschieht, ändert die Lösung nicht. Damit lösen sie lineare und quadratische Gleichungen, Gleichungssysteme bis zum Gauß-Verfahren, Exponentialgleichungen und Schnittprobleme im Raum. Am Ende wird der Erwartungswert zum Punkt, an dem eine Verteilung im Gleichgewicht ist.",
        r"Eine Gleichung ist eine Waage im Gleichgewicht. Du darfst alles tun, was \textbf{auf beiden Seiten} dasselbe ist und sich \textbf{rückgängig machen} lässt. Bei jeder Etappe lohnt sich die Frage: Bleibt das Gleichgewicht erhalten?")
H.et("Die Box auf der Waage", "G", "Nimm auf beiden Seiten gleich viel weg, bis die Box allein steht.",
     r"Zwei Boxen und 3 Gewichte wiegen so viel wie 11.\par Nimm links und rechts 3 weg: Zwei Boxen wiegen 8.\par Halbiere beide Seiten: Eine Box wiegt 4.\par Probe: $4+4+3=11$",
     waage(["x", "x", "3"], ["11"], W=7),
     r"Kurz geschrieben: $2x+3=11$ \enspace | $-3$ \qquad $2x=8$ \enspace | $:2$ \qquad $x=4$",
     (r"$3x+5=20$ \enspace | \luecke[1.2cm] \qquad $3x=$ \luecke[1cm] \enspace | \luecke[1.2cm] \qquad $x=$ \luecke[1cm] \par\medskip Probe: $3\cdot$ \luecke[1cm] $+5=20$", "− 5; 15; : 3; $x=5$; Probe 3 · 5 + 5 = 20"),
     [(r"Löse und schreibe jeden Schritt hinter einen Strich. \enspace a) $4x+7=31$ \enspace b) $9+2x=10$ \enspace c) $x+x+x=2,4$", "a) 6; b) 0,5; c) 0,8", 4),
      (r"Zeichne eine Waage zu $2x+1=x+6$. Was darfst du auf beiden Seiten wegnehmen?", "auf beiden Seiten eine Box und 1: $x=5$", 4),
      (r"Bei welcher Gleichung hilft die Waage als Bild nicht mehr gut? $2x+3=11$ oder $2x+11=3$? Warum gilt die Regel trotzdem?", "$2x+11=3$, denn eine Box mit dem Gewicht −4 gibt es nicht. Die Regel \\enquote{auf beiden Seiten dasselbe} gilt für alle Zahlen.", 0)],
     checks=["solve(2*x+3-11)==[4]", "solve(3*x+5-20)==[5]", "solve(4*x+7-31)==[6]", "solve(2*x+1-x-6)==[5]", "solve(2*x+11-3)==[-4]"])
H.et("Gleichungen mit x auf beiden Seiten", "M", "Erst vereinfachen, dann sortieren, dann teilen.",
     r"$5(x-2)=2x+8$\par $5x-10=2x+8$ \enspace | $-2x$\par $3x-10=8$ \enspace | $+10$\par $3x=18$ \enspace | $:3$\par $x=6$\par Probe: links $5\cdot 4=20$, rechts $12+8=20$",
     graph(0, 8, -10, 30, [(lambda x: 5*x-10, K1), (lambda x: 2*x+8, K3)], W=5.4, H=4.4, xt=[(2, "2"), (4, "4"), (6, "6"), (8, "8")], yt=[(-10, "−10"), (10, "10"), (20, "20"), (30, "30")], pts=[(6, 20, "$S(6|20)$", "left")]),
     r"Am Graphen: Die Lösung ist die Stelle, an der beide Seiten gleich hoch sind. Keine Lösung: parallele Geraden, zum Beispiel $2x+1=2x+5$.",
     (r"$7x-4=3x+12$ \enspace | \luecke[1.2cm] \qquad $4x-4=12$ \enspace | \luecke[1.2cm] \qquad $4x=$ \luecke[1cm] \qquad $x=$ \luecke[1cm]", "− 3x; + 4; 16; 4"),
     [(r"Löse. \enspace a) $6x+5=2x-7$ \enspace b) $3(2x-1)=4x+9$ \enspace c) $\frac x2+3=\frac x3+5$ \enspace d) $2(x+3)=2x+6$", "a) −3; b) 6; c) 12; d) alle Zahlen", 6),
      (r"Tarif A: 10 € Grundpreis und 0,15 € je Einheit. Tarif B: 4 € Grundpreis und 0,25 € je Einheit. Ab wann ist A günstiger?", "$10+0,15x=4+0,25x$, $x=60$: ab mehr als 60 Einheiten", 4),
      (r"Darf man beide Seiten mit $x$ malnehmen? Probiere es bei $x=3$ aus.", "$x^2=3x$ hat zusätzlich die Lösung 0. Der Schritt lässt sich für $x=0$ nicht umkehren, darum ist eine Probe nötig.", 0)],
     checks=["solve(5*(x-2)-2*x-8)==[6]", "solve(7*x-4-3*x-12)==[4]", "solve(6*x+5-2*x+7)==[-3]", "solve(3*(2*x-1)-4*x-9)==[6]", "solve(x/2+3-x/3-5)==[12]", "ab(6/.1,60)"])
H.et("Quadratische Gleichungen", "M", "Ergänze auf beiden Seiten dasselbe Quadrat. Dann kannst du die Wurzel ziehen.",
     r"$x^2+6x=16$\par Dem Quadrat fehlt eine Ecke mit $3\cdot 3=9$. Lege sie auf beide Seiten:\par $x^2+6x+9=25$\par $(x+3)^2=25$\par $x+3=5$ oder $x+3=-5$\par $x=2$ oder $x=-8$",
     rk(["$x$", "$3$"], ["$x$", "$3$"], [["$x^2$", "$3x$"], ["$3x$", "$9$?"]], W=4.6, H=3.4),
     r"Aus diesem Weg entsteht die Formel: $x^2+px+q=0$ hat die Lösungen $x=-\frac p2\pm\sqrt{\left(\frac p2\right)^2-q}$.",
     (r"$x^2-10x+21=0$: \enspace $\frac p2=$ \luecke[1cm] , \enspace $x=$ \luecke[1cm] $\pm\sqrt{25-21}$ \par\medskip $x=$ \luecke[1cm] oder $x=$ \luecke[1cm]", "−5; $5\\pm 2$; 7 oder 3"),
     [(r"Löse. \enspace a) $x^2+4x-12=0$ \enspace b) $2x^2-12x+18=0$ \enspace c) $x^2+2x+5=0$ \enspace d) $x^2-3x=10$", "a) 2 und −6; b) 3 (doppelt); c) keine reelle Lösung; d) 5 und −2", 6),
      (r"Für welche $k$ hat $x^2+6x+k=0$ genau eine Lösung? Für welche keine?", "$9-k=0$: $k=9$ genau eine, $k>9$ keine", 4),
      (r"Leite die Formel her: Beginne mit $x^2+px=-q$ und ergänze auf beiden Seiten $\left(\frac p2\right)^2$.", r"$\left(x+\frac p2\right)^2=\left(\frac p2\right)^2-q$, Wurzel ziehen, $\frac p2$ abziehen", 0)],
     checks=["set(solve(x**2+6*x-16))=={2,-8}", "set(solve(x**2-10*x+21))=={3,7}", "set(solve(x**2+4*x-12))=={2,-6}", "solve(2*x**2-12*x+18)==[3]", "set(solve(x**2-3*x-10))=={5,-2}", "discriminant(x**2+2*x+5,x)<0"])
H.et("Zwei Waagen: Gleichungssysteme", "M", "Zwei Waagen gelten gleichzeitig. Du darfst sie addieren oder voneinander abziehen.",
     r"I: $2x+3y=16$\par II: $2x-y=8$\par I − II: Links wird links abgezogen, rechts wird rechts abgezogen.\par $4y=8$, also $y=2$\par Einsetzen in II: $2x-2=8$, $x=5$\par Lösung: $(5|2)$",
     graph(0, 8, -2, 6, [(lambda x: (16-2*x)/3, K1), (lambda x: 2*x-8, K3)], W=5.4, H=4.6, pts=[(5, 2, "$(5|2)$", "right")], xt=[(2, "2"), (5, "5"), (8, "8")], yt=[(-2, "−2"), (2, "2"), (4, "4")]),
     r"Passt es nicht sofort, nimm eine Gleichung mit einer Zahl mal: Aus $x+2y=7$ wird $3x+6y=21$. Auch das ist auf beiden Seiten dasselbe.",
     (r"I: $3x+2y=19$ \quad II: $x+2y=9$ \par\smallskip I − II: \luecke[1cm] $x=$ \luecke[1cm] , \enspace $x=$ \luecke[1cm] , \enspace $y=$ \luecke[1cm]", "2x = 10; $x=5$; $y=2$"),
     [(r"Löse. \enspace a) $x+y=10$; $x-y=4$ \enspace b) $2x+5y=1$; $3x-2y=11$ \enspace c) $x-2y=3$; $2x-4y=8$", "a) $(7|3)$; b) $(3|-1)$; c) keine Lösung (parallele Geraden)", 7),
      (r"Zwei Kaffee und drei Brötchen kosten 8,10 €, ein Kaffee und zwei Brötchen 4,60 €. Was kostet ein Kaffee?", "$2k+3b=8,10$; $k+2b=4,60$: $b=1,10$ €, $k=2,40$ €", 4),
      (r"Eine Parabel $y=ax^2+bx$ geht durch $(1|5)$ und $(2|14)$. Bestimme $a$ und $b$.", "$a+b=5$; $4a+2b=14$: $a=2$, $b=3$", 0)],
     checks=["solve([2*x+3*y-16,2*x-y-8],[x,y])=={x:5,y:2}", "solve([3*x+2*y-19,x+2*y-9],[x,y])=={x:5,y:2}", "solve([2*x+5*y-1,3*x-2*y-11],[x,y])=={x:3,y:-1}", "ab(2*2.4+3*1.1,8.1)", "ab(2.4+2.2,4.6)", "solve([a+b-5,4*a+2*b-14],[a,b])=={a:2,b:3}"])
H.et("Das Gauß-Verfahren", "O", "Drei Gleichungen, drei Unbekannte: Räume Schritt für Schritt auf, bis eine Treppe entsteht.",
     r"I: $x+y+z=6$\par II: $2x+3y+z=11$\par III: $x-y+2z=5$\par II − 2\,I: $y-z=-1$\par III − I: $-2y+z=-1$\par III' + 2\,II': $-z=-3$\par Von unten: $z=3$, $y=2$, $x=1$",
     r"""$\left(\begin{array}{ccc|c}1&1&1&6\\2&3&1&11\\1&-1&2&5\end{array}\right)$\par\smallskip $\downarrow$\par\smallskip $\left(\begin{array}{ccc|c}1&1&1&6\\0&1&-1&-1\\0&0&-1&-3\end{array}\right)$""",
     r"Letzte Zeile $0=0$: unendlich viele Lösungen. Letzte Zeile $0=5$: keine Lösung.",
     (r"I: $x+y+z=2$ \quad II: $x+2y+3z=1$ \quad III: $2x+y+z=5$ \par\smallskip II − I: $y+$ \luecke[0.9cm] $z=$ \luecke[1cm] \qquad III − 2\,I: \luecke[0.9cm] $y-z=$ \luecke[1cm] \par\medskip $z=$ \luecke[1cm] , \enspace $y=$ \luecke[1cm] , \enspace $x=$ \luecke[1cm]", "$y+2z=-1$; $-y-z=1$; $z=0$, $y=-1$, $x=3$"),
     [(r"Löse mit Gauß: \enspace $x+2y-z=3$; \enspace $2x+y+z=6$; \enspace $x-y+4z=7$", "$x=1$, $y=2$, $z=2$", 8),
      (r"Eine Funktion $f(x)=ax^2+bx+c$ geht durch $(1|2)$, $(2|3)$ und $(3|8)$. Stelle das Gleichungssystem auf und löse es.", "$a+b+c=2$; $4a+2b+c=3$; $9a+3b+c=8$: $a=2$, $b=-5$, $c=5$", 7),
      (r"Löse $x+y+z=4$; $x-y+z=2$; $2x+2z=6$. Wie viele Lösungen gibt es?", "unendlich viele: $y=1$, $x=3-z$, $z$ frei wählbar", 0)],
     checks=["solve([x+y+z-6,2*x+3*y+z-11,x-y+2*z-5],[x,y,z])=={x:1,y:2,z:3}", "solve([x+y+z-2,x+2*y+3*z-1,2*x+y+z-5],[x,y,z])=={x:3,y:-1,z:0}", "solve([x+2*y-z-3,2*x+y+z-6,x-y+4*z-7],[x,y,z])=={x:1,y:2,z:2}", "solve([a+b+c-2,4*a+2*b+c-3,9*a+3*b+c-8],[a,b,c])=={a:2,b:-5,c:5}", "solve([x+y+z-4,x-y+z-2,2*x+2*z-6],[x,y,z])=={x:3-z,y:1}"])
H.et("Geraden gleichsetzen", "O", "Wo treffen sich zwei Geraden im Raum? Setze die beiden Seiten gleich und prüfe alle drei Zeilen.",
     r"$g$: $\vec x=" + v(1, 0, 2) + r"+r" + v(1, 2, -1) + r"$\par $h$: $\vec x=" + v(4, 3, 0) + r"+s" + v(-1, 1, 1) + r"$\par $1+r=4-s$, \enspace $2r=3+s$, \enspace $2-r=s$\par Aus Zeile 1 und 2: $r=2$, $s=1$.\par Zeile 3: $0=1$? Das stimmt nicht. Die Geraden sind \textbf{windschief}.",
     r"""\begin{tikzpicture}[font=\sffamily\small]\node[draw,rounded corners=2pt,align=center] (a) at (0,0) {Richtungen Vielfache?};
\node[draw,rounded corners=2pt,align=center] (b) at (-1.7,-1.6) {ja: parallel\\oder identisch};\node[draw,rounded corners=2pt,align=center] (c) at (1.7,-1.6) {nein:\\gleichsetzen};
\node[draw,rounded corners=2pt,align=center] (d) at (0.3,-3.4) {Lösung:\\Schnittpunkt};\node[draw,rounded corners=2pt,align=center] (e) at (3.1,-3.4) {keine Lösung:\\windschief};
\draw[-{Latex}] (a)--(b);\draw[-{Latex}] (a)--(c);\draw[-{Latex}] (c)--(d);\draw[-{Latex}] (c)--(e);\end{tikzpicture}""",
     r"Jede Zeile ist eine eigene Waage. Nur wenn \textbf{alle drei} zugleich im Gleichgewicht sind, gibt es einen gemeinsamen Punkt.",
     (r"$g$: $\vec x=" + v(0, 1, 1) + r"+r" + v(1, 1, 2) + r"$ \quad $h$: $\vec x=" + v(3, 0, 3) + r"+s" + v(-1, 2, 1) + r"$ \par\smallskip I: $r=3-s$ \quad II: $1+r=$ \luecke[1cm] \quad III: $1+2r=$ \luecke[1.4cm] \par\medskip $r=$ \luecke[1cm] , $s=$ \luecke[1cm]", "II: 2s, III: 3 + s. Aus I und II: $4-s=2s$, $s=\\frac43$, $r=\\frac53$; III: $1+\\frac{10}{3}=\\frac{13}{3}$ und $3+\\frac43=\\frac{13}{3}$ stimmt. Die Geraden schneiden sich."),
     [(r"Bestimme den Schnittpunkt von $g$: $\vec x=" + v(2, 1, 0) + r"+r" + v(1, 0, 1) + r"$ und $h$: $\vec x=" + v(3, 3, 3) + r"+s" + v(1, -1, 0) + r"$.", "III: $r=3$; II: $1=3-s$, $s=2$; I: $5=5$ stimmt. $S(5|1|3)$", 6),
      (r"Wo schneidet $g$: $\vec x=" + v(1, 2, 4) + r"+r" + v(2, 1, -2) + r"$ die Ebene $E$: $x+y+z=9$? Setze die Zeilen ein.", "$1+2r+2+r+4-2r=7+r=9$, $r=2$: $S(5|4|0)$", 5),
      (r"Zwei Flugzeuge fliegen auf Geraden, die sich schneiden. Stoßen sie sicher zusammen? Was bedeuten $r$ und $s$ dann?", "Nein. $r$ und $s$ sind Zeiten. Nur wenn beide am Schnittpunkt zur selben Zeit ankommen ($r=s$), gibt es einen Zusammenstoß.", 0)],
     checks=["solve([1+r-4+s,2*r-3-s],[r,s])=={r:2,s:1}", "solve([r-3+s,1+r-2*s,1+2*r-3-s],[r,s])=={r:R(5,3),s:R(4,3)}", "solve([2+r-3-s,1-3+s,r-3],[r,s])=={r:3,s:2}", "solve(1+2*r+2+r+4-2*r-9)==[2]"])
H.et("Erwartungswert: der Punkt im Gleichgewicht", "O", "Lege die Wahrscheinlichkeiten als Gewichte auf den Zahlenstrahl. Der Erwartungswert ist die Stelle, an der er nicht kippt.",
     r"Ein Glücksrad zahlt 0 € mit 0,5, 2 € mit 0,3 und 8 € mit 0,2.\par $\mu=0\cdot 0,5+2\cdot 0,3+8\cdot 0,2=2,2$\par Probe mit Abständen: links $2,2\cdot 0,5+0,2\cdot 0,3=1,16$, rechts $5,8\cdot 0,2=1,16$. Gleichgewicht!",
     r"""\begin{tikzpicture}[font=\sffamily\small,x=0.7cm]\draw[line width=1.3pt] (-0.5,0)--(8.6,0);\foreach \x/\h/\p in {0/1.5/{0,5},2/0.9/{0,3},8/0.6/{0,2}} {\filldraw[fill=stueckC,draw=black] (\x-0.35,0) rectangle (\x+0.35,\h);\node[above] at (\x,\h) {\p};\node[below] at (\x,0) {\x};}
\filldraw[fill=white,draw=black,line width=1pt] (2.2,-0.45)--(1.7,-1.2)--(2.7,-1.2)--cycle;\node[right] at (2.8,-0.95) {$\mu=2,2$};\end{tikzpicture}""",
     r"\textbf{Faires Spiel:} Der Einsatz ist so groß wie die erwartete Auszahlung. Hier wären das 2,20 €.",
     (r"Würfel: Bei 6 gibt es 5 €, bei 4 und 5 gibt es 2 €, sonst nichts. \par\smallskip $\mu=5\cdot$ \luecke[1cm] $+2\cdot$ \luecke[1cm] $=$ \luecke[1.2cm] €, fairer Einsatz: \luecke[1.4cm] €", r"$\frac16$; $\frac26$; $\frac96=1,5$; 1,50 €"),
     [(r"$X$ hat die Werte $-2$, 1 und $a$ mit den Wahrscheinlichkeiten 0,4, 0,4 und 0,2. Für welches $a$ ist $\mu=0$?", "$-0,8+0,4+0,2a=0$, $a=2$", 4),
      (r"Eine Versicherung zahlt bei Schaden 5000 €. Das passiert mit 0,4\,\%. Wie hoch muss der Beitrag mindestens sein, damit sie keinen Verlust erwartet?", r"$5000\cdot 0,004=20$ €", 4),
      (r"Verschiebe im Bild das Gewicht bei 8 nach 18. Wohin wandert $\mu$? Was sagt das über einzelne sehr große Werte?", "$\\mu=0,6+3,6=4,2$. Ein einzelner großer Wert zieht den Mittelwert stark zu sich.", 0)],
     checks=["ab(.6+1.6,2.2,1e-9)", "ab(2.2*.5+.2*.3,5.8*.2,1e-9)", "R(5,6)+R(4,6)==R(3,2)", "ab(-.8+.4+.2*2,0,1e-9)", "ab(5000*.004,20)", "ab(.6+18*.2,4.2,1e-9)"])
H.fertig([("einfache Gleichungen lösen", "$6x-5=19$", "4"), ("Gleichungen mit $x$ auf beiden Seiten lösen", "$8x-3=5x+9$", "4"), ("quadratische Gleichungen lösen", "$x^2-2x-8=0$", "4 und −2"), ("Gleichungssysteme lösen", "$x+2y=8$, $x-y=2$", "$(4|2)$"),
          ("das Gauß-Verfahren nutzen", "$x+y+z=3$, $y+z=2$, $y-z=0$", "$(1|1|1)$"), ("Geraden schneiden", r"$g$: $\vec x=" + v(0, 0, 1) + "+r" + v(1, 1, 0) + "$, $E$: $x+y=6$", "$r=3$: $(3|3|1)$"), ("faire Einsätze bestimmen", "Münze: Kopf 3 €, Zahl 1 €", "2 €")])
