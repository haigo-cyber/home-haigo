# Gemeinsames Grundgerüst für die Konzepthefte (Seifferts Unterrichtsmedien)
# Umsetzung der Gutachten: S/W-tauglich (Position statt Farbe, Zahlen schwarz, Rest schraffiert),
# Ränder für Lochung und Kopierer, keine Silbentrennung, Flattersatz, große Schreibkästchen,
# dunklere Karos auf ganze Karos gerundet, Niveaupunkte statt Klassen, Impressum, Lehrkrafthinweise,
# Lösungen einzeilig mit Seitenverweis.
import math, re, random, os

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = open(os.path.join(HERE, "logo.tex"), encoding="utf-8").read()
CFG = {"nr": "1", "key": "krd"}
BASEURL = "https://haigo-cyber.github.io/home-haigo/mathe-werkzeuge.html#"
URL = BASEURL + "krd"
def set_heft(nr, key):
    global URL
    CFG["nr"] = str(nr); CFG["key"] = key; URL = BASEURL + key
def url(): return BASEURL + CFG["key"]
def NR(): return CFG["nr"]
JAHR = "2026"
# Ausgaben: seiffert (Stammausgabe), evt (Arbeitskopie EvT), eduki (Verkaufsausgabe)
AUS = os.environ.get("AUSGABE", "seiffert")
SUFFIX = {"seiffert": "", "evt": "_EvT", "eduki": "_eduki"}[AUS]
SCHULE = "Elisabeth-von-Thüringen-Gymnasium Köln"
FUSS = {"seiffert": "© " + JAHR + " Seifferts Unterrichtsmedien · Kopiervorlage für den eigenen Unterricht",
        "evt": "© " + JAHR + " Heiko Seiffert · Arbeitskopie für das " + SCHULE,
        "eduki": "© " + JAHR + " Heiko Seiffert, Seifferts Unterrichtsmedien · erworben über eduki"}[AUS]
# EvT-Logo: Datei evt-logo.png (oder .pdf) im Ordner ablegen; sonst erscheint eine Wortmarke
EVTLOGO = r"\IfFileExists{evt-logo.pdf}{\includegraphics[height=#1]{evt-logo.pdf}}{\IfFileExists{evt-logo.png}{\includegraphics[height=#1]{evt-logo.png}}{\tikz\node[draw=navy,line width=1pt,rounded corners=1.5mm,minimum height=#1,inner xsep=2mm,font=\sffamily\bfseries,text=navy]{EvT};}}"

def de(x, p=None):
    if p is None: s = ("%.3f" % x).rstrip("0").rstrip(".")
    else: s = ("%." + str(p) + "f") % x
    return s.replace(".", ",")

def dez(n, p):
    """ganze Zahl n mit p Nachkommastellen, Nullen am Ende weg"""
    if p == 0: return str(n)
    neg = n < 0; n = abs(n)
    s = str(n).rjust(p + 1, "0"); a, b = s[:-p], s[-p:].rstrip("0")
    return ("−" if neg else "") + a + ("," + b if b else "")

def dezf(n, p):
    """mit festen Nachkommastellen (für Geld)"""
    s = str(n).rjust(p + 1, "0"); return s[:-p] + "," + s[-p:]

SQ = r"x\textsuperscript{2}"
def cx(c, v): return v if c == 1 else "%d%s" % (c, v)
def poly(a2, a1, a0, var="x"):
    sq = var + r"\textsuperscript{2}"
    t = []
    for c, v in ((a2, sq), (a1, var), (a0, "")):
        if not c: continue
        s = (cx(abs(c), v) if v else str(abs(c)))
        if not t: t.append(("−" if c < 0 else "") + s)
        else: t.append(("− " if c < 0 else "+ ") + s)
    return " ".join(t) if t else "0"

ABC = "abcdefghijklmnopqrstuvwxyz"

BF = float(os.environ.get("BF", "0.62"))
def B(n=2, w=None):
    """Schreibkästchen: Breite nach erwarteter Zeichenzahl (≥ 7 mm je Zeichen)"""
    if w is None: w = max(0.95, BF * n + 0.35)
    return r"\luecke[%.2fcm]" % w

def stuecke(A, m):
    Q = A // m; s = str(Q); out = []; rem = A
    for i, d in enumerate(s):
        d = int(d); e = len(s) - 1 - i
        if d: w = d * 10 ** e; rem -= m * w; out.append((w, m * w, rem))
    return out

def mb(s):
    """Formeln nicht umbrechen: jede Teilrechnung in \\mbox"""
    out = []
    for p in s.split("; "):
        out.append(", ".join((r"\mbox{%s}" % q) if len(q) < 45 and len(re.findall(r"(?<!\\)\b[A-Za-zÄÖÜäöüß]{3,}", q)) < 3 else q for q in p.split(", ")))
    return "; ".join(out)

# ---------------------------------------------------------------- Bilder
def rect(rows, cols, rest=None, total=None, out=None, hq=False, W=8.6, H=3.0, minw=1.2, minh=1.0, fs=r"\large", lo=None):
    """Rechteck: Höhe links, Breite oben, Fläche innen, Rest schraffiert (positionsgebunden, S/W-tauglich)"""
    lo = lo if lo is not None else (0.62 if "huge" in fs else 0.45)
    items = [("c", c) for c in cols] + ([("r", rest)] if rest else [])
    U = sum(it[1]["w"] for it in items) or 1
    px = [max(minw, it[1]["w"] / U * W) for it in items]
    for _ in range(4):
        s = sum(px)
        if s <= W + 1e-6: break
        big = [x > minw + 1e-6 for x in px]; bs = sum(x - minw for x, b in zip(px, big) if b)
        if bs <= 0: break
        ex = s - W; px = [x - (x - minw) * min(1, ex / bs) if b else x for x, b in zip(px, big)]
    HU = sum(r["h"] for r in rows)
    ph = [max(minh, r["h"] / HU * H) for r in rows]
    if sum(ph) > H:
        big = [x > minh for x in ph]; bs = sum(x - minh for x, b in zip(ph, big) if b); ex = sum(ph) - H
        if bs > 0: ph = [x - (x - minh) * min(1, ex / bs) if b else x for x, b in zip(ph, big)]
    TH = sum(ph)
    t = [r"\begin{tikzpicture}[font=\sffamily\bfseries]"]
    x = 0.0
    fills = ["stueckA", "stueckB", "stueckC", "stueckD"]
    for i, (kind, it) in enumerate(items):
        w = px[i]
        if kind == "c":
            y = TH
            for j, r in enumerate(rows):
                cell = (it.get("cells") or [""] * len(rows))[j]
                t.append(r"\filldraw[fill=%s,draw=black,line width=1pt] (%.3f,%.3f) rectangle (%.3f,%.3f);" % (it.get("fill", fills[i % 4]), x, y - ph[j], x + w, y))
                if cell: t.append(r"\node[text=black] at (%.3f,%.3f) {%s %s};" % (x + w / 2, y - ph[j] / 2, fs, cell))
                y -= ph[j]
            if it.get("hl"): t.append(r"\draw[line width=2.6pt,black] (%.3f,0) rectangle (%.3f,%.3f);" % (x, x + w, TH))
            t.append(r"\node[text=breiteD] at (%.3f,%.3f) {%s %s};" % (x + w / 2, TH + lo, fs, it["lab"]))
        else:
            t.append(r"\fill[pattern=north east lines,pattern color=black!35] (%.3f,0) rectangle (%.3f,%.3f);" % (x, x + w, TH))
            t.append(r"\draw[black!70,dashed,line width=1pt] (%.3f,0) rectangle (%.3f,%.3f);" % (x, x + w, TH))
            if it.get("lab"): t.append(r"\node[fill=white,inner sep=2pt,text=black] at (%.3f,%.3f) {%s %s};" % (x + w / 2, TH / 2, fs, it["lab"]))
            t.append(r"\node[text=black!70] at (%.3f,%.3f) {%s %s};" % (x + w / 2, TH + lo, fs, it.get("q", "?")))
        x += w
    y = TH
    for j, r in enumerate(rows):
        lab = "?" if hq else r["lab"]
        t.append(r"\node[anchor=east,text=%s] at (-0.2,%.3f) {%s %s};" % ("black!70" if hq else "hoeheD", y - ph[j] / 2, fs, lab))
        if len(rows) > 1: t.append(r"\draw[hoeheD,line width=1.6pt] (-0.1,%.3f) -- (-0.1,%.3f);" % (y - 0.05, y - ph[j] + 0.05))
        y -= ph[j]
    if out:
        t.append(r"\fill[pattern=crosshatch,pattern color=black!60] (%.3f,0) rectangle (%.3f,0.5);" % (x + 0.45, x + 0.95))
        t.append(r"\draw[black,line width=1pt] (%.3f,0) rectangle (%.3f,0.5);" % (x + 0.45, x + 0.95))
        t.append(r"\node[text=restD,anchor=south] at (%.3f,0.55) {\bfseries %s};" % (x + 0.7, out))
    if total:
        t.append(r"\draw[breiteD,line width=1.4pt] (0,-0.12) -- (0,-0.3) -- (%.3f,-0.3) -- (%.3f,-0.12);" % (x, x))
        t.append(r"\node[text=breiteD,anchor=north] at (%.3f,-0.38) {%s %s};" % (x / 2, fs, total))
    t.append(r"\end{tikzpicture}")
    return r"\adjustbox{max width=\linewidth}{" + "\n".join(t) + "}"

def grid(c, r, wlab=None, hlab=None, u=0.6, fill="stueckA", flab=None, fl_inside=True):
    t = [r"\begin{tikzpicture}[font=\sffamily\bfseries]"]
    t.append(r"\filldraw[fill=%s,draw=black,line width=1pt] (0,0) rectangle (%.3f,%.3f);" % (fill, c * u, r * u))
    t.append(r"\draw[black!65,line width=0.5pt,step=%.3f] (0,0) grid (%.3f,%.3f);" % (u, c * u, r * u))
    t.append(r"\draw[black,line width=1pt] (0,0) rectangle (%.3f,%.3f);" % (c * u, r * u))
    if wlab is not None: t.append(r"\node[text=breiteD] at (%.3f,%.3f) {\large %s};" % (c * u / 2, r * u + 0.4, wlab))
    if hlab is not None: t.append(r"\node[text=hoeheD,anchor=east] at (-0.15,%.3f) {\large %s};" % (r * u / 2, hlab))
    if flab: t.append(r"\node[fill=white,draw=black,inner sep=2.5pt,rounded corners=1pt] at (%.3f,%.3f) {\large %s};" % (c * u / 2, r * u / 2, flab))
    t.append(r"\end{tikzpicture}")
    return r"\adjustbox{max width=\linewidth}{" + "\n".join(t) + "}"

def kfeld(h, w=None):
    """Rechenkaros 5 mm, auf ganze Karos gerundet, kopierfest"""
    h = max(1.0, round(h * 2) / 2)
    if w is None: return r"\kfeld{%.1f}" % h
    w = math.floor(w * 2) / 2
    return r"\begin{tikzpicture}\draw[black!42,line width=0.35pt,step=5mm] (0,0) grid (%.1f,%.1f);\draw[black!65,line width=0.6pt] (0,0) rectangle (%.1f,%.1f);\end{tikzpicture}" % (w, h, w, h)

def table(rows, dec=False, blank_rows=0, total=None, p=2):
    if dec:
        spec = r"|c|r@{,}l|r@{,}l|r@{,}l|"
        def cell(v):
            if v is None: return r"\multicolumn{2}{c|}{}"
            a, _, b = v.partition(","); return a + "&" + b
        head = r"\textbf{Stück} & \multicolumn{2}{c|}{\textbf{Breite}} & \multicolumn{2}{c|}{\textbf{Fläche}} & \multicolumn{2}{c|}{\textbf{übrig}}"
    else:
        spec = r"|c|>{\raggedleft\arraybackslash}p{1.8cm}|>{\raggedleft\arraybackslash}p{1.8cm}|>{\raggedleft\arraybackslash}p{1.8cm}|"
        cell = lambda v: "" if v is None else v
        head = r"\textbf{Stück} & \textbf{Breite} & \textbf{Fläche} & \textbf{übrig}"
    t = [r"{\renewcommand{\arraystretch}{1.25}\begin{tabular}{%s}\hline" % spec, head + r"\\\hline"]
    for r in rows: t.append(" & ".join([r[0]] + [cell(v) for v in r[1:]]) + r"\rule[-3mm]{0pt}{8.5mm}\\\hline")
    for i in range(blank_rows): t.append(" & ".join([r"\rule[-3mm]{0pt}{9mm}" + "%d." % (i + 1)] + [cell(None)] * 3) + r"\\\hline")
    if total: t.append(" & ".join([r"\textbf{zusammen}"] + [cell(v) for v in total]) + r"\rule[-3mm]{0pt}{8.5mm}\\\hline")
    t.append(r"\end{tabular}}")
    return r"\adjustbox{max width=\linewidth}{" + "\n".join(t) + "}"

def kontrolle(vals, seed=0):
    v = [brueche(str(x)) for x in vals]; random.Random(seed).shuffle(v)
    return r"\par\vfill{\small\begin{tcolorbox}[enhanced,colback=white,colframe=black!45,boxrule=0.5pt,arc=1.5mm,left=3mm,top=1mm,bottom=1mm]\textbf{Selbstkontrolle:} Diese Ergebnisse kommen auf der Seite vor:\hspace{1.2em}%s\end{tcolorbox}}" % r"\hspace{1.6em plus 0.4em}\allowbreak ".join(r"\mbox{%s}" % x for x in v)

def zwei(cells, gap="6mm"):
    out = []
    for i in range(0, len(cells), 2):
        out.append(cells[i] + (r"\hfill" + cells[i + 1] if i + 1 < len(cells) else ""))
    return (r"\par\vspace{%s}" % gap + "\n").join(out)

def row(left, right, lw="0.40"):
    rw = "%.2f" % (0.97 - float(lw))
    return r"\begin{minipage}[t]{%s\linewidth}\vspace{0pt}%s\end{minipage}\hfill\begin{minipage}[t]{%s\linewidth}\vspace{0pt}%s\end{minipage}" % (lw, left, rw, right)

def mini(content, w="0.48"):
    return r"\begin{minipage}[t]{%s\linewidth}%s\end{minipage}" % (w, content)

SP = r"\par\vspace{3mm}"

# ---------------------------------------------------------------- Präambel
def preamble(niveau, heftname, titel):
    return r"""\documentclass[12pt,a4paper]{article}
%% Seifferts Unterrichtsmedien · Konzeptheft """ + NR() + r""" (Ausgabe """ + AUS + r""") """ + heftname + r""": """ + titel + r"""
%% Kompilieren mit pdflatex (zweimal, wegen der Seitenverweise in den Lösungen).
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\DeclareUnicodeCharacter{2212}{\ensuremath{-}}
\DeclareUnicodeCharacter{2248}{\ensuremath{\approx}}
\DeclareUnicodeCharacter{2192}{\ensuremath{\rightarrow}}
\DeclareUnicodeCharacter{2194}{\ensuremath{\leftrightarrow}}
\DeclareUnicodeCharacter{2265}{\ensuremath{\geq}}
\DeclareUnicodeCharacter{2264}{\ensuremath{\leq}}
\DeclareUnicodeCharacter{2260}{\ensuremath{\neq}}
\AtBeginDocument{\renewcommand{\neq}{\mathrel{\ooalign{$=$\cr\hfil\raisebox{0.32ex}{\scalebox{0.75}[0.8]{/}}\kern0.1em\hfil\cr}}}\let\ne\neq}
\DeclareUnicodeCharacter{25A1}{\luecke[0.8cm]}
\DeclareUnicodeCharacter{00B2}{\textsuperscript{2}}
\DeclareUnicodeCharacter{221A}{\ensuremath{\surd}}
\usepackage[ngerman]{babel}
\usepackage{graphicx}
\usepackage[default]{sourcesanspro}
\usepackage[a4paper,top=24mm,bottom=25mm,left=22mm,right=18mm,headsep=6mm,footskip=12mm,headheight=16pt]{geometry}
""" + (r"""\AtBeginDocument{\normallineskiplimit=1pt \normallineskip=1.8pt \lineskiplimit=1pt \lineskip=1.8pt }
""" if NR() != "1" else "") + r"""""" + (r"""\AtBeginDocument{\count255=`a \loop \mathcode\count255=\numexpr28672+\count255\relax \ifnum\count255<`z \advance\count255 by1 \repeat}
""" if niveau < 4 else "") + r"""\usepackage{tikz}
\usetikzlibrary{calc,patterns,arrows.meta}
\usepackage[most]{tcolorbox}
\usepackage{qrcode}
\usepackage{array,enumitem,multicol,fancyhdr,microtype,amsmath,amssymb,adjustbox}
\usepackage[italic,defaultmathsizes]{mathastext}
\usepackage{ragged2e,etoolbox}
\makeatletter\def\@minipagerestore{\raggedright}\makeatother
\usepackage[hidelinks,pdftitle={Konzeptheft """ + NR() + r""" """ + heftname + ": " + titel + r"""},pdfauthor={Heiko Seiffert},pdflang={de-DE},pdfsubject={Seifferts Unterrichtsmedien}]{hyperref}
% Keine Silbentrennung, Flattersatz (für Leseanfänger und Kinder mit LRS)
\hyphenpenalty=10000 \exhyphenpenalty=10000 \uchyph=0
\AtBeginDocument{\raggedright}
\tcbset{before upper=\raggedright}
\definecolor{navy}{HTML}{1E2A44}
\definecolor{navylogo}{HTML}{1B2A41}
\definecolor{hoehe}{HTML}{2E9E47}
\definecolor{breite}{HTML}{1F7FC4}
\definecolor{flaeche}{HTML}{D98200}
\definecolor{rest}{HTML}{D6453A}
\definecolor{gold}{HTML}{C99A00}
% dunkle Varianten: bleiben in der S/W-Kopie kräftig
\colorlet{hoeheD}{hoehe!70!black}
\colorlet{breiteD}{breite!70!black}
\colorlet{flaecheD}{flaeche!65!black}
\colorlet{restD}{rest!75!black}
\colorlet{stueckA}{breite!16}
\colorlet{stueckB}{hoehe!18}
\colorlet{stueckC}{flaeche!20}
\colorlet{stueckD}{violet!14}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt}
\newcommand{\hoe}[1]{\textcolor{hoeheD}{\textbf{#1}}}
\newcommand{\brt}[1]{\textcolor{breiteD}{\textbf{#1}}}
\newcommand{\fla}[1]{\textcolor{flaecheD}{\textbf{#1}}}
\newcommand{\rst}[1]{\textcolor{restD}{\textbf{#1}}}
\newcommand{\mal}{\,·\,}
\providecommand{\enquote}[1]{„#1“}
\newcommand{\luecke}[1][1.4cm]{\tikz[baseline=-0.8ex]\draw[black!80,rounded corners=1.5pt,line width=0.7pt] (0,-0.36) rectangle (#1,0.52);}
\newcommand{\kfeld}[1]{\par\noindent\begin{tikzpicture}\draw[black!42,line width=0.35pt,step=5mm] (0,0) grid ({floor((\linewidth-1pt)/0.5cm)*0.5cm},#1cm);\draw[black!65,line width=0.6pt] (0,0) rectangle ({floor((\linewidth-1pt)/0.5cm)*0.5cm},#1cm);\end{tikzpicture}\par}
\newcommand{\linie}{\leavevmode\leaders\hbox to 1pt{\rule[-0.5ex]{1pt}{0.4pt}}\hfill\kern0pt}
\newcommand{\niveau}[2][4]{\ifnum#2>3 \def\nl{1,2,3,4}\else\def\nl{1,2,3}\fi\tikz[baseline=-0.6ex]{\foreach \i in \nl{\pgfmathparse{\i<=#2?1:0}\ifnum\pgfmathresult=1 \fill[navy] (\i*#1*0.09,0) circle (#1*0.035);\else \draw[navy,line width=0.6pt] (\i*#1*0.09,0) circle (#1*0.035);\fi}}}
""" + LOGO + r"""
% Seitenstile: Aufgabenseiten mit Name/Klasse/Datum, Infoseiten ohne
\newcommand{\fusszeile}{\fancyfoot[L]{\small\color{black!65}""" + FUSS + r"""}\fancyfoot[R]{\small\color{black!65}Seite \thepage}}
\fancypagestyle{aufgabe}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}""" + (r"\fancyhead[C]{\raisebox{-1mm}{\evtlogo{6mm}}}" if AUS == "evt" else "") + r"""\fancyhead[L]{\small\color{black!75}Name: \rule{6cm}{0.4pt}}\fancyhead[R]{\small\color{black!75}Klasse: \rule{1.8cm}{0.4pt}\quad Datum: \rule{2.4cm}{0.4pt}}\fusszeile}
\fancypagestyle{info}{\fancyhf{}\renewcommand{\headrulewidth}{0pt}""" + (r"\fancyhead[L]{\small\color{black!65}\evtlogo{4mm}\enspace " + SCHULE + "}" if AUS == "evt" else "") + r"""\fancyhead[R]{\small\color{black!65}Konzeptheft """ + NR() + r""" · """ + heftname + r""" \niveau{""" + str(niveau) + r"""}}\fusszeile}
\pagestyle{aufgabe}
% Kästen (nur Rahmen, kein Flächendruck)
\newcommand{\schritt}[3]{\begin{tcolorbox}[enhanced,colback=white,colframe=navy,arc=3mm,boxrule=1.2pt,left=5mm,right=4mm,top=1.5mm,bottom=1.5mm,borderline west={3pt}{0pt}{navy}]
  {\color{flaecheD}\sffamily\bfseries\large #1}\hfill{\color{black!70}\small #3}\\[0.5mm]
  {\color{navy}\sffamily\bfseries\LARGE #2}\end{tcolorbox}}
\newtcolorbox{erklaer}{enhanced,colback=white,colframe=navy!55,arc=2mm,boxrule=0.8pt,left=4mm,right=4mm,top=3mm,bottom=3mm}
\newtcolorbox{merke}{enhanced,colback=white,colframe=gold,arc=2mm,boxrule=1.6pt,left=4mm,right=4mm,top=4mm,bottom=2mm,
  overlay={\node[anchor=north west,fill=white,draw=gold,line width=1.2pt,text=navy,font=\sffamily\bfseries,rounded corners=1.5mm,inner sep=3pt] at ([xshift=4mm,yshift=3mm]frame.north west) {Merke};}}
\newtcolorbox{jetztdu}[1][Jetzt du]{enhanced,colback=white,colframe=hoeheD,arc=2mm,boxrule=1.2pt,left=4mm,right=4mm,top=5mm,bottom=3mm,breakable,
  overlay unbroken and first={\node[anchor=north west,fill=white,draw=hoeheD,line width=1.2pt,text=hoeheD,font=\sffamily\bfseries,rounded corners=1.5mm,inner sep=3pt] at ([xshift=4mm,yshift=3mm]frame.north west) {#1};}}
\newtcolorbox{lehrer}{enhanced,colback=white,colframe=black!55,arc=2mm,boxrule=0.8pt,left=4mm,right=4mm,top=2mm,bottom=2mm}
\newcommand{\nummer}[1]{\tikz[baseline=-0.6ex]\node[circle,draw=navy,line width=1pt,text=navy,font=\sffamily\bfseries\small,inner sep=1pt,minimum size=5.5mm]{#1};}
\newcommand{\durch}[1]{\tikz[baseline=(n.base)]{\node[inner sep=0.5pt](n){#1};\draw[line width=0.7pt](n.south west)--(n.north east);}}
\newcommand{\aufg}[1]{{\sffamily\bfseries\color{hoeheD}#1}\enspace}
\newcommand{\zeigen}[1]{\par\smallskip{\small\color{black!70}Lege mit: \textbf{#1}}}
\newsavebox{\coverbild}
\newcommand{\evtlogo}[1]{""" + EVTLOGO + r"""}
\begin{document}
\fontsize{13}{18}\selectfont\raggedright
"""

KOPF_S = r"""  \node[anchor=north west] at ($(current page.north west)+(2.2,-2.0)$) {\punktlogo[0.62]};
  \node[anchor=north west,text=navy,font=\sffamily\bfseries\Large,align=left] at ($(current page.north west)+(4.4,-2.1)$) {Seifferts\\Unterrichtsmedien};"""
KOPF_EVT = r"""  \node[anchor=north west] at ($(current page.north west)+(2.2,-1.9)$) {\evtlogo{1.4cm}};
  \node[anchor=north west,text=navy,font=\sffamily\bfseries\large,align=left] at ($(current page.north west)+(6.9,-2.1)$) {Elisabeth-von-Thüringen-\\Gymnasium Köln};"""
def umbruch(t):
    for w in (" am ", " und ", " im "):
        if w in t:
            a, b = t.split(w, 1)
            if len(a) + len(w) > 17: return a + "\\\\" + w.strip() + " " + b
            return a + w.rstrip() + "\\\\" + b
    return t
def cover(niveau, heftname, titel, untertitel, bild, zeile):
    return r"""\thispagestyle{empty}
\sbox\coverbild{""" + bild + r"""}
\begin{tikzpicture}[remember picture,overlay]
  \draw[navy,line width=1.5pt,rounded corners=6mm] ($(current page.south west)+(1.2,1.2)$) rectangle ($(current page.north east)+(-1.2,-1.2)$);
  \draw[gold,line width=3pt] ($(current page.north west)+(2.2,-4.6)$) -- ($(current page.north east)+(-1.8,-4.6)$);
""" + (KOPF_EVT if AUS == "evt" else KOPF_S) + r"""
  \node[anchor=north east,text=flaecheD,font=\sffamily\bfseries\large,align=right] at ($(current page.north east)+(-1.8,-2.15)$) {Mathematik\\Konzeptheft """ + NR() + r"""};
  \node[anchor=north west,text=flaecheD,font=\sffamily\bfseries\Large] at ($(current page.north west)+(2.2,-5.6)$) {KONZEPTHEFT \enspace """ + heftname.upper() + r"""};
  \node[anchor=north east] at ($(current page.north east)+(-1.8,-5.55)$) {\niveau[7]{""" + str(niveau) + r"""}};
  \node[anchor=north west,text=navy,font=\sffamily\bfseries\fontsize{50}{56}\selectfont,align=left] at ($(current page.north west)+(2.2,-6.5)$) {""" + umbruch(titel) + r"""};
  \node[anchor=north west,text=black!75,font=\sffamily\Large,align=left,text width=16cm] at ($(current page.north west)+(2.2,""" + ("-10.9" if "\\\\" in umbruch(titel) else "-9.0") + r""")$) {""" + untertitel + r"""};
  \node[anchor=north,draw=navy!40,line width=1pt,rounded corners=4mm,inner sep=8mm] at ($(current page.center)+(0.2,-1.4)$) {\usebox\coverbild};
  \node[anchor=south west,draw=navy,line width=1pt,rounded corners=2mm,inner sep=4mm,text=black,font=\sffamily\large] at ($(current page.south west)+(2.2,2.7)$) {Name: \rule{7cm}{0.6pt}\qquad Klasse: \rule{2.4cm}{0.6pt}};
  \node[anchor=south west,text=navy,font=\sffamily\bfseries] at ($(current page.south west)+(2.2,1.7)$) {""" + zeile + r"""};
\end{tikzpicture}
\null\newpage
"""

LIZENZ = {
 "seiffert": r"\textbf{Kopiervorlage:} Die Seiten dürfen für den eigenen Unterricht und die eigene Förderarbeit in Klassenstärke vervielfältigt werden. Jede andere Verwendung, Weitergabe oder Veröffentlichung, auch in digitalen Netzen und Lernplattformen, bedarf der schriftlichen Zustimmung des Herausgebers.",
 "evt": r"\textbf{Arbeitskopie:} Diese Ausgabe ist für den Unterricht und die Förderarbeit am " + SCHULE + r" bestimmt. Die Seiten dürfen dort für die Schülerinnen und Schüler vervielfältigt werden. Eine Weitergabe außerhalb der Schule oder eine Veröffentlichung, auch in digitalen Netzen und Lernplattformen, bedarf der schriftlichen Zustimmung des Autors.",
 "eduki": r"\textbf{Lizenz:} Dieses Material wurde über eduki erworben. Es gelten die dort vereinbarten Lizenzbedingungen. Die Seiten dürfen für den eigenen Unterricht in Klassenstärke vervielfältigt werden. Weitergabe an andere Lehrkräfte, Weiterverkauf und Veröffentlichung, auch in digitalen Netzen und Lernplattformen, sind nicht gestattet."}
def impressum(heftname, titel, extra=""):
    return r"""\thispagestyle{info}
\section*{\sffamily\color{navy}Impressum und Hinweise}
\textbf{Seifferts Unterrichtsmedien} · Mathematik · Konzeptheft """ + NR() + r""" """ + heftname + r""": """ + titel + r"""\par
Autor und Herausgeber: Heiko Seiffert\par
\textbf{1. Auflage} """ + JAHR + {"seiffert": "", "evt": r" · Arbeitskopie für das " + SCHULE, "eduki": r" · Ausgabe für eduki"}[AUS] + r"""\par\medskip
\textbf{© """ + JAHR + r""" Heiko Seiffert, Seifferts Unterrichtsmedien.} Alle Rechte vorbehalten.\par
""" + LIZENZ[AUS] + r"""\par
\textbf{Externe Links:} Der QR-Code führt zu den Seifferts Mathe-Werkzeugen, einer frei zugänglichen Web-Anwendung ohne Anmeldung. Für Inhalte externer Seiten übernimmt der Herausgeber keine Haftung. Stand des Links: """ + JAHR + r""".\par
\textbf{Die Konzepthefte zu jedem Konzept gibt es in vier Niveaus:}\par
\begin{tabular}{@{}l@{\quad}l@{\quad}p{10.2cm}@{}}
\niveau{1} & Basis & Verstehen mit Bild, Üben mit Bild, """ + ("Legematerial" if NR() == "1" else "Selbstcheck") + r"""\\
\niveau{2} & Standard & Trainieren ohne Bild, Brücken zum Fachunterricht\\
\niveau{3} & Plus & Begründen, Knobeln, Verallgemeinern\\
\niveau{4} & Extended & Das Konzept von Klasse 1 bis zur Oberstufe\\
\end{tabular}
""" + extra + r"""
\newpage
"""

KNAPP = {"2 Basis", "3 Basis", "2 Standard", "3 Standard", "7 Standard", "9 Standard", "4 Extended", "5 Extended", "7 Extended", "8 Extended", "2 Grundkonzepte"}   # Lösungen enger gesetzt, sonst bliebe eine fast leere Seite
def loesungen(sections, heftname, spalten=1):
    """sections: [(Überschrift, [(label, Aufgabentext, Lösungstext)])] – eine Aufgabe pro Zeile, Seitenverweis"""
    t = [r"\newpage\pagestyle{info}\thispagestyle{info}\section*{\sffamily\Huge\color{navy}Lösungen}\label{loesungen}"]
    t.append(r"{\fontsize{11}{14.5}\selectfont" if spalten == 1 else r"{\fontsize{10}{13}\selectfont\setlength{\parskip}{2.5pt}\begin{multicols}{2}\raggedcolumns\raggedright\lineskiplimit=1.5pt\lineskip=2.5pt ")
    knapp = NR() + " " + heftname in KNAPP
    if knapp: t.append(r"\setlength{\parskip}{0.8pt}\lineskip=2pt\lineskiplimit=1pt ")
    for head, items in sections:
        if knapp: t.append(r"\vspace{-4mm}")
        t.append(r"\subsection*{\sffamily\color{navy}%s}" % head)
        for lab, a, s in nummern(items):
            a, s = loesungstext(a), loesungstext(s)
            ref = (r"S.\,\pageref{%s} \enspace " % lab) if lab else ""
            t.append(r"\par\noindent\hangindent=8mm{\color{black!65}%s}\textbf{%s}\enspace %s" % (ref, a, mb(s)))
    t.append(r"}" if spalten == 1 else r"\end{multicols}}")
    return "\n".join(t)

def ende(): return r"\end{document}" + "\n"

QR = re.compile(r"\\qrcode\[[^\]]*\]\{[^}]*\}")
def build(path, parts):
    # der Zeilenabstand für Brüche würde die Reihen des QR-Codes auseinanderziehen
    parts = [QR.sub(lambda m: r"{\lineskip=0pt \lineskiplimit=0pt \normallineskip=0pt \normallineskiplimit=0pt " + m.group(0) + "}", p) for p in parts]
    path = path[:-4] + SUFFIX + ".tex"
    tex = "\n".join(parts)
    tex = re.sub(r"\\mal(?=[A-Za-z])", r"\\mal{}", tex)
    tex = tex.replace(r"\square", r"\mbox{\luecke[0.8cm]}")
    # Rechnungen nicht mitten in der Formel umbrechen
    tex = re.sub(r"(?<=\S) (=|≈) (?=\S)", r"~\1\\penalty200\\ ", tex)
    tex = re.sub(r"(?<=\S) (\+|−|\$-\$|\\mal|<|>) (?=\S)", r"~\1~", tex)
    open(path, "w", encoding="utf-8").write(tex)

def lesbar(s):
    """Brüche groß setzen (nicht in Hochzahlen), Zahl und Einheit nicht trennen, drei Punkte immer unten."""
    s = re.sub(r"(?<!\^\{)(?<!\^\{-)\\t?frac(?![a-z])", r"\\dfrac", s)
    s = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", lambda q: q.group(0).replace(r"\dfrac", r"\frac") if "child" in q.group(0) else q.group(0), s, flags=re.S)  # Bäume: kleine Brüche an den Ästen
    s = s.replace(r"\dots", r"\ldots").replace(r"\mal{} ", r"\mal{}~")
    return re.sub(r"(?:(?<=\d)|(?<=\d\$)) (?=(?:€|(?:cm|mm|dm|km|m|kg|mg|g|t|ct|h|min|s|Uhr|Minuten|Stunden|Sekunden|Euro|Liter|Grad)(?:\b|[²³])))", "~", s)

BRUCH = re.compile(r"(?<![\w/,.}])(\d+)/(\d+)(?![\w/])")
MATHE = re.compile(r"(\$[^$]*\$|\\\(.*?\\\))", re.S)
def ohne_mathe(f, s): return "".join(t if i % 2 else f(t) for i, t in enumerate(MATHE.split(s)))
def brueche(s): return ohne_mathe(lambda t: BRUCH.sub(r"\\(\\dfrac{\1}{\2}\\)", t), s)
def loesungstext(s):
    """Lösungen: a/b als Bruch, Wurzeln mit Dach, keine Schreibkästchen"""
    s = brueche(s)
    s = re.sub(r"√\(([^()]*)\)", lambda m: r"\(\sqrt{%s}\)" % m.group(1).replace(" ", "").replace("²", "^2").replace("−", "-"), s)
    s = re.sub(r"√(\d+|[a-z])(?:,(\d+))?", lambda m: r"\(\sqrt{%s}\)" % (m.group(1) + ("{,}" + m.group(2) if m.group(2) else "")), s)
    s = re.sub(r"\\luecke(\[[^\]]*\])?(\{\})?", "?", s).replace("□", "?")
    s = re.sub(r"\| ?([−:·+]) ?(?=[\d(])", r"|~\1~", s)
    s = re.sub(r"(?<=[\d,)]) ([·:]) (?=[\d(])", r"~\1~", s)
    return lesbar(s)

def nummern(items):
    aus, lauf = [], []
    for it in items:   # je Seite getrennt
        if lauf and it[0] != lauf[-1][0]: aus += _nummern(lauf); lauf = []
        lauf.append(it)
    return aus + (_nummern(lauf) if lauf else [])
def _kopf(lab, a, t):
    """Nummer mit Aufgabentext: Text weglassen, wenn er Schreibkästchen hat oder in der Lösung ohnehin steht"""
    m = re.match(r"(\\aufg\{[^}]*\})\s*(.+)", a, re.S)
    if not m: return lab, a, t
    rest = m.group(2)
    glatt = lambda x: re.sub(r"[\s~{}$\\,]|penalty200|mbox|textbf", "", x)
    if "luecke" in rest or "□" in rest or "framebox" in rest or "boxed" in rest or "\\K" in rest or "raisebox" in rest or glatt(t).startswith(glatt(rest)): return lab, m.group(1), t
    return lab, a, t
def _nummern(items):
    """Lösungsnummern: stehen in einem Abschnitt mehrere Aufgaben mit a), b), …, bekommt jede die Aufgabennummer davor (1a, 2a)."""
    items = [_kopf(*it) for it in items]
    nackt = [re.sub(r"\\aufg\{([^}]*)\}.*", r"\1", a, flags=re.S).strip() for _, a, _ in items]
    bst = [re.fullmatch(r"([a-z])\)", n) for n in nackt]
    vor = ""; doppelt = False
    for m in bst:
        if m: doppelt |= bool(vor) and m.group(1) <= vor; vor = m.group(1)
    zahl = any(re.fullmatch(r"\d+\)", n) for n in nackt)
    if not (doppelt or zahl) or not any(bst): return items
    out = []; nr = 0; vor = "~"
    for (lab, a, t), n, m in zip(items, nackt, bst):
        z = re.fullmatch(r"(\d+)\)", n)
        if z: nr = int(z.group(1)); vor = "~"; out.append((lab, a, t))
        elif m:
            if m.group(1) <= vor or vor == "~": nr += 1
            vor = m.group(1); out.append((lab, r"\aufg{%d%s)}" % (nr, vor) + a[a.index("}") + 1:] if "}" in a else r"\aufg{%d%s)}" % (nr, vor), t))
        else: out.append((lab, a, t))
    return out

PAD = int(os.environ.get("PAD", "0"))
def notizen(n=None):
    n = PAD if n is None else n
    return "".join(r"\section*{\sffamily\color{navy}Platz für Nebenrechnungen}" + kfeld(22.0) + r"\newpage" for _ in range(n))
