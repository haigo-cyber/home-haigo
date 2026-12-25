# Konzeptheft 2 Extended: Zerlegen
from extlib import *
H = Ext(2, "kze", "Zerlegen", "Schwieriges in leichte Teile zerlegen:\\\\von 7 · 48 bis zur Kettenregel.",
        graph(-0.3, 4.2, -2, 4, [(lambda x: (x-1)*(x-3), K1)], W=9, H=6, fl=[(lambda x: (x-1)*(x-3), lambda x: 0, 0, 1), (lambda x: (x-1)*(x-3), lambda x: 0, 1, 3)], labs=[(0.33, 0.8, "$A_1$"), (2, -0.5, "$A_2$")]),
        "Zahlen \\enspace·\\enspace Terme \\enspace·\\enspace Ableiten \\enspace·\\enspace Integrieren \\enspace·\\enspace Vektoren",
        "Die Jugendlichen erkennen das Zerlegen als Arbeitsweise, die überall gleich funktioniert: Eine schwierige Aufgabe wird in Teile zerlegt, jeder Teil wird einzeln gelöst, zum Schluss werden die Teile wieder zusammengesetzt. So entstehen Kopfrechenwege, Faktorisierungen, Ableitungsregeln, Teilflächen, Komponenten und der Satz von der totalen Wahrscheinlichkeit.",
        r"Zerlegen heißt immer: \textbf{1. in leichte Teile teilen, 2. jeden Teil einzeln lösen, 3. wieder zusammensetzen.} Achte beim dritten Schritt darauf, \textbf{wie} die Teile verbunden sind: mit Plus, mit Mal oder ineinander verschachtelt.")
H.et("Zahlen zerlegen", "G", "Große Aufgaben werden leicht, wenn du eine Zahl geschickt zerlegst.",
     r"$7\cdot 48$ ist schwer. $48=40+8$ macht zwei leichte Aufgaben daraus:\par $7\cdot 40=280$ und $7\cdot 8=56$.\par Zusammen: $280+56=336$.\par Auch Minus geht: $48=50-2$, also $350-14=336$.",
     rk(["7"], ["40", "8"], [["280", "56"]], W=6, H=1.6),
     r"$6\cdot 199=6\cdot 200-6\cdot 1=1200-6=1194$",
     (r"Zerlege auf zwei Arten: $8\cdot 97$\par\smallskip $8\cdot 90+8\cdot$ \luecke[1cm] $=720+$ \luecke[1.2cm] $=$ \luecke[1.2cm] \par\medskip $8\cdot 100-8\cdot$ \luecke[1cm] $=800-$ \luecke[1.2cm] $=$ \luecke[1.2cm]", r"$720+56=776$; $800-24=776$"),
     [(r"Rechne geschickt. \enspace a) $9\cdot 63$ \enspace b) $12\cdot 25$ \enspace c) $15\cdot 98$ \enspace d) $4\cdot 2,95$", r"a) $540+27=567$; b) $10\cdot 25+2\cdot 25=300$; c) $1500-30=1470$; d) $12-0,2=11,8$", 4),
      (r"Zerlege 360 in Primfaktoren. Wie viele Teiler hat 360?", r"$360=2^3\cdot 3^2\cdot 5$; $4\cdot 3\cdot 2=24$ Teiler", 3),
      (r"Bei $7\cdot 48$ werden die Teile mit Plus verbunden, bei $360=2^3\cdot 3^2\cdot 5$ mit Mal. Finde zu jeder Art ein eigenes Beispiel.", "individuell, zum Beispiel 85 = 80 + 5 und 85 = 5 · 17", 0)],
     checks=["8*97==776", "9*63==567", "15*98==1470", "ab(4*2.95,11.8)", "divisor_count(360)==24"])
H.et("Terme zerlegen", "M", "Ein Produkt ist nur dann 0, wenn ein Faktor 0 ist. Darum lohnt sich das Zerlegen in Faktoren.",
     r"$x^3-4x=0$ sieht schwer aus.\par \textbf{1.} Ausklammern: $x(x^2-4)=0$\par \textbf{2.} Binomische Formel:\par $x(x-2)(x+2)=0$\par \textbf{3.} Jeder Faktor einzeln:\par $x=0$ oder $x=2$ oder $x=-2$",
     graph(-3, 3, -4, 4, [(lambda x: x**3-4*x, K1)], W=5.4, H=4.8, pts=[(-2, 0, ""), (0, 0, ""), (2, 0, "")]),
     r"$2x^3-6x^2=0$: \enspace $2x^2(x-3)=0$, also $x=0$ (doppelt) oder $x=3$.",
     (r"$x^3+2x^2-15x=0$ \par\smallskip Ausklammern: \enspace \luecke[1cm] $\cdot($ \luecke[3.2cm] $)=0$ \par\medskip Faktorisieren: \enspace \luecke[1cm] $\cdot($ \luecke[1.6cm] $)($ \luecke[1.6cm] $)=0$ \par\medskip Lösungen: \luecke[1.2cm] , \luecke[1.2cm] , \luecke[1.2cm]", "$x(x^2+2x-15)=x(x+5)(x-3)$; 0, −5, 3"),
     [(r"Löse durch Zerlegen. \enspace a) $x^2-7x=0$ \enspace b) $x^3-9x=0$ \enspace c) $x^4-5x^2+4=0$ (Tipp: $z=x^2$)", r"a) 0 und 7; b) 0, 3, −3; c) $z=1$ oder $z=4$: $x=\pm 1$ oder $x=\pm 2$", 6),
      (r"Löse $e^{2x}-3e^x=0$. Klammere $e^x$ aus. Warum gibt es nur eine Lösung?", r"$e^x(e^x-3)=0$; $e^x$ ist nie 0, also $e^x=3$, $x=\ln 3\approx 1,10$", 3),
      (r"Jemand teilt $x^2=5x$ durch $x$ und erhält $x=5$. Welche Lösung ist verloren gegangen? Warum?", "$x=0$. Durch $x$ darf man nur teilen, wenn $x$ nicht 0 ist. Beim Ausklammern geht nichts verloren.", 0)],
     checks=["set(solve(x**3+2*x**2-15*x))=={0,-5,3}", "set(solve(x**4-5*x**2+4))=={1,-1,2,-2}", "ab(log(3),1.0986)", "set(solve(x**3-9*x))=={0,3,-3}"])
H.et("Summen gliedweise ableiten", "O", "Eine Summe zerlegst du in ihre Summanden und leitest jeden einzeln ab.",
     r"$f(x)=x^3-6x^2+9x$ besteht aus drei Teilen. Jeder Teil wird mit der Potenzregel abgeleitet:\par $x^3\to 3x^2$\par $-6x^2\to -12x$\par $9x\to 9$\par $f'(x)=3x^2-12x+9$",
     graph(-0.5, 4.3, -2, 6, [(lambda x: x**3-6*x*x+9*x, K1)], W=5.6, H=5, yt=[(2, "2"), (4, "4")], pts=[(1, 4, "H", "above"), (3, 0, "T", "above")]),
     r"Extremstellen: $3x^2-12x+9=0$, also $x^2-4x+3=(x-1)(x-3)=0$. Hochpunkt $H(1|4)$, Tiefpunkt $T(3|0)$.",
     (r"$f(x)=2x^4-5x^2+7x-1$ \par\smallskip $f'(x)=$ \luecke[1.6cm] $-$ \luecke[1.6cm] $+$ \luecke[1.2cm] \qquad $f''(x)=$ \luecke[1.8cm] $-$ \luecke[1.2cm]", "$f'(x)=8x^3-10x+7$; $f''(x)=24x^2-10$"),
     [(r"Leite ab. \enspace a) $f(x)=\frac13x^3+x^2-8x$ \enspace b) $g(x)=5-\frac{2}{x}$ \enspace c) $h(x)=(x+3)(x-1)$ (erst ausmultiplizieren)", r"a) $x^2+2x-8$; b) $\frac{2}{x^2}$; c) $x^2+2x-3$, also $2x+2$", 4),
      (r"Bestimme Hoch- und Tiefpunkt von $f(x)=\frac13x^3+x^2-8x$.", r"$x^2+2x-8=(x+4)(x-2)=0$; $H(-4|\frac{80}{3})$, $T(2|{-\frac{28}{3}})$", 6),
      (r"Prüfe an $f(x)=x\cdot x$: Darf man auch ein Produkt faktorweise ableiten?", r"Nein: $1\cdot 1=1$, aber $(x^2)'=2x$. Für Produkte braucht man eine eigene Regel.", 0)],
     checks=["diff(2*x**4-5*x**2+7*x-1)==8*x**3-10*x+7", "(x**3/3+x**2-8*x).subs(x,-4)==R(80,3)", "(x**3/3+x**2-8*x).subs(x,2)==R(-28,3)", "diff(5-2/x)==2/x**2"])
H.et("Produkte und Verkettungen zerlegen", "O", "Erst erkennen, wie die Funktion gebaut ist. Dann die passende Regel wählen.",
     r"\textbf{Produkt} $u\cdot v$: jeder Faktor ist einmal dran\par $(u\cdot v)'=u'\cdot v+u\cdot v'$\par\medskip \textbf{Verkettung} $u(v(x))$: äußere mal innere Ableitung\par $f'(x)=u'(v(x))\cdot v'(x)$",
     r"""\begin{tikzpicture}[font=\sffamily,>=Latex]
\node[draw,line width=1pt,rounded corners=2pt,minimum height=9mm] (x) at (0,0) {$x$};
\node[draw=hoeheD,line width=1pt,rounded corners=2pt,minimum height=9mm] (v) at (2.6,0) {$3x+1$};
\node[draw=breiteD,line width=1pt,rounded corners=2pt,minimum height=9mm] (u) at (5.6,0) {$(3x+1)^4$};
\draw[->,line width=1pt] (x) -- node[above,font=\sffamily\small] {innen} (v); \draw[->,line width=1pt] (v) -- node[above,font=\sffamily\small] {außen} (u);
\node at (2.6,-1) {\small mal 3}; \node at (5.6,-1) {\small $4(3x+1)^3$};\end{tikzpicture}""",
     r"$f(x)=(3x+1)^4$: $f'(x)=4(3x+1)^3\cdot 3=12(3x+1)^3$. \enspace $g(x)=x^2\cdot e^x$: $g'(x)=2x\cdot e^x+x^2\cdot e^x=(x^2+2x)e^x$.",
     (r"$f(x)=x\cdot e^{2x}$ ist ein Produkt mit einer Verkettung im zweiten Faktor. \par\smallskip $u=x$, $u'=$ \luecke[1cm] \qquad $v=e^{2x}$, $v'=$ \luecke[2cm] \par\medskip $f'(x)=$ \luecke[1.6cm] $+$ \luecke[2.4cm] $=($ \luecke[2cm] $)\cdot e^{2x}$", r"$u'=1$, $v'=2e^{2x}$; $e^{2x}+2x\cdot e^{2x}=(1+2x)e^{2x}$"),
     [(r"Summe, Produkt oder Verkettung? Entscheide und leite ab. \enspace a) $(5-2x)^3$ \enspace b) $x^2+e^x$ \enspace c) $x\cdot\sin(x)$ \enspace d) $\sqrt{x^2+1}$", r"a) Verkettung: $-6(5-2x)^2$; b) Summe: $2x+e^x$; c) Produkt: $\sin(x)+x\cos(x)$; d) Verkettung: $\frac{x}{\sqrt{x^2+1}}$", 7),
      (r"Bestimme den Extrempunkt von $f(x)=(x-2)\cdot e^x$.", "$f'(x)=(x-1)e^x$, Nullstelle $x=1$ mit Wechsel von − nach +: Tiefpunkt $(1|-e)$", 5),
      (r"Leite $f(x)=(x^2+1)^2$ auf zwei Wegen ab: mit der Kettenregel und nach dem Ausmultiplizieren.", r"$2(x^2+1)\cdot 2x=4x^3+4x$; $x^4+2x^2+1\to 4x^3+4x$", 0)],
     checks=["expand(diff(x*exp(2*x))-(1+2*x)*exp(2*x))==0", "expand(diff((5-2*x)**3)+6*(5-2*x)**2)==0", "simplify(diff(sqrt(x**2+1))-x/sqrt(x**2+1))==0", "expand(diff((x-2)*exp(x))-(x-1)*exp(x))==0", "expand(diff((3*x+1)**4)-12*(3*x+1)**3)==0", "expand(diff((x**2+1)**2))==4*x**3+4*x"])
H.et("Flächen zerlegen", "O", "Wechselt der Graph die Seite der x-Achse, musst du die Fläche an den Nullstellen zerlegen.",
     r"$f(x)=x^2-4x+3$ auf $[0;3]$\par Nullstellen: 1 und 3.\par $\displaystyle\int_0^1 f(x)\,dx=\tfrac43$, \enspace $\displaystyle\int_1^3 f(x)\,dx=-\tfrac43$\par Integral über alles: 0. Fläche: $\tfrac43+\tfrac43=\tfrac83$.",
     graph(-0.3, 4, -1.6, 3.6, [(lambda x: (x-1)*(x-3), K1)], W=5.6, H=5, fl=[(lambda x: (x-1)*(x-3), lambda x: 0, 0, 1), (lambda x: (x-1)*(x-3), lambda x: 0, 1, 3)], labs=[(0.35, 0.7, "+"), (2, -0.45, "−")]),
     r"Das Integral verrechnet Plus und Minus (Bilanz). Für den Flächeninhalt nimmst du von jedem Teil den \textbf{Betrag}.",
     (r"$f(x)=x^2-4$ auf $[0;3]$. Nullstelle im Intervall: $x=$ \luecke[1cm] \par\medskip $\displaystyle\int_0^2 f(x)\,dx=$ \luecke[1.5cm] \qquad $\displaystyle\int_2^3 f(x)\,dx=$ \luecke[1.5cm] \qquad Fläche: \luecke[1.5cm]", r"$x=2$; $-\frac{16}{3}$; $\frac73$; $\frac{23}{3}\approx 7,67$"),
     [(r"Berechne Integral und Flächeninhalt: \enspace a) $f(x)=x^3$ auf $[-1;2]$ \enspace b) $f(x)=x^2-2x$ auf $[0;3]$", r"a) $\frac{15}{4}$ und $\frac14+4=\frac{17}{4}$; b) 0 und $\frac43+\frac43=\frac83$", 7),
      (r"Bestimme die Fläche zwischen $f(x)=x^2$ und $g(x)=x+2$. Schnittstellen zuerst.", r"Schnittstellen −1 und 2; $\int_{-1}^{2}(x+2-x^2)\,dx=\frac92=4,5$", 6),
      (r"Eine Wanne wird 5 min lang mit 12 Litern pro Minute gefüllt, dann laufen 3 min lang 8 Liter pro Minute ab. Was gibt das Integral an, was die Summe der Beträge?", "Integral: 60 − 24 = 36 Liter sind in der Wanne. Beträge: 84 Liter sind insgesamt geflossen.", 0)],
     checks=["integrate(x**2-4*x+3,(x,0,1))==R(4,3)", "integrate(x**2-4*x+3,(x,1,3))==-R(4,3)", "integrate(x**2-4,(x,0,2))==-R(16,3)", "integrate(x**2-4,(x,2,3))==R(7,3)", "integrate(x**3,(x,-1,2))==R(15,4)", "integrate(x**2-2*x,(x,0,3))==0", "integrate(x**2-2*x,(x,2,3))==R(4,3)", "integrate(x+2-x**2,(x,-1,2))==R(9,2)"])
H.et("Vektoren zerlegen", "O", "Jeder Weg lässt sich in Teilwege zerlegen, die in vorgegebene Richtungen gehen.",
     r"Gesucht sind $r$ und $s$ mit\par $r\cdot" + v(2, 1) + r"+s\cdot" + v(1, 3) + "=" + v(7, 11) + r"$.\par Zeile für Zeile: \par I: $2r+s=7$ \enspace II: $r+3s=11$\par Lösung: $r=2$, $s=3$.",
     graph(0, 8, 0, 12, W=4.6, H=5.6, xt=[(2, "2"), (4, "4"), (7, "7")], yt=[(2, "2"), (5, "5"), (8, "8"), (11, "11")],
           lines=[(0, 0, 2, 1, "hoeheD,line width=1.4pt,-{Latex}"), (2, 1, 4, 2, "hoeheD,line width=1.4pt,-{Latex}"), (4, 2, 5, 5, "flaecheD,line width=1.4pt,-{Latex}"), (5, 5, 6, 8, "flaecheD,line width=1.4pt,-{Latex}"), (6, 8, 7, 11, "flaecheD,line width=1.4pt,-{Latex}"), (0, 0, 7, 11, "breiteD,line width=1.4pt,dashed,-{Latex}")]),
     r"Die Summe $r\cdot\vec a+s\cdot\vec b$ heißt \textbf{Linearkombination}. Probe: $2\cdot 2+3\cdot 1=7$ und $2\cdot 1+3\cdot 3=11$.",
     (r"Zerlege " + V(8, 1) + " in $r\\cdot" + v(1, 2) + r"+s\cdot" + v(2, -1) + r"$. \par\smallskip I: $r+2s=$ \luecke[1cm] \qquad II: $2r-s=$ \luecke[1cm] \qquad $r=$ \luecke[1cm] , $s=$ \luecke[1cm]", "I: 8, II: 1; $r=2$, $s=3$"),
     [(r"Schreibe " + V(3, -2, 5) + r" als Summe von drei Vektoren in Richtung der Achsen.", V(3, 0, 0) + " + " + V(0, -2, 0) + " + " + V(0, 0, 5), 3),
      (r"Lässt sich " + V(4, 6, 1) + r" als $r\cdot" + v(1, 0, 1) + r"+s\cdot" + v(1, 3, -1) + r"$ schreiben? Rechne mit zwei Zeilen und prüfe mit der dritten.", "Zeile 2: $s=2$, Zeile 1: $r=2$, Zeile 3: $2-2=0$, aber gebraucht wird 1. Nein, die Vektoren liegen nicht in einer Ebene.", 5),
      (r"Eine Kiste wird mit der Kraft " + V(40, 30) + r" (in Newton) gezogen. Welcher Teil zieht nach vorn, welcher nach oben? Wie groß ist die Kraft insgesamt?", "nach vorn 40 N, nach oben 30 N, insgesamt $\\sqrt{40^2+30^2}=50$ N", 0)],
     checks=["solve([2*r+s-7,r+3*s-11],[r,s])=={r:2,s:3}", "solve([r+2*s-8,2*r-s-1],[r,s])=={r:2,s:3}", "sqrt(40**2+30**2)==50", "M(4,6,1).row_join(M(1,0,1)).row_join(M(1,3,-1)).det()!=0"])
H.et("Fälle zerlegen: totale Wahrscheinlichkeit", "O", "Zerlege in Fälle, die sich ausschließen. Berechne jeden Fall und addiere.",
     r"Eine Fabrik hat zwei Maschinen. A stellt 60\,\% der Teile her, davon sind 2\,\% defekt. B stellt 40\,\% her, davon sind 5\,\% defekt.\par $P(D)=0,6\cdot 0,02+0,4\cdot 0,05$\par $=0,012+0,02=0,032$",
     pfade([("0,6", "A"), ("0,4", "B")], [[("0,02", "defekt"), ("0,98", "gut")], [("0,05", "defekt"), ("0,95", "gut")]], W=5),
     r"Rückwärts gefragt: Ein Teil ist defekt. Mit welcher Wahrscheinlichkeit kommt es von B? \enspace $\dfrac{0,02}{0,032}=0,625$",
     (r"Urne I (2 rote, 3 blaue Kugeln) wird mit Wahrscheinlichkeit $\frac14$ gewählt, Urne II (4 rote, 1 blaue) mit $\frac34$. \par\smallskip $P(\text{rot})=\frac14\cdot$ \luecke[1cm] $+\frac34\cdot$ \luecke[1cm] $=$ \luecke[1.2cm] $+$ \luecke[1.2cm] $=$ \luecke[1.4cm]", r"$\frac14\cdot\frac25+\frac34\cdot\frac45=0,1+0,6=0,7$"),
     [(r"Ein Test erkennt eine Krankheit in 95\,\% der Fälle. Bei Gesunden schlägt er zu 4\,\% falsch an. 1\,\% der Menschen sind krank. \enspace a) Wie oft ist der Test positiv? \enspace b) Mit welcher Wahrscheinlichkeit ist ein positiv getesteter Mensch krank?", r"a) $0,0095+0,0396=0,0491$; b) $\frac{0,0095}{0,0491}\approx 0,193$", 6),
      (r"Prüfe das Ergebnis von b) mit 10\,000 gedachten Menschen. Zerlege sie in vier Gruppen.", "100 krank: 95 positiv, 5 negativ. 9900 gesund: 396 positiv, 9504 negativ. 95 von 491 sind krank, etwa 19 %.", 4),
      (r"Vergleiche mit $7\cdot 48=7\cdot 40+7\cdot 8$. Was sind hier die \enquote{leichten Teile}, wie werden sie zusammengesetzt?", "Die Teile sind die Pfade (Fälle). Sie schließen sich aus, darum werden ihre Wahrscheinlichkeiten addiert.", 0)],
     checks=["ab(.6*.02+.4*.05,.032,1e-9)", "ab(.02/.032,.625,1e-9)", "R(1,4)*R(2,5)+R(3,4)*R(4,5)==R(7,10)", "ab(.01*.95+.99*.04,.0491,1e-9)", "ab(.0095/.0491,.193,.001)"])
H.fertig([("Zahlen geschickt zerlegen", r"$6\cdot 98$", "588"), ("Gleichungen durch Faktorisieren lösen", "$x^3-16x=0$", "0, 4, −4"), ("gliedweise ableiten", "$f(x)=x^3-3x^2+5$", "$3x^2-6x$"),
          ("Produkt- und Kettenregel anwenden", r"$f(x)=x^2\cdot e^{3x}$", "$(2x+3x^2)e^{3x}$"), ("Flächen an Nullstellen teilen", "Fläche von $f(x)=x^3-x$ auf $[-1;1]$", r"$\frac14+\frac14=\frac12$"),
          ("Vektoren zerlegen", V(5, 1) + r"$=r\cdot" + v(1, 1) + r"+s\cdot" + v(1, -1) + "$", "$r=3$, $s=2$"), ("in Fälle zerlegen", "70 % üben (90 % bestehen), 30 % nicht (50 % bestehen)".replace("%", r"\%"), "0,63 + 0,15 = 0,78")])
