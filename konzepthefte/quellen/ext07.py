# Konzeptheft 7 Extended: Anteil am Streifen
from extlib import *
H = Ext(7, "kan", "Anteil am Streifen", "Teil und Ganzes:\\\\vom Bruchstreifen bis zum Prognoseintervall.",
        streifen(10, 3, W=11, h=1.4, unten=r"\Large 30\,\% von allen") ,
        "Bruch \\enspace·\\enspace Prozent \\enspace·\\enspace Wahrscheinlichkeit \\enspace·\\enspace Wachstum \\enspace·\\enspace Stichprobe",
        "Die Jugendlichen stellen an jeder Etappe dieselbe Frage: Was ist das Ganze, was ist der Teil? Damit klären sie Brüche, Prozente, Wachstumsfaktoren, Pfadregeln und bedingte Wahrscheinlichkeiten. In der Oberstufe wird daraus das exponentielle Wachstum mit konstantem Anteil und der Schluss von der Gesamtheit auf eine Stichprobe.",
        r"Ein Anteil braucht immer ein \textbf{Ganzes}: Teil = Anteil \mal{} Ganzes. Fast alle Fehler entstehen, weil das Ganze gewechselt hat, ohne dass man es merkt. Frage also jedes Mal zuerst: \textbf{Wovon?}")
H.et("Der Bruch als Anteil", "G", "Der Nenner sagt, in wie viele gleiche Teile das Ganze geteilt ist. Der Zähler sagt, wie viele du nimmst.",
     r"$\frac35$ von 40: Teile den Streifen in 5 gleiche Teile. Ein Teil ist $40:5=8$.\par Nimm 3 Teile: $3\cdot 8=24$.\par Rückwärts: 24 sind $\frac35$. Dann ist $\frac15$ gleich 8 und das Ganze $5\cdot 8=40$.",
     streifen(5, 3, W=6, h=0.9, teil="8", unten="das Ganze: 40"),
     r"$\frac56$ von 42 kg: $42:6=7$, $5\cdot 7=35$ kg.",
     (r"$\frac38$ von 120 €: \enspace 120 : \luecke[1cm] = \luecke[1cm] , \enspace 3 \mal{} \luecke[1cm] = \luecke[1.2cm] €", "120 : 8 = 15, 3 · 15 = 45 €"),
     [(r"Berechne. \enspace a) $\frac47$ von 91 \enspace b) $\frac{5}{12}$ von 3 h (in Minuten) \enspace c) 18 sind $\frac29$. Wie groß ist das Ganze?", "a) 52; b) 75 min; c) 81", 4),
      (r"Ordne: $\frac35$, $\frac58$, 0,61, $\frac{7}{12}$.", r"$\frac{7}{12}\approx 0,583$; $\frac35=0,6$; 0,61; $\frac58=0,625$", 3),
      (r"Welcher Anteil ist $\frac23$ von $\frac34$? Zeichne einen Streifen.", r"$\frac12$. Von 4 Vierteln sind 3 gefärbt, davon 2 genommen: 2 von 4.", 0)],
     checks=["R(3,5)*40==24", "R(3,8)*120==45", "R(4,7)*91==52", "R(5,12)*180==75", "18/R(2,9)==81", "R(7,12)<R(3,5)<R(61,100)<R(5,8)", "R(2,3)*R(3,4)==R(1,2)"])
H.et("Prozent: Anteile von hundert", "M", "Prozent ist ein Bruch mit dem Nenner 100. Der Prozentstreifen zeigt Prozentsatz und Wert zugleich.",
     r"24 von 60 Personen: Welcher Anteil?\par $\frac{24}{60}=\frac{4}{10}=\frac{40}{100}=40\,\%$\par Prozentwert: 40\,\% von 60 = $0,4\cdot 60=24$\par Grundwert: 24 sind 40\,\%, also $24:0,4=60$",
     r"""\begin{tikzpicture}[font=\sffamily\small]\fill[pattern=north east lines,pattern color=flaecheD!70] (0,0) rectangle (2.4,0.8);\draw[line width=1pt] (0,0) rectangle (6,0.8);
\foreach \p/\w in {0/0,20/12,40/24,60/36,80/48,100/60} {\draw (\p*0.06,0.8)--++(0,0.12) node[above] {\p\,\%};\draw (\p*0.06,0)--++(0,-0.12) node[below] {\w};}\end{tikzpicture}""",
     r"Von 5\,\% auf 7\,\%: Das sind 2 \textbf{Prozentpunkte} mehr, aber $2:5=40\,\%$ \textbf{Prozent} mehr. Das Ganze ist verschieden.",
     (r"36 € sind 45\,\% des Preises. \enspace Preis: 36 : \luecke[1.2cm] = \luecke[1.2cm] € \par\medskip 12 von 80 Losen gewinnen. \enspace Anteil: \luecke[1.4cm] = \luecke[1.2cm]\,\%", "36 : 0,45 = 80 €; $\\frac{12}{80}=0,15=15$ %".replace("%", r"\%")),
     [(r"Berechne. \enspace a) 35\,\% von 240 \enspace b) 18 von 72 in Prozent \enspace c) 63 € sind 70\,\%. Wie viel sind 100\,\%?", r"a) 84; b) 25 \%; c) 90 €", 4),
      (r"Eine Partei steigt von 8\,\% auf 10\,\%. Gib die Änderung in Prozentpunkten und in Prozent an.", r"2 Prozentpunkte, 25 \%", 3),
      (r"In Klasse A bestehen 80\,\% von 20 Kindern, in Klasse B 60\,\% von 30. Warum sind es zusammen nicht 70\,\%?", r"$16+18=34$ von 50, also 68 \%. Klasse B ist größer und zählt stärker.", 0)],
     checks=["ab(36/.45,80)", "ab(.35*240,84)", "ab(63/.7,90)", "R(16+18,50)==R(68,100)", "R(18,72)==R(1,4)"])
H.et("Veränderung als Faktor", "M", "Wächst etwas um 20 Prozent, ist der neue Streifen 120 Prozent des alten.",
     r"$+20\,\%$ bedeutet \mal{} 1,2. \enspace $-20\,\%$ bedeutet \mal{} 0,8.\par Mehrere Änderungen nacheinander: Faktoren \textbf{malnehmen}.\par $+20\,\%$, dann $-20\,\%$: $1,2\cdot 0,8=0,96$. Es fehlen 4\,\%, weil das zweite Ganze größer war.",
     r"""\begin{tikzpicture}[font=\sffamily\small]\draw[line width=1pt] (0,1.6) rectangle (5,2.3);\node at (2.5,1.95) {100};
\draw[line width=1pt] (0,0.7) rectangle (5,1.4);\draw[line width=1pt,pattern=north east lines,pattern color=hoeheD] (5,0.7) rectangle (6,1.4);\node at (2.5,1.05) {120};
\draw[line width=1pt] (0,-0.2) rectangle (4.8,0.5);\draw[dashed] (4.8,-0.2) rectangle (6,0.5);\node at (2.4,0.15) {96};\end{tikzpicture}""",
     r"1500 € zu 3\,\% Zinsen, 4 Jahre lang: $1500\cdot 1,03^4\approx 1688,26$ €.",
     (r"Preis 250 €, erst $+10\,\%$, dann $-30\,\%$. \enspace Faktor: \luecke[1.1cm] \mal{} \luecke[1.1cm] = \luecke[1.2cm] \par\medskip Neuer Preis: \luecke[1.6cm] €", "1,1 · 0,7 = 0,77; 192,50 €"),
     [(r"Gib den Faktor an. \enspace a) $+4,5\,\%$ \enspace b) $-12\,\%$ \enspace c) $+150\,\%$ \enspace d) erst $+50\,\%$, dann $-50\,\%$", "a) 1,045; b) 0,88; c) 2,5; d) 0,75", 3),
      (r"Ein Preis fällt um 20\,\%. Um wie viel Prozent muss er steigen, damit er wieder so hoch ist wie vorher?", r"$1:0,8=1,25$, also um 25 \%", 4),
      (r"Ein Wert wächst in 3 Jahren insgesamt um 33,1\,\%. Wie groß ist das jährliche Wachstum, wenn es immer gleich ist?", r"$\sqrt[3]{1,331}=1,1$, also 10 \% pro Jahr", 0)],
     checks=["ab(1.2*.8,.96,1e-9)", "ab(1500*1.03**4,1688.26)", "ab(250*1.1*.7,192.5)", "ab(1.1**3,1.331,1e-9)"])
H.et("Anteile von Anteilen: Pfadregeln", "O", "Entlang eines Pfades nimmst du jedes Mal den Anteil vom Anteil.",
     r"In einem Beutel sind 3 rote und 7 blaue Kugeln. Zwei werden ohne Zurücklegen gezogen.\par $P(rr)=\frac{3}{10}\cdot\frac29=\frac{6}{90}$\par $P(\text{gleiche Farbe})=\frac{6}{90}+\frac{42}{90}=\frac{48}{90}\approx 0,53$\par Pfad: malnehmen. Mehrere Pfade: addieren.",
     pfade([(r"$\frac{3}{10}$", "r"), (r"$\frac{7}{10}$", "b")], [[(r"$\frac29$", "rr"), (r"$\frac79$", "rb")], [(r"$\frac39$", "br"), (r"$\frac69$", "bb")]], W=5),
     r"\textbf{Gegenereignis:} mindestens eine rote $=1-P(bb)=1-\frac{42}{90}=\frac{48}{90}$. Bei \enquote{mindestens eins} ist das fast immer der kürzere Weg.",
     (r"4 rote, 6 blaue Kugeln, zweimal \textbf{mit} Zurücklegen. \par\smallskip $P(rr)=$ \luecke[1cm] \mal{} \luecke[1cm] = \luecke[1.2cm] \qquad $P(\text{genau eine rote})=2\,\cdot$ \luecke[1cm] \mal{} \luecke[1cm] = \luecke[1.2cm]", "0,4 · 0,4 = 0,16; 2 · 0,4 · 0,6 = 0,48"),
     [(r"Ein Würfel wird dreimal geworfen. Bestimme die Wahrscheinlichkeit für \enspace a) drei Sechsen \enspace b) keine Sechs \enspace c) mindestens eine Sechs.", r"a) $\frac{1}{216}$; b) $\frac{125}{216}\approx 0,579$; c) $\frac{91}{216}\approx 0,421$", 5),
      (r"Wie oft muss man mindestens würfeln, damit mit mehr als 90\,\% Wahrscheinlichkeit mindestens eine Sechs fällt?", r"$1-\left(\frac56\right)^n>0,9$; $n>\frac{\ln 0,1}{\ln(5/6)}\approx 12,6$: 13-mal", 5),
      (r"Warum ändert sich beim Ziehen ohne Zurücklegen der Nenner? Was ist auf der zweiten Stufe das Ganze?", "Das Ganze sind jetzt nur noch die übrigen 9 Kugeln.", 0)],
     checks=["R(3,10)*R(2,9)+R(7,10)*R(6,9)==R(48,90)", "1-R(5,6)**3==R(91,216)", "ab(log(.1)/log(5/6),12.63)", "ab(2*.4*.6,.48,1e-9)"])
H.et("Bedingte Wahrscheinlichkeit: neues Ganzes", "O", "Mit einer Bedingung schrumpft das Ganze. Du schaust nur noch in einen Teil des Streifens.",
     r"200 Jugendliche: 120 haben ein Haustier, 80 nicht. Von den 120 möchten 90 Tierarzt oder Tierärztin werden, von den 80 nur 10.\par Anteil unter allen: $\frac{100}{200}=0,5$\par Anteil unter denen \textbf{mit} Haustier: $\frac{90}{120}=0,75$\par $P_B(A)=\dfrac{P(A\cap B)}{P(B)}$",
     r"""\begin{tikzpicture}[font=\sffamily\small]\draw[line width=1pt] (0,1.4) rectangle (6,2.2);\draw[line width=1pt] (3.6,1.4)--(3.6,2.2);\node at (1.8,1.8) {120 mit};\node at (4.8,1.8) {80 ohne};
\draw[dashed] (0,1.4)--(0,0.8) (3.6,1.4)--(6,0.8);\fill[pattern=north east lines,pattern color=flaecheD!70] (0,0) rectangle (4.5,0.8);\draw[line width=1pt] (0,0) rectangle (6,0.8);\draw[line width=1pt] (4.5,0)--(4.5,0.8);
\node[fill=white,inner sep=1.5pt] at (2.25,0.4) {90};\node at (5.25,0.4) {30};\node at (3,-0.35) {neues Ganzes: 120};\end{tikzpicture}""",
     r"Achtung: $P_B(A)$ und $P_A(B)$ sind verschieden. Unter den 100 mit Berufswunsch haben $\frac{90}{100}=0,9$ ein Haustier.",
     (r"300 Personen, 60 Raucher, davon husten 24. Von den 240 anderen husten 36. \par\smallskip $P_{\text{raucht}}(\text{hustet})=$ \luecke[1cm] : \luecke[1cm] = \luecke[1.2cm] \qquad $P_{\text{hustet}}(\text{raucht})=$ \luecke[1cm] : \luecke[1cm] = \luecke[1.2cm]", "24 : 60 = 0,4; 24 : 60 = 0,4 (hier zufällig gleich, denn es husten auch genau 60)"),
     [(r"$P(A)=0,3$, $P_A(B)=0,8$, $P_{\overline A}(B)=0,1$. Bestimme $P(B)$ und $P_B(A)$.", r"$0,24+0,07=0,31$; $\frac{0,24}{0,31}\approx 0,774$", 5),
      (r"Ein Spamfilter erkennt 98\,\% der Spam-Mails. 3\,\% der normalen Mails sortiert er falsch aus. 40\,\% aller Mails sind Spam. Wie sicher ist eine aussortierte Mail wirklich Spam?", r"$\frac{0,392}{0,392+0,018}\approx 0,956$", 5),
      (r"Eine Schlagzeile sagt: \enquote{Die meisten Unfälle passieren in der Nähe der Wohnung.} Ist es dort gefährlicher? Welches Ganze fehlt?", "Man fährt dort auch am meisten. Man müsste die Unfälle pro gefahrenem Kilometer vergleichen.", 0)],
     checks=["ab(.24+.07,.31,1e-9)", "ab(.24/.31,.774,.001)", "ab(.4*.98/(.4*.98+.6*.03),.956,.001)", "R(24,60)==R(2,5)"])
H.et("Wachstum mit festem Anteil", "O", "Ändert sich ein Bestand immer um denselben Anteil seiner selbst, wächst oder fällt er exponentiell.",
     r"$f(t)=c\cdot e^{kt}$ hat die Ableitung $f'(t)=k\cdot f(t)$. Die Änderung ist immer der Anteil $k$ vom Bestand.\par Aus dem Faktor $q$ pro Schritt wird $k=\ln q$.\par Halbwertszeit: $e^{kt}=\frac12$, also $t=\dfrac{\ln\frac12}{k}$",
     graph(0, 10, 0, 100, [(lambda t: 100*exp(-log(2)/3*t), K1)], W=5.6, H=4.4, xt=[(3, "3"), (6, "6"), (9, "9")], yt=[(25, "25"), (50, "50"), (100, "100")], xl="t", yl="f", lines=[(0, 50, 3, 50, HL), (3, 0, 3, 50, HL), (0, 25, 6, 25, HL), (6, 0, 6, 25, HL)]),
     r"100 mg eines Wirkstoffs, Halbwertszeit 3 Stunden: $k=\dfrac{\ln 0,5}{3}\approx -0,231$, also $f(t)=100\cdot e^{-0,231t}$.",
     (r"Ein Bestand wächst pro Jahr um 5\,\%. \enspace $q=$ \luecke[1.2cm] , \enspace $k=\ln q\approx$ \luecke[1.4cm] \par\medskip Verdopplungszeit: $\ln 2:k\approx$ \luecke[1.2cm] Jahre", "1,05; 0,0488; etwa 14,2 Jahre"),
     [(r"Eine Bakterienkultur wächst von 400 auf 3200 in 6 Stunden. Bestimme $f(t)=400\cdot e^{kt}$ und die Verdopplungszeit.", r"Faktor 8 = $2^3$: Verdopplung alle 2 Stunden; $k=\frac{\ln 8}{6}\approx 0,347$", 5),
      (r"C-14 hat eine Halbwertszeit von etwa 5730 Jahren. In einem Holzstück sind noch 30\,\% vorhanden. Wie alt ist es?", r"$t=5730\cdot\frac{\ln 0,3}{\ln 0,5}\approx 9950$ Jahre", 5),
      (r"Vergleiche: Ein Bestand von 1000 wächst jährlich um 50 oder um 5\,\%. Wie groß ist der Unterschied nach 1 Jahr, wie groß nach 20 Jahren?", r"nach 1 Jahr kein Unterschied (1050); nach 20 Jahren 2000 gegen $1000\cdot 1,05^{20}\approx 2653$", 0)],
     checks=["ab(log(1.05),.0488,.0001)", "ab(log(2)/log(1.05),14.2,.02)", "ab(log(8)/6,.3466)", "ab(5730*log(.3)/log(.5),9952.8,1)", "ab(1000*1.05**20,2653.3,.1)", "ab(log(.5)/3,-.231,.001)"])
H.et("Anteile in der Stichprobe", "O", "Wie genau zeigt eine Stichprobe den wahren Anteil? Je größer sie ist, desto schmaler ist der Streifen.",
     r"Der wahre Anteil ist $p$. In einer Stichprobe vom Umfang $n$ schwankt der Anteil $h$ um $p$ mit\par $\sigma_h=\sqrt{\dfrac{p(1-p)}{n}}$\par Mit etwa 95\,\% liegt $h$ im \textbf{Prognoseintervall} \par $[p-1,96\,\sigma_h;\ p+1,96\,\sigma_h]$.",
     r"""\begin{tikzpicture}[font=\sffamily\small]\foreach \y/\n/\b in {2/100/2.45,1/400/1.22,0/1600/0.61} {\draw[line width=1.2pt] (3-\b,\y)--(3+\b,\y);\draw[line width=1.2pt] (3-\b,\y-0.15)--(3-\b,\y+0.15) (3+\b,\y-0.15)--(3+\b,\y+0.15);\fill (3,\y) circle (0.07);\node[left] at (0.4,\y) {$n=\n$};}
\draw[dashed] (3,-0.4)--(3,2.5) node[above] {$p=0,5$};\node[below] at (3,-0.4) {viermal so viele: halb so breit};\end{tikzpicture}""",
     r"$p=0,5$, $n=400$: $\sigma_h=\sqrt{0,25:400}=0,025$. Prognoseintervall: $0,5\pm 0,049$, also von 45,1\,\% bis 54,9\,\%.",
     (r"$p=0,2$, $n=1600$: \enspace $\sigma_h=\sqrt{0,16:1600}=$ \luecke[1.2cm] \par\medskip Intervall: $0,2\pm$ \luecke[1.4cm] , also von \luecke[1.4cm] bis \luecke[1.4cm]", "0,01; 0,0196; von 0,1804 bis 0,2196"),
     [(r"Eine Firma behauptet, 90\,\% ihrer Kunden seien zufrieden. Bei 225 Befragten sind es 190. Passt das?", r"$\sigma_h=\sqrt{\frac{0,09}{225}}=0,02$; Intervall 0,8608 bis 0,9392; $h\approx 0,844$ liegt außerhalb: Die Behauptung ist zweifelhaft.", 6),
      (r"Wie groß muss $n$ sein, damit das 95-Prozent-Intervall bei $p=0,5$ höchstens 0,02 nach jeder Seite reicht?", r"$1,96\cdot\frac{0,5}{\sqrt n}\le 0,02$, $\sqrt n\ge 49$, $n\ge 2401$", 5),
      (r"Eine Umfrage im Fußballstadion ergibt: 95\,\% mögen Fußball. Die Stichprobe war sehr groß. Warum hilft das nicht?", "Die Stichprobe ist nicht zufällig gewählt. Ihr Ganzes sind die Leute im Stadion, nicht alle Menschen.", 0)],
     checks=["ab(sqrt(.25/400),.025,1e-9)", "ab(1.96*.025,.049,1e-9)", "ab(sqrt(.16/1600),.01,1e-9)", "ab(sqrt(.09/225),.02,1e-9)", "ab(190/225,.844,.001)", "ab(.9-1.96*.02,.8608,1e-9)", "ab((1.96*.5/.02)**2,2401,1e-6)"])
H.fertig([("Anteile berechnen", r"$\frac56$ von 54", "45"), ("mit Prozenten rechnen", r"27 € sind 60\,\%, wie viel sind 100\,\%?", "45 €"), ("Faktoren nutzen", r"$-10\,\%$, dann $+10\,\%$", r"0,99, also 1 \% weniger"), ("Pfadregeln anwenden", "3 Münzwürfe, mindestens einmal Kopf", r"$\frac78$"),
          ("bedingte Wahrscheinlichkeiten finden", r"$P(A\cap B)=0,12$, $P(B)=0,3$: $P_B(A)$", "0,4"), ("Wachstum mit $e$ beschreiben", r"Halbwertszeit 10 Tage: $k$", r"$\frac{\ln 0,5}{10}\approx -0,0693$"), ("Prognoseintervalle berechnen", "$p=0,5$, $n=100$", "0,402 bis 0,598")])
