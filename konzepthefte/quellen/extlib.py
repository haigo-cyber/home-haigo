# Rahmen für die Extended-Hefte (Niveau 4): ein Konzept in neun oder zehn Etappen, von Klasse 1 bis zur Oberstufe
import os, pickle
from tipps import TIPP
os.environ["LEVEL"] = "4"
from heftlib import *
from math import exp, log, sqrt, pi, sin, cos, comb

STUFE = {"1": "Klasse 1/2", "3": "Klasse 3/4", "5": "Klasse 5/6", "7": "Klasse 7/8", "9": "Klasse 9/10", "O": "Oberstufe"}  # Richtwerte
PPC = []  # Rechnungen aus pp(), et() übernimmt sie in die Prüfung


def pp(text, aufg, n=3):
    """Päckchen in n Spalten. Lösung steht in geschweiften Klammern: "7 + {3} = 10". Gleichungen ohne Einheiten werden mitgeprüft."""
    z, l = [], []
    for i, a in enumerate(aufg):
        lab = "abcdefgh"[i] + ")~"
        z.append(r"\makebox[%.3f\linewidth][l]{%s}" % (0.99 / n, lab + re.sub(r"\{([^{}]*)\}", lambda q: r"\luecke[%.1fcm]" % (1.0 + 0.12 * max(0, len(q.group(1)) - 2)), a)))
        l.append(lab + ", ".join(re.findall(r"\{([^{}]*)\}", a)))
        t = re.sub(r"[{}]", "", a).replace("·", "*").replace(" : ", "/").replace("−", "-").replace(",", ".")
        if "=" in t and re.fullmatch(r"[\d\s=+\-*/.]+", t): PPC.append(t)
    zeilen = [r"\hfill ".join(z[i:i + n]) for i in range(0, len(z), n)]
    return (text + "".join(r"\par\vspace{2.5mm}\noindent " + q for q in zeilen) + r"\par\vspace{2.5mm}", "; ".join(l), 0)


def m(s):
    """$...$: Dezimalkomma setzen, Leerzeichen um Rechenzeichen entfernen (sonst greift der Umbruchschutz von build)"""
    if re.search(r"[\x00-\x08\x0b-\x1f\t]", s): raise ValueError("Steuerzeichen (fehlendes r vor der Zeichenkette?): " + s[:80])
    def f(g):
        t = g.group(1)
        t = re.sub(r"(?<=\d),(?=\d)", "{,}", t)
        t = t.replace(", ", r",\;")
        t = re.sub(r"(?:(?<!\\) )?([=+\-<>]) ?", r"\1", t)
        t = t.replace("°", r"^{\circ}")
        t = t.replace("|-", "|{-}").replace("(-", "({-}").replace("[-", "[{-}")
        return "$" + t + "$"
    s = re.sub(r"(?<=[ }])([a-h])\) (?=[$\w\\−])", r"\1)~", s)
    return _abstand(re.sub(r"(?<![^\\]\\)\$([^$]+)\$", f, s))


LEER = r"\rule{0pt}{5mm}\hspace{9mm}{}"  # Platz zum Hineinschreiben
def _abstand(s):
    """Rechenzeichen am Rand einer Formel neben einem Schreibkästchen: Abstand wie im Inneren"""
    s = re.sub(r"(?<=[\w)}])(\+|-|\\cdot|\\pm|=)\$(?=\s*\\(?:luecke|K\b))", r"\1{}$", s)
    return re.sub(r"(\\luecke\[[^\]]*\] ?)\$(\+|-|\\cdot|\\pm)(?=[\w(\\$])", r"\1${}\2", s)
def _z(z): return r"\\".join(str(q) if str(q).strip("\\ ") else LEER for q in z)
def V(*z): return r"$\begin{pmatrix}" + _z(z) + r"\end{pmatrix}$"
def v(*z): return r"\begin{pmatrix}" + _z(z) + r"\end{pmatrix}"

RESTKARO = r"""
\AtBeginEnvironment{pmatrix}{\renewcommand{\arraystretch}{1}}
\newlength{\rkh}
\renewcommand{\kfeld}[1]{\par\noindent\begin{tikzpicture}\draw[black!42,line width=0.35pt,step=5mm] (0,0) grid ({floor((\linewidth+1pt)/0.5cm)*0.5cm-0.5cm},#1cm);\draw[black!65,line width=0.6pt] (0,0) rectangle ({floor((\linewidth+1pt)/0.5cm)*0.5cm-0.5cm},#1cm);\end{tikzpicture}\par}
\newsavebox{\abox}\newlength{\abh}\newlength{\frei}
\newcommand{\weit}{\normallineskiplimit=3pt \normallineskip=5pt \fontsize{13}{18}\selectfont}
\newcommand{\kind}{\normallineskiplimit=3pt \normallineskip=5pt \fontsize{14.4}{21}\selectfont}
\newcommand{\eng}{\normallineskiplimit=0pt \normallineskip=1pt \fontsize{13}{18}\selectfont}
\newcommand{\messen}{\par\penalty10000\ifdim\pagegoal=\maxdimen \setlength{\frei}{\textheight}\else\setlength{\frei}{\dimexpr\pagegoal-\pagetotal\relax}\fi}
% \aufgabe{Text}{Karohöhe in cm, 0 = keine}: Karos schrumpfen bis 3 cm, damit die Seite voll wird; sonst neue Seite
\newcommand{\aufgabe}[2]{\par\medskip\sbox{\abox}{\begin{minipage}{\linewidth}#1\end{minipage}}\setlength{\abh}{\dimexpr\ht\abox+\dp\abox+6mm\relax}%
  \messen\pgfmathsetmacro{\karo}{#2}%
  \ifdim\dimexpr\abh+30mm\relax>\frei\relax \newpage
  \else\ifdim\dimexpr\abh+\karo cm\relax>\frei\relax \pgfmathsetmacro{\karo}{max(3,floor((\frei-\abh)/14.2264pt)*0.5)}\fi\fi
  \noindent\usebox{\abox}\par\ifdim\karo pt>0pt\relax\nopagebreak\smallskip\kfeld{\karo}\fi}
\newcommand{\restkaro}[1][12]{\par\smallskip\penalty10000\begingroup
  \ifdim\pagegoal=\maxdimen \setlength{\rkh}{0pt}\else\setlength{\rkh}{\dimexpr\pagegoal-\pagetotal-5mm\relax}\fi
  \ifdim\rkh>#1cm\relax \setlength{\rkh}{#1cm}\fi
  \ifdim\rkh>14mm\relax \pgfmathsetmacro{\rk}{floor(\rkh/14.2264pt)*0.5}\kfeld{\rk}\fi\endgroup}
"""


def gross(bild, f=1.9): return r"\scalebox{%s}{%s}" % (f, bild)


class Ext(Heft):
    def __init__(s, nr, key, titel, untertitel, bild, zeile, ziel, idee):
        super().__init__(nr, key, 4, titel, untertitel, m(bild), zeile)
        s.P[0] = s.P[0].replace(r"\begin{document}", RESTKARO + r"\begin{document}")
        s.wege, s.checks, s.idee, s.check_zeilen = [], [], idee, []
        s.lehrer(m(r"\textbf{Ziel.} " + ziel + r"""\par\smallskip
\textbf{Aufbau.} Neun oder zehn Etappen führen von Klasse 1 bis zur Oberstufe. Jede Etappe hat eine Erklärung mit Bild, ein Beispiel mit Rechenweg, eine geführte Aufgabe (\enquote{Jetzt du}) und Aufgaben zum Üben. Die Klassenangaben sind Richtwerte.""" + (r" Vor Etappen mit Vektoren und Gleichungssystemen stehen Seiten zum \textbf{langsamen Anfangen}: mit Bildern, kleinen Zahlen und zuerst in der Ebene. Wer schon sicher ist, überspringt sie." if nr in (6, 8, 9) else "") + r"""\par\smallskip
\textbf{Einsatz.} Als roter Faden durch die ganze Schulzeit. Jedes Kind steigt bei der Etappe ein, die zu ihm passt. Wer in der Oberstufe hängt, geht so weit zurück, bis es wieder sicher ist. In den Etappen für Klasse 1 und 2 liest eine erwachsene Person den Text vor. Welche Etappe im Grund- oder Leistungskurs gebraucht wird, richtet sich nach dem eigenen Lehrplan.\par\smallskip
\textbf{Hilfsmittel.} Ein Taschenrechner ist nur bei Aufgaben mit gerundeten Ergebnissen (≈) nötig. Zeitbedarf: etwa eine Unterrichtsstunde je Etappe."""))
        s.P.append("@@WEG@@")

    def et(s, titel, stufe, kern, text, bild, bsp, du, tasks, merk=None, quer=False, checks=(), rest=15, langsam=()):
        """kern: ein Satz für den Wegweiser; du: (Aufgabe, Lösung); tasks: [(Aufgabe, Lösung, Karohöhe in cm)], letzte Aufgabe füllt die Seite; langsam: Einstiegsseiten aus langsam.py"""
        text, bsp, du = lesbar(text), lesbar(bsp), (lesbar(du[0]), lesbar(du[1])); tasks = [(lesbar(t), lesbar(l), h) for t, l, h in tasks]
        s.checks += [(len(s.inh) + 1, c) for c in PPC]; PPC.clear()
        klein = stufe in "13"
        n = len(s.inh) + 1; lab = "%s%d" % (s.key, n); name = "Etappe %d" % n
        s.inh.append(("%s – %s" % (name, m(titel)), lab)); s.order.append(name); s.cur, s.lab = name, lab
        s.wege.append((n, STUFE[stufe], m(titel), m(kern), lab))
        for k in langsam:
            import langsam as einstieg
            t, rumpf, l = einstieg.seite(k)
            s.P.append(r"\eng\label{lang-%s}\schritt{Etappe %d \enspace·\enspace Langsam anfangen}{%s}{}" % (k, n, t) + rumpf + r"\newpage")
            s.lab = "lang-" + k; s.sol("Langsam anfangen", l); s.lab = lab
        if langsam and n == 7: s.checks += [(n, c) for c in einstieg.PRUEF]
        s.P.append((r"\kind" if klein else r"\weit") + r"\label{%s}\schritt{Etappe %d \enspace·\enspace %s}{%s}{\niveau{4}}" % (lab, n, STUFE[stufe], m(titel)))
        s.P.append(m(r"{\large %s}\par\medskip" % kern))
        s.P.append(m(erklaer2(text, bild) if quer else erklaer(text, bild, lw="0.50")))
        s.P.append(m(r"\begin{tcolorbox}[enhanced,colback=white,colframe=flaecheD!70,arc=2mm,boxrule=0.8pt,left=4mm,right=4mm,top=2mm,bottom=2mm]\textbf{\color{flaecheD}Beispiel}\enspace " + bsp + r"\end{tcolorbox}"))
        if merk: s.P.append(m(r"\begin{merke}" + merk + r"\end{merke}"))
        s.P.append(m(r"\begin{jetztdu}" + du[0] + r"\end{jetztdu}")); s.sol("Jetzt du", m(du[1]))
        for i, (t, l, h) in enumerate(tasks):
            nt, tipp = TIPP.get("%s.%d" % (s.nr, n), (0, ""))
            if nt == i + 1: t += r"\par\smallskip{\small\color{black!75}\textbf{Tipp}\enspace " + lesbar(tipp) + r"\par}"
            s.P.append(r"\aufgabe{" + m(r"\aufg{%d}%s" % (i + 1, t)) + "}{%s}" % h)
            lab2 = "%s-%d" % (lab, i + 1); s.P[-1] = s.P[-1].replace(r"\aufg{", r"\label{%s}\aufg{" % lab2, 1)
            s.lab = lab2; s.sol("%d)" % (i + 1), m(l))
        s.P.append(r"\restkaro[%s]\newpage" % rest)
        s.checks += [(n, c) for c in checks]

    def fertig(s, zeilen):
        """zeilen: [(Ich kann, Prüfaufgabe, Lösung)] je Etappe eine"""
        rows = []
        lab = s.key + "sc"; s.inh.append(("Selbstcheck", lab)); s.order.append("Selbstcheck"); s.cur, s.lab = "Selbstcheck", lab
        for i, (k, a, l) in enumerate(zeilen):
            rows.append(m(r"%d & %s & %s & %s & %s \\[1mm]\hline" % (i + 1, k, (r"\rule[-5.5mm]{0pt}{14mm}" if "frac" in a else "") + lesbar(a), SMILEYS, r"S.\,\pageref{%s}" % s.wege[i][4]))); s.sol("%d)" % (i + 1), m(lesbar(l)))
        s.P.append(r"\eng\label{%s}\schritt{Zum Schluss}{Selbstcheck}{\niveau{4}}{\large Löse die Prüfaufgabe auf einem Blatt. Kreuze dann an, wie sicher du bist. Noch nicht sicher? Dann geh zurück zur Etappe.}\par\medskip" % lab + r"""{\renewcommand{\arraystretch}{1.5}\begin{tabular}{|c|>{\raggedright\arraybackslash}p{4.5cm}|>{\raggedright\arraybackslash}p{4.6cm}|c|c|}\hline
 & \textbf{Ich kann …} & \textbf{Prüfaufgabe} & \textbf{\small sicher \enspace fast \enspace noch nicht} & \textbf{\small zurück}\\\hline
""" + "\n".join(rows) + r"\end{tabular}}\newpage")
        weg = r"""\thispagestyle{info}\section*{\sffamily\color{navy}Der Weg: von Klasse 1 bis zur Oberstufe}
""" + m(s.idee) + r"\par\medskip{\fontsize{11}{14}\selectfont\renewcommand{\arraystretch}{1.3}\begin{tabular}{|c|p{2.2cm}|>{\raggedright\arraybackslash}p{11.1cm}|c|}\hline & & \textbf{So taucht das Konzept auf} & \textbf{Seite}\\\hline " + "\n".join(
            r"\nummer{%d} & %s & \textbf{%s}\newline %s & \pageref{%s}\\\hline" % w for w in s.wege) + r"\end{tabular}}" + qr_box("Dort kannst du die Grundidee dieses Hefts mit eigenen Zahlen ausprobieren.") + r"\newpage"
        s.P[s.P.index("@@WEG@@")] = weg
        if os.environ.get("PRUEF"): s.pruefen()
        if os.environ.get("GESAMT"):  # Bausteine für gesamt.py ablegen statt ein Heft zu bauen
            with open("teil%s.pkl" % s.nr, "wb") as f:
                pickle.dump(dict(nr=s.nr, key=s.key, titel=s.titel, wege=s.wege, seiten=s.P[s.P.index(weg):], L=[(k, s.L[k]) for k in s.order if k in s.L]), f)
            return
        s.finish()

    def pruefen(s):
        import sympy as sp
        ns = {k: getattr(sp, k) for k in dir(sp) if not k.startswith("_")}
        ns.update({c: sp.Symbol(c) for c in "abcdhkmnpqrstuvxyz"})
        ns.update(ab=lambda p, q, t=0.006: abs(float(p) - float(q)) <= t, C=sp.binomial,
                  bv=lambda n, p, k: sp.binomial(n, k) * p ** k * (1 - p) ** (n - k),
                  M=lambda *z: sp.Matrix(z), R=sp.Rational, phi=lambda z: 0.5 * (1 + float(sp.erf(z / sp.sqrt(2)))))
        ok = 0
        for n, c in s.checks:
            try:
                if re.fullmatch(r"[\d\s=+\-*/.]+", c) and "==" not in c:
                    w = [sp.nsimplify(sp.sympify(u, rational=True)) for u in c.split("=")]; r = all(u == w[0] for u in w)
                else: r = eval(c, ns)
            except Exception as e: r = repr(e)
            if r is True or r == True: ok += 1
            else: print("!! FALSCH Heft %s Etappe %d: %s -> %s" % (s.nr, n, c, r), file=sys.stderr)
        print("Heft %s: %d von %d Rechnungen bestätigt" % (s.nr, ok, len(s.checks)), file=sys.stderr)


# ------------------------------------------------------------------ Bilder
def graph(xmin, xmax, ymin, ymax, curves=(), W=7.0, H=5.0, fl=(), rects=(), pts=(), lines=(), labs=(), xt=None, yt=None, xl="x", yl="y", grid=True):
    """curves [(f, stil)], fl [(f, g, a, b)] schraffiert, rects [(x0, x1, h)], pts [(x, y, lab, pos)], lines [(x0,y0,x1,y1,stil)], labs [(x,y,text)], xt/yt: [(wert, text)]"""
    ux, uy = W / (xmax - xmin), H / (ymax - ymin)
    X = lambda x: (x - xmin) * ux
    Y = lambda y: (y - ymin) * uy
    t = [r"\begin{tikzpicture}[font=\sffamily\small]"]
    xt = [(i, nz(i)) for i in range(int(xmin), int(xmax) + 1) if i] if xt is None else xt
    yt = [(i, nz(i)) for i in range(int(ymin), int(ymax) + 1) if i] if yt is None else yt
    if grid:
        for x, _ in xt: t.append(r"\draw[black!25,line width=0.4pt] (%.3f,0) -- (%.3f,%.3f);" % (X(x), X(x), H))
        for y, _ in yt: t.append(r"\draw[black!25,line width=0.4pt] (0,%.3f) -- (%.3f,%.3f);" % (Y(y), W, Y(y)))
    N = 60
    for f, g, a, b in fl:
        xs = [a + (b - a) * i / N for i in range(N + 1)]
        t.append(r"\fill[pattern=north east lines,pattern color=flaecheD!70] " + " -- ".join("(%.3f,%.3f)" % (X(x), Y(f(x))) for x in xs) + " -- " + " -- ".join("(%.3f,%.3f)" % (X(x), Y(g(x))) for x in reversed(xs)) + " -- cycle;")
    for x0, x1, h in rects:
        t.append(r"\filldraw[fill=stueckC,draw=black,line width=0.7pt] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (X(x0), Y(0), X(x1), Y(h)))
    ax, ay = Y(max(ymin, min(0, ymax))), X(max(xmin, min(0, xmax)))
    t.append(r"\draw[black,line width=0.9pt,-{Latex[length=2.2mm]}] (-0.1,%.3f) -- (%.3f,%.3f) node[right] {$%s$};" % (ax, W + 0.35, ax, xl))
    t.append(r"\draw[black,line width=0.9pt,-{Latex[length=2.2mm]}] (%.3f,-0.1) -- (%.3f,%.3f) node[above] {$%s$};" % (ay, ay, H + 0.35, yl))
    for x, l in xt: t.append(r"\draw (%.3f,%.3f) -- ++(0,-0.08) node[below,inner sep=1.5pt,fill=white,fill opacity=0.8,text opacity=1] {\footnotesize %s};" % (X(x), ax, l))
    for y, l in yt: t.append(r"\draw (%.3f,%.3f) -- ++(-0.08,0) node[left,inner sep=1.5pt,fill=white,fill opacity=0.8,text opacity=1] {\footnotesize %s};" % (ay, Y(y), l))
    for f, st in curves:
        seg = []; n = 160
        def out():
            if len(seg) > 1: t.append(r"\draw[%s] " % st + " -- ".join(seg) + ";")
        for i in range(n + 1):
            x = xmin + (xmax - xmin) * i / n
            try: y = f(x)
            except Exception: y = None
            if y is not None and ymin - 1e-9 <= y <= ymax + 1e-9: seg.append("(%.3f,%.3f)" % (X(x), Y(y)))
            else: out(); seg = []
        out()
    for x0, y0, x1, y1, st in lines: t.append(r"\draw[%s] (%.3f,%.3f) -- (%.3f,%.3f);" % (st, X(x0), Y(y0), X(x1), Y(y1)))
    for p in pts:
        t.append(r"\fill[black] (%.3f,%.3f) circle (0.075);" % (X(p[0]), Y(p[1])))
        if p[2]: t.append(r"\node[%s,inner sep=3pt] at (%.3f,%.3f) {%s};" % (p[3] if len(p) > 3 else "above right", X(p[0]), Y(p[1]), p[2]))
    for x, y, l in labs: t.append(r"\node[fill=white,inner sep=1.5pt] at (%.3f,%.3f) {%s};" % (X(x), Y(y), l))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))

K1 = "breiteD,line width=1.5pt"
K2 = "restD,line width=1.3pt,dashed"
K3 = "hoeheD,line width=1.3pt,dash dot"
HL = "black!70,line width=0.8pt,dashed"


def raum(pts=(), vecs=(), poly=(), lines=(), n=5, u=0.75, L=None):
    """Schrägbild: x nach vorn, y nach rechts, z nach oben. pts [(x,y,z,lab,pos)], vecs [(p,q,lab)], poly [[p..]], lines [(p,q)]"""
    L = L or (n, n, n)
    P = lambda p: "(%.3f,%.3f)" % ((p[1] - 0.5 * p[0]) * u, (p[2] - 0.35 * p[0]) * u)
    t = [r"\begin{tikzpicture}[font=\sffamily\small]"]
    for q, lab, pos in (((L[0] + .7, 0, 0), "x", "left"), ((0, L[1] + .7, 0), "y", "right"), ((0, 0, L[2] + .7), "z", "above")):
        t.append(r"\draw[black,line width=0.9pt,-{Latex[length=2.2mm]}] (0,0) -- %s node[%s] {$%s$};" % (P(q), pos, lab))
    for i in range(1, L[0] + 1): t.append(r"\draw %s -- ++(0.08,-0.08);" % P((i, 0, 0)))
    for i in range(1, L[1] + 1): t.append(r"\draw %s -- ++(0,-0.1);" % P((0, i, 0)))
    for i in range(1, L[2] + 1): t.append(r"\draw %s -- ++(-0.1,0);" % P((0, 0, i)))
    for pl in poly: t.append(r"\filldraw[fill=stueckA,fill opacity=0.7,draw=breiteD,line width=1pt] " + " -- ".join(P(p) for p in pl) + " -- cycle;")
    for p, q in lines: t.append(r"\draw[%s] %s -- %s;" % (HL, P(p), P(q)))
    for p, q, lab in vecs: t.append(r"\draw[hoeheD,line width=1.5pt,-{Latex[length=2.8mm]}] %s -- %s node[midway,above,inner sep=3pt] {%s};" % (P(p), P(q), lab))
    for p in pts: t.append(r"\fill %s circle (0.075) node[%s] {%s};" % (P(p[:3]), p[4] if len(p) > 4 else "right", p[3]))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def pfade(p1, sub, W=6.2, dy=1.0):
    """Zweistufiger Baum. p1 [(p, name)], sub [[(p, name)], ...]"""
    n = sum(len(s) for s in sub); t = [r"\begin{tikzpicture}[font=\sffamily\small]"]
    y = 0; ys = []
    for s_ in sub: ys.append([-(y + i) * dy for i in range(len(s_))]); y += len(s_)
    y0 = sum(sum(q) for q in ys) / n
    st = r"fill=white,inner sep=1.5pt,font=\sffamily\%s" % ("large" if any("frac" in p for p, _ in p1) else "footnotesize")
    for (p, a), yy, s_ in zip(p1, ys, sub):
        ym = sum(yy) / len(yy)
        t.append(r"\draw[line width=0.9pt] (0,%.2f) -- node[%s] {%s} (%.2f,%.2f);" % (y0, st, p, W * 0.42, ym))
        for yk, (q, b) in zip(yy, s_):
            t.append(r"\draw[line width=0.9pt] (%.2f,%.2f) -- node[pos=0.68,%s] {%s} (%.2f,%.2f) node[right] {%s};" % (W * 0.42 + 0.45, ym, st, q, W, yk, b))
        t.append(r"\node[circle,draw,fill=white,inner sep=2pt,minimum size=7mm] at (%.2f,%.2f) {%s};" % (W * 0.42 + 0.1, ym, a))
    t.append(r"\fill (0,%.2f) circle (0.07);" % y0)
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def rk(hs, bs, cells, W=7.0, H=3.2, fs=r"\large", hh=None, bb=None):
    """Malkreuz als Rechteck: hs Höhen links, bs Breiten oben, cells[zeile][spalte]"""
    hh = hh or [1.5] + [1] * (len(hs) - 1); bb = bb or [1.5] + [1] * (len(bs) - 1)
    return rect([{"lab": h, "h": q} for h, q in zip(hs, hh)], [{"lab": b, "w": q, "cells": [z[i] for z in cells]} for i, (b, q) in enumerate(zip(bs, bb))], W=W, H=H, fs=fs, minw=1.3, minh=0.9)


def staebe(vals, W=7.0, H=3.6, hl=(), xl="k", yt=(), marks=()):
    """Säulendiagramm einer Verteilung: vals [(k, p)]"""
    mx = max(p for _, p in vals) * 1.1; u = W / len(vals)
    t = [r"\begin{tikzpicture}[font=\sffamily\footnotesize]"]
    for y, l in yt: t.append(r"\draw[black!30] (0,%.3f) -- (%.3f,%.3f); \node[left] at (0,%.3f) {%s};" % (y / mx * H, W, y / mx * H, y / mx * H, l))
    for i, (k, p) in enumerate(vals):
        t.append(r"\filldraw[%s,draw=black,line width=0.6pt] (%.3f,0) rectangle (%.3f,%.3f);" % ("pattern=north east lines,pattern color=flaecheD" if k in hl else "fill=stueckA", (i + .1) * u, (i + .9) * u, p / mx * H))
        if len(vals) <= 13 or k % 5 == 0: t.append(r"\node[below] at (%.3f,0) {%s};" % ((i + .5) * u, k))
    t.append(r"\draw[line width=0.9pt,-{Latex[length=2mm]}] (0,0) -- (%.3f,0) node[right] {$%s$}; \draw[line width=0.9pt,-{Latex[length=2mm]}] (0,0) -- (0,%.3f) node[above] {$P$};" % (W + .3, xl, H + .3))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))
def bin_(n, p, k): return comb(n, k) * p ** k * (1 - p) ** (n - k)
