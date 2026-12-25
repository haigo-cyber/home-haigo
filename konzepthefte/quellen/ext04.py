# Konzeptheft 4 Extended: Zahlenstrahl
from extlib import *
H = Ext(4, "kzs", "Zahlenstrahl", "Zahlen haben einen Platz und einen Abstand:\\\\vom Hüpfen bis zur Sigma-Umgebung.",
        zstrahl(20, 80, 5, big=10, W=12, marks=[(50, r"$\mu$")], seg=(40, 60)),
        "Ablesen \\enspace·\\enspace Betrag \\enspace·\\enspace Intervalle \\enspace·\\enspace Grenzwert \\enspace·\\enspace Sigma-Regeln",
        "Die Schülerinnen und Schüler nutzen den Zahlenstrahl als Denkwerkzeug, das bis zum Abitur trägt: Zahlen ablesen, Abstände als Betrag deuten, Wurzeln einschachteln, Lösungsmengen als Intervalle zeichnen, Grenzwerte als Heranrücken verstehen, das Vorzeichen der Ableitung eintragen und Wahrscheinlichkeiten um den Erwartungswert ablesen.",
        r"Auf dem Zahlenstrahl hat jede Zahl genau einen \textbf{Platz}. Zwei Zahlen haben einen \textbf{Abstand}. Fast alles in diesem Heft beantwortet eine von zwei Fragen: Wo liegt es? Wie weit ist es entfernt?")
H.et("Zahlen haben einen Platz", "1", "Nach rechts werden die Zahlen größer, nach links kleiner.",
     r"Jeder Strich ist eine Zahl. Die Zahlen stehen der Reihe nach.\par Plus heißt nach rechts hüpfen. Minus heißt nach links hüpfen.\par $6+3$: Starte bei 6. Hüpfe 3 nach rechts. Du landest bei 9.",
     zstrahl(0, 12, 1, W=13, marks=[(6, "")], jumps=[(6, 7, "+1", True), (7, 8, "+1", True), (8, 9, "+1", True)]),
     r"$9-4$: Starte bei 9. Hüpfe 4 nach links. Du landest bei 5.",
     (zstrahl(0, 20, 1, big=5, W=13, boxes=(5, 15)) + r"\par\medskip Schreibe die beiden fehlenden Zahlen in die Kästchen. Male einen Punkt bei 8 und bei 17.", "5 und 15; der Punkt 8 ist 3 Striche hinter der 5, der Punkt 17 ist 2 Striche hinter der 15"),
     [pp("Schreibe die Nachbarzahlen.", ["{6}, 7, {8}", "{12}, 13, {14}", "{18}, 19, {20}", "{9}, 10, {11}"], 4),
      pp("Hüpfe auf dem Zahlenstrahl.", ["7 + 4 = {11}", "12 + 5 = {17}", "15 − 6 = {9}", "20 − 3 = {17}", "9 + {5} = 14", "16 − {6} = 10"], 3),
      pp("Welche Zahl liegt genau in der Mitte?", ["0 und 10: {5}", "10 und 20: {15}", "4 und 8: {6}"], 3),
      (r"Zeichne einen Zahlenstrahl von 0 bis 100 mit einem Strich für jeden Zehner. Trage 30, 50 und 75 ein.", "11 Striche, 30 beim 3. Zehner, 50 in der Mitte, 75 zwischen 70 und 80", 0)],
     quer=True, checks=["6+3==9", "9-4==5", "(0+10)/2==5", "(10+20)/2==15", "(4+8)/2==6"])
H.et("Rechenstrich und Runden", "3", "Du musst nicht jeden Strich zeichnen. Große Sprünge reichen.",
     r"$368+245$ in Sprüngen: erst $+200$, dann $+40$, dann $+5$.\par Der Rechenstrich braucht keine genauen Abstände. Wichtig ist die Reihenfolge.",
     pic(r"""\begin{tikzpicture}[font=\sffamily]\draw[line width=1.2pt] (0,0) -- (13,0);
\foreach \x/\n in {0.8/368,6.5/568,10.3/608,12.2/613} \draw[line width=1.1pt] (\x,0.18) -- (\x,-0.18) node[below] {\n};
\foreach \a/\b/\t in {0.8/6.5/+200,6.5/10.3/+40,10.3/12.2/+5} \draw[hoeheD,line width=1.2pt,-{Latex[length=2.5mm]}] (\a,0.25) to[bend left=40] node[above] {\t} (\b,0.25);\end{tikzpicture}"""),
     r"Runden heißt: Welcher Hunderter liegt näher? 368 liegt zwischen 300 und 400. Bis 400 sind es 32, bis 300 sind es 68. Also $368\approx 400$. Genau in der Mitte wird aufgerundet: $350\approx 400$.",
     (r"$456+137$: \enspace 456 + 100 = \luecke[1.2cm] \quad + 30 = \luecke[1.2cm] \quad + 7 = \luecke[1.2cm]\par\medskip 456 liegt zwischen den Hundertern \luecke[1.2cm] und \luecke[1.2cm] . Näher liegt \luecke[1.2cm] .", "556; 586; 593; 400 und 500; 500"),
     [(r"Rechne mit dem Rechenstrich. \enspace a) $274+318$ \enspace b) $640-285$", "a) 592; b) 355", 5),
      pp("Wie weit ist es?", ["470 + {30} = 500", "685 + {15} = 700", "925 + {75} = 1000", "1000 − {260} = 740"], 2),
      (r"Runde auf Hunderter. \enspace a) 238 \enspace b) 651 \enspace c) 950 \enspace d) 1449", "a) 200; b) 700; c) 1000; d) 1400", 0),
      (r"Eine gerundete Zahl heißt 600. Gerundet wurde auf Hunderter. Welche Zahlen können es gewesen sein? Zeige es am Zahlenstrahl.", "alle ganzen Zahlen von 550 bis 649", 0)],
     quer=True, checks=["368+245==613", "456+137==593", "274+318==592", "640-285==355"])
H.et("Ablesen mit der Lupe", "5", "Zuerst den Schritt bestimmen, dann ablesen.",
     r"Von 3 bis 4 sind es 10 gleiche Schritte. Ein Schritt ist $1:10=0,1$.\par Der Punkt steht beim 7. Strich: $3+7\cdot 0,1=3,7$.\par Mit der Lupe wird jeder Schritt wieder in 10 geteilt. So findest du auch 3,74.",
     zstrahl(3, 4, 0.1, big=0.5, W=6.5, marks=[(3.7, "A")]) + r"\par\medskip" + zstrahl(3.7, 3.8, 0.01, big=0.05, W=6.5, marks=[(3.74, "B")]),
     r"Von 200 bis 300 sind es 4 Schritte: Ein Schritt ist 25. Der dritte Strich nach 200 ist 275.",
     (r"Von 1,2 bis 1,6 sind es 8 Schritte. Ein Schritt: \luecke[1.2cm] \par\medskip Der 3. Strich nach 1,2 ist \luecke[1.4cm] , der 5. Strich ist \luecke[1.4cm]", "0,05; 1,35; 1,45"),
     [(r"Welche Zahl liegt genau in der Mitte? \enspace a) 3,4 und 3,5 \enspace b) $\frac13$ und $\frac12$ \enspace c) $-2$ und 5", r"a) 3,45; b) $\frac{5}{12}$; c) 1,5", 4),
      (r"Zeichne einen Zahlenstrahl von 0 bis 2 und trage ein: $\frac34$, 1,2, $\frac53$, 0,05.", "Reihenfolge: 0,05; 0,75; 1,2; 1,67 (Teilung in Zwölftel oder Zehntel sinnvoll)", 4),
      (r"Gibt es eine Zahl, die direkt neben 3 liegt? Begründe.", "Nein. Zwischen 3 und jeder anderen Zahl liegt immer noch die Mitte.", 0)],
     checks=["ab(1.2+3*.05,1.35,1e-9)", "(R(1,3)+R(1,2))/2==R(5,12)", "ab((3.4+3.5)/2,3.45,1e-9)"])
H.et("Abstand und Betrag", "7", "Der Betrag misst, wie weit eine Zahl von 0 entfernt ist. $|a-b|$ misst den Abstand zweier Zahlen.",
     r"$|-4|=4$ und $|4|=4$: beide sind 4 von 0 entfernt.\par Abstand von $-3$ und 5: \par $|5-(-3)|=|8|=8$\par Umgekehrt: $|x-2|=3$ heißt \enquote{$x$ ist 3 von 2 entfernt}. Also $x=-1$ oder $x=5$.",
     zstrahl(-3, 7, 1, W=6.8, marks=[(-1, ""), (2, "2"), (5, "")], jumps=[(2, 5, "3", True), (2, -1, "3", True)]),
     r"$|x+1|=4$: Schreibe $|x-(-1)|=4$. Der Punkt ist 4 von $-1$ entfernt: $x=-5$ oder $x=3$.",
     (r"$|x-6|=2$: \enspace $x$ ist \luecke[1cm] von \luecke[1cm] entfernt, also $x=$ \luecke[1cm] oder $x=$ \luecke[1cm]", "2 von 6 entfernt; 4 oder 8"),
     [(r"Bestimme den Abstand. \enspace a) $-7$ und $-2$ \enspace b) $-1,5$ und 4 \enspace c) $a$ und $a+h$ mit $h>0$", "a) 5; b) 5,5; c) $h$", 3),
      (r"Löse. \enspace a) $|x-1|=5$ \enspace b) $|x+3|=0$ \enspace c) $|x-4|=-2$ \enspace d) $|2x-6|=8$", "a) −4 und 6; b) −3; c) keine Lösung, ein Abstand ist nie negativ; d) $|x-3|=4$: −1 und 7", 6),
      (r"Für welche $x$ ist der Abstand zu 1 genauso groß wie der Abstand zu 7? Löse am Strahl und mit $|x-1|=|x-7|$.", "$x=4$, die Mitte", 0)],
     checks=["abs(5-(-3))==8", "all(abs(q-1)==5 for q in (-4,6))", "all(abs(2*q-6)==8 for q in (-1,7))", "abs(4-1)==abs(4-7)"])
H.et("Wurzeln einschachteln", "9", "Wo liegt eine Zahl, die man nicht genau aufschreiben kann? Man schließt sie immer enger ein.",
     r"$\sqrt{10}$ liegt zwischen 3 und 4, denn $3^2=9$ und $4^2=16$.\par $3,1^2=9,61$ und $3,2^2=10,24$:\par also $3,1<\sqrt{10}<3,2$.\par $3,16^2=9,9856$ und $3,17^2=10,0489$: also $3,16<\sqrt{10}<3,17$.",
     zstrahl(3, 4, 0.1, big=0.5, W=6.4, marks=[(sqrt(10), r"$\sqrt{10}$")], seg=(3.1, 3.2)),
     r"Jeder Schritt macht das Intervall zehnmal kleiner. Die Folge der Intervalle zieht sich auf genau eine Zahl zusammen.",
     (r"$\sqrt{20}$: \enspace \luecke[1cm] $<\sqrt{20}<$ \luecke[1cm] \par\medskip $4,4^2=$ \luecke[1.4cm] \quad $4,5^2=$ \luecke[1.4cm] \quad also \luecke[1cm] $<\sqrt{20}<$ \luecke[1cm]", "4 und 5; 19,36 und 20,25; 4,4 und 4,5"),
     [(r"Schachtle $\sqrt{7}$ auf zwei Nachkommastellen ein.", "2 und 3; 2,6 und 2,7; 2,64 und 2,65 ($6,9696$ und $7,0225$)", 5),
      (r"Halbiere statt zu zehnteln: $f(x)=x^3+x-5$ hat eine Nullstelle zwischen 1 und 2. Prüfe das Vorzeichen in der Mitte und gib nach drei Schritten das Intervall an.", "$f(1)=-3$, $f(2)=5$; $f(1,5)\\approx -0,13$; $f(1,75)\\approx 2,11$; $f(1,625)\\approx 0,92$. Intervall $[1,5;1,625]$", 6),
      (r"Schneller geht es mit dem Heron-Verfahren: $x_{neu}=\frac12\left(x+\frac{10}{x}\right)$. Starte mit $x=3$ und rechne zwei Schritte.", "3,1667; 3,16228 (schon auf fünf Stellen genau)", 0)],
     checks=["2.64**2<7<2.65**2", "4.4**2<20<4.5**2", "ab(1.5**3+1.5-5,-.125,.001)", "ab(1.75**3+1.75-5,2.109,.001)", "ab(1.625**3+1.625-5,.916,.001)", "ab((3+10/3)/2,3.16667,.0001)", "ab((3.1666667+10/3.1666667)/2,3.16228,.00001)", "3.16**2<10<3.17**2"])
H.et("Ungleichungen und Intervalle", "9", "Die Lösung einer Ungleichung ist oft ein ganzes Stück des Zahlenstrahls.",
     r"$x^2-2x-3<0$\par \textbf{1.} Nullstellen: $(x+1)(x-3)=0$, also $-1$ und 3.\par \textbf{2.} Sie teilen den Strahl in drei Stücke.\par \textbf{3.} Teste je eine Zahl: $x=-2$: 5, $x=0$: $-3$, $x=4$: 5.\par Lösung: $-1<x<3$, also $]{-1};3[$.",
     zstrahl(-3, 5, 1, W=6.8, marks=[(-1, ""), (3, "")], seg=(-1, 3)) + r"\par\medskip " + graph(-3, 5, -5, 6, [(lambda x: x*x-2*x-3, K1)], W=5.2, H=3, yt=[(-4, "−4"), (5, "5")]),
     r"Eckige Klammer nach innen: Der Rand gehört dazu. Klammer nach außen: Er gehört nicht dazu. $[2;5[$ bedeutet $2\le x<5$. Bei $\infty$ zeigt die Klammer immer nach außen.",
     (r"$(x-2)(x+4)>0$. \enspace Nullstellen: \luecke[1cm] und \luecke[1cm] \par\medskip Test: $x=-5$: \luecke[1cm] \quad $x=0$: \luecke[1cm] \quad $x=3$: \luecke[1cm] \par\medskip Lösung: $x<$ \luecke[1cm] oder $x>$ \luecke[1cm]", "2 und −4; 7, −8, 7; $x<-4$ oder $x>2$"),
     [(r"Löse und schreibe als Intervall. \enspace a) $3x-5\le 7$ \enspace b) $-2x<8$ \enspace c) $x^2\le 9$ \enspace d) $|x-2|<1,5$", "a) $]-\\infty;4]$; b) $x>-4$: $]-4;\\infty[$; c) $[-3;3]$; d) $]0,5;3,5[$", 6),
      (r"Für welche $x$ ist $\sqrt{6-2x}$ definiert? Zeichne die Definitionsmenge auf dem Zahlenstrahl.", "$6-2x\\ge 0$, also $x\\le 3$", 4),
      (r"Warum dreht sich das Zeichen um, wenn man eine Ungleichung mit $-1$ malnimmt? Erkläre am Strahl.", "Malnehmen mit −1 spiegelt am Nullpunkt. Was rechts lag, liegt danach links.", 0)],
     checks=["[(q-2)*(q+4) for q in (-5,0,3)]==[7,-8,7]", "[q*q-2*q-3 for q in (-2,0,4)]==[5,-3,5]"])
H.et("Grenzwerte: beliebig nah", "O", "Eine Folge hat einen Grenzwert, wenn der Abstand zu ihm kleiner wird als jede Zahl, die du vorgibst.",
     r"$a_n=2+\dfrac1n$: \enspace 3, \enspace 2,5, \enspace 2,33, \enspace 2,25, …\par Abstand zu 2: $|a_n-2|=\dfrac1n$.\par Soll der Abstand kleiner als 0,01 sein? Dann reicht $n>100$.\par Schreibweise: $\displaystyle\lim_{n\to\infty}a_n=2$",
     zstrahl(1.8, 3.2, 0.2, big=0.2, W=6.6, marks=[(3, "$a_1$"), (2.5, "$a_2$"), (2.333, ""), (2.25, ""), (2.2, ""), (2.1, ""), (2.05, "")]),
     r"$\displaystyle\lim_{n\to\infty}\frac{3n+1}{n+2}$: Zähler und Nenner durch $n$ teilen: $\dfrac{3+\frac1n}{1+\frac2n}\to\dfrac31=3$.",
     (r"$a_n=\dfrac{4n-1}{2n}=2-$ \luecke[1.4cm] \qquad Grenzwert: \luecke[1cm] \par\medskip Abstand kleiner als 0,001 für $n>$ \luecke[1.4cm]", r"$2-\frac{1}{2n}$; 2; $n>500$"),
     [(r"Bestimme den Grenzwert für $n\to\infty$. \enspace a) $\dfrac{5}{n^2}$ \enspace b) $\dfrac{2n^2+n}{n^2-3}$ \enspace c) $0,9^n$ \enspace d) $(-1)^n$", "a) 0; b) 2; c) 0; d) keiner, die Werte springen zwischen −1 und 1", 5),
      (r"Berechne $\left(1+\frac1n\right)^n$ für $n=1$, 10, 100, 1000. Welcher Zahl nähern sich die Werte?", r"2; 2,5937; 2,7048; 2,7169; Grenzwert $e\approx 2,71828$", 4),
      (r"Der Differenzenquotient von $f(x)=x^2$ bei 3 ist $6+h$. Trage die Werte für $h=1$; 0,5; 0,1; $-0,1$; $-0,5$ auf einem Strahl ein. Wo ziehen sie sich zusammen?", "7; 6,5; 6,1; 5,9; 5,5: von beiden Seiten an 6, das ist $f'(3)$", 0)],
     checks=["limit((3*n+1)/(n+2),n,oo)==3", "limit((4*n-1)/(2*n),n,oo)==2", "limit((2*n**2+n)/(n**2-3),n,oo)==2", "ab(1.1**10,2.5937,.0001)", "ab(1.01**100,2.7048,.0001)", "ab(1.001**1000,2.7169,.0001)", "R(1,2*500)==R(1,1000)"])
H.et("Monotonie auf einen Blick", "O", "Trage die Nullstellen der Ableitung ein. Dazwischen verrät das Vorzeichen, ob der Graph steigt oder fällt.",
     r"$f(x)=x^3-3x^2$, \enspace $f'(x)=3x^2-6x=3x(x-2)$\par Nullstellen von $f'$: 0 und 2.\par Test: $f'(-1)=9$, $f'(1)=-3$, $f'(3)=9$.\par Wechsel $+\to -$: Hochpunkt $(0|0)$\par Wechsel $-\to +$: Tiefpunkt $(2|-4)$",
     r"""\begin{tikzpicture}[font=\sffamily,x=1.1cm]
\draw[line width=1.1pt,-{Latex}] (-1.6,0) -- (3.8,0) node[right] {$x$};
\foreach \x in {0,2} {\draw[line width=1.1pt] (\x,0.15)--(\x,-0.15) node[below] {\x};\draw[dashed,black!50] (\x,0.2)--(\x,1.9);}
\node[left] at (-1.6,0.6) {$f'$}; \node[left] at (-1.6,1.5) {$f$};
\node at (-0.8,0.6) {\Large $+$}; \node at (1,0.6) {\Large $-$}; \node at (2.9,0.6) {\Large $+$};
\draw[breiteD,line width=1.5pt,-{Latex}] (-1.3,1.1)--(-0.25,1.9); \draw[breiteD,line width=1.5pt,-{Latex}] (0.25,1.9)--(1.75,1.1); \draw[breiteD,line width=1.5pt,-{Latex}] (2.25,1.1)--(3.3,1.9);\end{tikzpicture}""",
     r"Wechselt das Vorzeichen \textbf{nicht}, gibt es keinen Extrempunkt: $f(x)=x^3$ hat $f'(0)=0$, aber links und rechts ist $f'$ positiv (Sattelpunkt).",
     (r"$f'(x)=(x+1)(x-3)$. \enspace Vorzeichen von $f'$: links von $-1$: \luecke[1cm] , zwischen $-1$ und 3: \luecke[1cm] , rechts von 3: \luecke[1cm] \par\medskip Hochpunkt bei $x=$ \luecke[1cm] \quad Tiefpunkt bei $x=$ \luecke[1cm]", "+, −, +; Hochpunkt bei −1, Tiefpunkt bei 3"),
     [(r"Zeichne die Vorzeichenleiste und gib die Extrempunkte an: \enspace a) $f(x)=x^2-6x+1$ \enspace b) $f(x)=x^3-12x$", "a) $T(3|-8)$; b) $H(-2|16)$, $T(2|-16)$", 7),
      (r"Bestimme die Extrempunkte von $f(x)=x^4-4x^3$. Achte auf die doppelte Nullstelle von $f'$.", "$f'(x)=4x^2(x-3)$: bei 0 kein Wechsel (Sattelpunkt), $T(3|-27)$", 5),
      (r"Was verrät das Vorzeichen von $f''$ über den Graphen? Skizziere eine Leiste für $f(x)=x^3-3x^2$.", "$f''(x)=6x-6$: links von 1 negativ (Rechtskurve), rechts positiv (Linkskurve), Wendepunkt $(1|-2)$", 0)],
     checks=["(x**3-3*x**2).subs(x,2)==-4", "(x**2-6*x+1).subs(x,3)==-8", "(x**3-12*x).subs(x,-2)==16", "factor(diff(x**4-4*x**3))==4*x**2*(x-3)", "(x**4-4*x**3).subs(x,3)==-27", "(x**3-3*x**2).subs(x,1)==-2"])
H.et("Sigma-Umgebungen", "O", "Wie weit liegen Trefferzahlen vom Erwartungswert entfernt? Der Abstand wird in Sigma gemessen.",
     r"Binomialverteilung mit $n=100$, $p=0,5$:\par $\mu=50$, $\sigma=\sqrt{100\cdot 0,5\cdot 0,5}=5$\par Faustregeln (für $\sigma>3$):\par in $[\mu-\sigma;\mu+\sigma]$: etwa 68\,\%\par in $[\mu-2\sigma;\mu+2\sigma]$: etwa 95,4\,\%\par in $[\mu-3\sigma;\mu+3\sigma]$: etwa 99,7\,\%",
     zstrahl(30, 70, 5, big=10, W=6.8, marks=[(50, r"$\mu$")], seg=(40, 60), jumps=[(50, 60, r"$2\sigma$", False), (50, 40, r"$2\sigma$", False)]),
     r"62-mal Kopf bei 100 Würfen? Abstand $|62-50|=12=2,4\sigma$. Das ist mehr als $2\sigma$ und damit ungewöhnlich, aber nicht unmöglich.",
     (r"$n=400$, $p=0,2$: \enspace $\mu=$ \luecke[1.2cm] \quad $\sigma=$ \luecke[1.2cm] \par\medskip $2\sigma$-Umgebung: von \luecke[1.2cm] bis \luecke[1.2cm]", r"$\mu=80$, $\sigma=8$; von 64 bis 96"),
     [(r"Ein Würfel wird 180-mal geworfen. Bestimme $\mu$ und $\sigma$ für die Anzahl der Sechsen. Sind 42 Sechsen ungewöhnlich?", r"$\mu=30$, $\sigma=5$; $42-30=12=2,4\sigma$, also ungewöhnlich", 5),
      (r"Für genau 95\,\% nimmt man $1,96\sigma$. In welchem Bereich liegt die Trefferzahl bei $n=600$ und $p=0,4$ mit etwa 95\,\%?", r"$\mu=240$, $\sigma=12$; $240\pm 23,52$: etwa von 217 bis 263 (nach innen gerundet)", 5),
      (r"Bei $n=100$ ist $\sigma=5$, bei $n=10\,000$ ist $\sigma=50$ (für $p=0,5$). Vergleiche die Umgebungen als Anteil an $n$. Was fällt dir auf?", r"$\pm 5$ von 100 sind 5 \%, $\pm 50$ von 10 000 sind 0,5 \%. Der Anteil schwankt immer weniger.", 0)],
     checks=["ab(sqrt(400*.2*.8),8)", "ab(sqrt(180/6*5/6),5)", "ab(sqrt(600*.4*.6),12)", "ab(1.96*12,23.52)", "ab(2*phi(1)-1,.683,.001)", "ab(2*phi(2)-1,.954,.001)", "ab(2*phi(3)-1,.997,.001)"])
H.fertig([
    (r"auf dem Zahlenstrahl hüpfen", r"14 − 5", r"9"),
    (r"am Rechenstrich rechnen", r"$583+249$", r"832"),
    ("Zahlen genau ablesen", "Mitte von 0,6 und 0,7", "0,65"),
    ("mit Beträgen umgehen", "$|x-3|=7$", "−4 und 10"),
    ("Wurzeln einschachteln", r"$\sqrt{30}$ auf eine Stelle", r"$5,4<\sqrt{30}<5,5$"),
    ("Ungleichungen lösen", "$x^2-5x+4<0$", "$1<x<4$"),
    ("Grenzwerte bestimmen", r"$\frac{6n-1}{3n+2}$", "2"),
    ("Extrempunkte mit Vorzeichen finden", "$f(x)=x^3-27x$", "$H(-3|54)$, $T(3|-54)$"),
    ("Sigma-Umgebungen angeben", "$n=225$, $p=0,2$, $2\\sigma$", r"$\mu=45$, $\sigma=6$: 33 bis 57")])
