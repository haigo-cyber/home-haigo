# Gemeinsamer Rahmen für die Konzepthefte 2 bis 9 (Basis, Standard, Plus) plus Bildbausteine
import sys
from common import *
import common

NAMEN = {1: "Basis", 2: "Standard", 3: "Plus", 4: "Extended"}
ART = {1: "Stufe", 2: "Training", 3: "Forschen", 4: "Etappe"}
UML = str.maketrans({"ä": "ae", "ö": "oe", "ü": "ue", "Ä": "Ae", "Ö": "Oe", "Ü": "Ue", "ß": "ss", " ": "_"})


class Heft:
    def __init__(s, nr, key, level, titel, untertitel, bild, zeile):
        set_heft(nr, key)
        s.nr, s.key, s.N, s.titel = nr, key, level, titel
        s.name = NAMEN[level]
        s.P = [preamble(level, s.name, titel)]
        s.P.append(cover(level, s.name, titel, untertitel, bild, zeile))
        s.P.append(impressum(s.name, titel))
        s.P.append(None)  # Platzhalter: Für Lehrkräfte
        s.lehrtext = ""
        s.L, s.order, s.inh = {}, [], []
        s.cur, s.lab = None, None

    def lehrer(s, text): s.lehrtext = text

    def kopf(s, nr, titel, hinweis, art=None, brueck=False):
        art = art or ART[s.N]
        lab = "%s%s" % (s.key, len(s.inh))
        name = ("%s %s" % (art, nr)).strip()
        s.inh.append(("%s – %s" % (name, titel), lab))
        s.order.append(name); s.cur, s.lab = name, lab
        s.P.append(r"\label{%s}" % lab + r"\schritt{%s}{%s}{\niveau{%d}}" % (name, titel, s.N) + "\n" + (r"{\large %s}\par\medskip" % hinweis if hinweis else ""))

    def weiter(s):
        """neue Seite im selben Abschnitt mit eigenem Seitenverweis"""
        s.lab = s.lab + "b" if not s.lab.endswith("b") else s.lab + "b"
        s.P.append(r"\newpage\label{%s}" % s.lab)

    def sol(s, a, text):
        text = re.sub(r"(?<!\\)%", r"\\%", text)
        text = re.sub(r"(?<![\d,.])(?<!\{,\})(\d{5,})(?![\d,]|\)_2)", lambda m: "{:,}".format(int(m.group(1))).replace(",", "\\,"), text)
        s.L.setdefault(s.cur, []).append((s.lab, a, text))
    def einstieg(s, key, du=None):
        """Seite "Langsam anfangen" aus langsam.py; du: eigene Aufgabe (Text, Lösung) statt der vorgesehenen"""
        import langsam
        t, rumpf, l = langsam.seite(key)
        if du: rumpf = rumpf[:rumpf.index(r"\begin{jetztdu}")] + langsam.du(du[0]); l = du[1]
        lab, cur = "lang-" + key, "Langsam anfangen: " + t
        s.order.append(cur); s.inh.append((cur, lab)); s.lab, s.cur = lab, cur
        s.P.append(r"\label{%s}\schritt{Langsam anfangen}{%s}{\niveau{%d}}" % (lab, t, s.N) + rumpf + r"\newpage"); s.sol("Jetzt du", l)
    def add(s, *t):
        t = [lesbar(x) for x in t] if s.N < 4 else t
        s.P.extend(t); s._mark = len(s.L.get(s.cur, []))
    def seite(s): s.P.append(r"\newpage")

    def finish(s):
        inh = r"""\par\medskip\begin{tabular}{@{}p{12.6cm}@{\quad}r@{}}
\textbf{Inhalt} & \textbf{Seite}\\[1mm]
""" + "\n".join(r"%s & \pageref{%s}\\" % (t, l) for t, l in s.inh + [("Lösungen", "loesungen")]) + r"""
\end{tabular}"""
        zus = ""
        if "Hilfsmittel" not in s.lehrtext:
            zus += {1: r"\textbf{Hilfsmittel und NTA.} Legematerial (Plättchen, Streifen, Stellenwertkarten) ist immer erlaubt. Die Seiten können vergrößert kopiert werden (A4 auf A3). Aufgaben ab e) sind Zusatzaufgaben; bei Nachteilsausgleich oder langsamem Tempo reichen a) bis d). ",
                    2: r"\textbf{Hilfsmittel und NTA.} Wo das Konzept und nicht das Rechnen das Ziel ist, sind Einmaleinstafel oder Taschenrechner zulässig. Aufgaben ab e) sind Zusatzaufgaben; bei Nachteilsausgleich reichen a) bis d). ",
                    3: r"\textbf{Hilfsmittel.} Einige Forschen-Seiten greifen Stoff späterer Klassen auf. Den Taschenrechner erlauben, wenn es um die Idee geht. Tipps gibt die Lehrkraft gestuft: erst eine Frage, dann ein Beispiel, dann der erste Schritt. "}[s.N] + "\n\n"
        zus += {1: r"\textbf{Diagnose.} Rechnet ein Kind zählend oder unsicher, geht es zur vorigen Stufe zurück und arbeitet dort mit Material. Der Selbstcheck nennt zu jeder Zeile die Seite für den Rückweg. Wer alle Zeilen sicher löst, kann im Standardheft weiterarbeiten. Zeitbedarf: etwa 5 bis 7 Unterrichtsstunden.",
                2: r"\textbf{Diagnose.} Gelingt ein Training ohne Gerüst nicht, hilft das Basisheft (gleiches Konzept, mit Bild). Wer die Brücken sicher löst, kann im Plusheft forschen. Zeitbedarf: etwa 4 bis 5 Unterrichtsstunden.",
                3: r"\textbf{Gemeinsames Lernen.} Alle Niveaus arbeiten am selben Konzept, das Heft Extended führt es bis zur Oberstufe weiter. Ein gemeinsamer Einstieg und ein Austausch am Ende sind daher leicht möglich. Zeitbedarf: etwa 3 bis 4 Unterrichtsstunden.",
                4: ""}[s.N] + "\n\n"
        s.P[3] = r"""\thispagestyle{info}
\section*{\sffamily\color{navy}Für Lehrkräfte}
""" + s.lehrtext + "\n\n" + zus + inh + r"\newpage"
        s.P.append(notizen())
        s.P.append(loesungen([(k, s.L[k]) for k in s.order if k in s.L], s.name, spalten=2))
        s.P.append(rueckseite(s))
        s.P.append(ende())
        base = "Konzeptheft_%s_%s_%s" % (s.nr, s.name, s.titel.translate(UML))
        build(os.path.join(HERE, base + ".tex"), s.P)
        print(base)


REIHE = [("1", "Teilen am Rechteck"), ("2", "Zerlegen"), ("3", "Bündeln und Entbündeln"), ("4", "Zahlenstrahl"), ("5", "Umkehraufgabe"),
         ("6", "Malnehmen am Rechteck"), ("7", "Anteil am Streifen"), ("8", "Waage"), ("9", "Koordinatensystem und Vektor"), ("10", "Potenzieren")]
def rueckseite(H):
    zeilen = "\n".join(r"%s & %s%s\\" % (n, (r"\textbf{%s}" % t) if n == str(H.nr) else t, "") for n, t in REIHE)
    return r"""\newpage\thispagestyle{empty}
\vspace*{2mm}\normallineskip=1pt \normallineskiplimit=0pt \lineskip=1pt \lineskiplimit=0pt
{\centering\punktlogo[0.8]\par\medskip{\sffamily\bfseries\Large\color{navy}Seifferts Unterrichtsmedien}\par\smallskip{\sffamily\large Mathematik · Konzepthefte}\par}
\vspace{1.2cm}
\begin{center}\begin{tabular}{@{}r@{\quad}l@{}}
\multicolumn{2}{@{}l}{\textbf{Die Reihe der Konzepthefte}}\\[2mm]
""" + zeilen + r"""
\end{tabular}\par\vspace{1cm}
\begin{tabular}{@{}l@{\quad}l@{\quad}l@{}}
\niveau{1} & Basis & für Kinder, die das Konzept mit Bildern aufbauen\\
\niveau{2} & Standard & Trainieren ohne Bild, Brücken zum Fachunterricht\\
\niveau{3} & Plus & Begründen, Knobeln, Verallgemeinern\\
\niveau{4} & Extended & das Konzept von Klasse 1 bis zur Oberstufe\\
\end{tabular}\par\vspace{1cm}
\qrcode[height=3cm]{""" + url().replace("#", r"\#") + r"""}\par\smallskip{\footnotesize\texttt{""" + url().replace("https://", "").replace("#", r"\#") + r"""}}
\end{center}
"""


# ------------------------------------------------------------------ kleine Textbausteine
SP = r"\par\vspace{3mm}"
def antwort(n=1): return r"\par\smallskip Antwort: \linie" + r"\par\smallskip\linie" * (n - 1)
LEVEL = int(os.environ.get("LEVEL", "2"))
def lz(w=1.4):
    if LEVEL == 1: w = max(w, 1.0) * 1.15
    return r"\luecke[%.1fcm]" % w
def nz(x): return str(x).replace("-", "−")
def qr_box(text):
    return r"""\vfill\begin{tcolorbox}[enhanced,colback=white,colframe=navy!60,boxrule=0.8pt,arc=2mm,left=4mm,right=4mm]
\begin{minipage}[c]{0.75\linewidth}\textbf{In den Mathe-Werkzeugen ansehen}\par\small """ + text + r"""\par\smallskip{\footnotesize\texttt{""" + url().replace("https://", "").replace("#", r"\#") + r"""}}\end{minipage}\hfill
\begin{minipage}[c]{0.2\linewidth}\raggedleft\qrcode[height=2.4cm]{""" + url().replace("#", r"\#") + r"""}\end{minipage}
\end{tcolorbox}"""

def pic(t): return r"\adjustbox{max width=\linewidth}{" + t + "}"

# ------------------------------------------------------------------ Bildbausteine (nur Linien, kopierfest)
def zstrahl(a, b, step=1, big=None, W=15.0, labs="big", marks=(), jumps=(), boxes=(), seg=None, h=0.0, numfmt=None):
    """Zahlenstrahl a..b; marks [(v,lab)], jumps [(von,bis,lab,oben)], boxes: Werte mit leerem Kästchen statt Zahl"""
    n = round((b - a) / step); u = W / n; f = lambda v: (v - a) / step * u
    fmt = numfmt or (lambda v: nz(("%g" % v).replace(".", ",")))
    t = [r"\begin{tikzpicture}[font=\sffamily]"]
    if seg: t.append(r"\fill[pattern=north east lines,pattern color=black!35] (%.3f,-0.18) rectangle (%.3f,0.18);" % (f(seg[0]), f(seg[1])))
    t.append(r"\draw[black!80,line width=1.2pt,-{Latex[length=3mm]}] (-0.3,0) -- (%.3f,0);" % (W + 0.6))
    for i in range(n + 1):
        v = a + i * step; x = i * u
        isbig = big is None or abs(round(v / big) * big - v) < 1e-9
        t.append(r"\draw[black!80,line width=%s] (%.3f,%.2f) -- (%.3f,%.2f);" % ("1.1pt" if isbig else "0.6pt", x, 0.22 if isbig else 0.12, x, -0.22 if isbig else -0.12))
        show = labs == "all" or (labs == "big" and isbig)
        if any(abs(v - q) < 1e-9 for q in boxes):
            t.append(r"\draw[black!80,rounded corners=1pt,line width=0.6pt] (%.3f,-0.95) rectangle (%.3f,-0.35);" % (x - 0.45, x + 0.45))
        elif show:
            t.append(r"\node[anchor=north,text=black!85] at (%.3f,-0.25) {%s};" % (x, fmt(v)))
    for (p, q, lab, oben) in jumps:
        x1, x2 = f(p), f(q); hh = 0.55 + 0.12 * min(abs(x2 - x1), 6)
        if oben:
            t.append(r"\draw[hoeheD,line width=1.2pt,-{Latex[length=2.5mm]}] (%.3f,0.15) .. controls (%.3f,%.2f) and (%.3f,%.2f) .. (%.3f,0.15);" % (x1, x1, hh + 0.3, x2, hh + 0.3, x2))
            t.append(r"\node[text=hoeheD,font=\sffamily\bfseries] at (%.3f,%.2f) {%s};" % ((x1 + x2) / 2, hh + 0.35, lab))
        else:
            t.append(r"\draw[flaecheD,line width=1.2pt,-{Latex[length=2.5mm]}] (%.3f,-0.85) .. controls (%.3f,%.2f) and (%.3f,%.2f) .. (%.3f,-0.85);" % (x1, x1, -hh - 1.4, x2, -hh - 1.4, x2))
            t.append(r"\node[text=flaecheD,font=\sffamily\bfseries] at (%.3f,%.2f) {%s};" % ((x1 + x2) / 2, -hh - 1.5, lab))
    anf = {round(f(p), 3): (1 if q > p else -1) for (p, q, _, oben) in jumps if oben}
    for (v, lab) in marks:
        t.append(r"\fill[breiteD] (%.3f,0) circle (0.11);" % f(v))
        if lab: t.append(r"\node[text=breiteD,font=\sffamily\bfseries,anchor=%s] at (%.3f,0.25) {%s};" % ({1: "south east", -1: "south west"}.get(anf.get(round(f(v), 3)), "south"), f(v), lab))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def buendel(H=0, Z=0, E=0, u=0.22, lab=True, gap=0.35):
    """Hunderterplatten, Zehnerstangen, Einerwürfel als Umrisse"""
    if LEVEL == 1: u = max(u * 1.4, 0.28)
    t = [r"\begin{tikzpicture}[font=\sffamily\bfseries]"]; x = 0
    for i in range(H):
        t.append(r"\draw[black!45,step=%.3f,line width=0.3pt,shift={(%.3f,0)}] (0,0) grid (%.3f,%.3f);" % (u, x, 10 * u, 10 * u))
        t.append(r"\draw[black,line width=0.9pt] (%.3f,0) rectangle (%.3f,%.3f);" % (x, x + 10 * u, 10 * u)); x += 10 * u + 0.25
    if H: x += gap
    for i in range(Z):
        t.append(r"\draw[black!45,step=%.3f,line width=0.3pt,shift={(%.3f,0)}] (0,0) grid (%.3f,%.3f);" % (u, x, u, 10 * u))
        t.append(r"\draw[black,line width=0.9pt] (%.3f,0) rectangle (%.3f,%.3f);" % (x, x + u, 10 * u)); x += u + 0.12
    if Z: x += gap
    for i in range(E):
        rw, col = i // 5, i % 5
        t.append(r"\draw[black,line width=0.9pt] (%.3f,%.3f) rectangle ++(%.3f,%.3f);" % (x + col * (u + 0.1) + (0.12 if rw >= 2 else 0) * 0, rw * (u + 0.1) + (0.15 if rw >= 2 else 0), u, u))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def streifen(n, m, W=12.0, h=0.9, lab=None, teil=None, fs=r"\large", marks=None, unten=None):
    """Streifen mit n gleichen Teilen, die ersten m schraffiert; teil: Beschriftung je Teil"""
    u = W / n
    t = [r"\begin{tikzpicture}[font=\sffamily\bfseries]"]
    if m: t.append(r"\fill[pattern=north east lines,pattern color=flaecheD!70] (0,0) rectangle (%.3f,%.3f);" % (m * u, h))
    t.append(r"\draw[black,line width=1pt] (0,0) rectangle (%.3f,%.3f);" % (W, h))
    for i in range(1, n): t.append(r"\draw[black,line width=0.7pt] (%.3f,0) -- (%.3f,%.3f);" % (i * u, i * u, h))
    if teil and n <= 12:
        for i in range(n): t.append(r"\node[fill=white,inner sep=1pt] at (%.3f,%.3f) {\small %s};" % ((i + 0.5) * u, h / 2, teil))
    if lab: t.append(r"\node[anchor=west] at (%.3f,%.3f) {%s %s};" % (W + 0.25, h / 2, fs, lab))
    if unten: t.append(r"\node[anchor=north] at (%.3f,-0.1) {%s};" % (W / 2, unten))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def waage(L, R, W=11.0, lab=True, tilt=0):
    """L, R: Listen; 'x' = Box (Unbekannte), Zahl als Gewicht, '?' = leeres Gewicht.
    Höchstens 3 Dinge pro Reihe, sonst zweireihig. tilt: 0 Gleichgewicht, 1 links schwerer, -1 rechts schwerer"""
    isx = lambda v: (str(v) == "x" or str(v).startswith("x") or str(v) in ("y", "a"))
    def item(x, y, v):
        if isx(v): return r"\draw[hoeheD,line width=1.2pt,fill=white] (%.3f,%.3f) rectangle ++(0.9,0.9); \node[text=hoeheD] at (%.3f,%.3f) {\Large %s};" % (x, y, x + 0.45, y + 0.45, v)
        return r"\draw[black,line width=1pt,fill=white] (%.3f,%.3f) -- ++(1.0,0) -- ++(-0.15,0.85) -- ++(-0.7,0) -- cycle; \node at (%.3f,%.3f) {\large %s};" % (x, y, x + 0.5, y + 0.42, v)
    rows_of = lambda items: [items[k:k + 3] for k in range(0, max(len(items), 1), 3)] if len(items) > 3 else [items]
    def wid(row): return sum(0.9 if isx(v) else 1.0 for v in row) + 0.12 * (len(row) - 1)
    def pan(xc, y0, items):
        out = []
        for r_, row in enumerate(rows_of(items)):
            x = xc - wid(row) / 2
            for v in row:
                out.append(item(x, y0 + 0.05 + r_ * 0.95, str(v))); x += (0.9 if isx(v) else 1.0) + 0.12
        return out
    pw = max(2.4, max(wid(r) for r in rows_of(L)) + 0.8, max(wid(r) for r in rows_of(R)) + 0.8)
    hmax = max(len(rows_of(L)), len(rows_of(R))) * 0.95
    top = hmax + 0.9
    W = max(W, 2 * pw + 2.4); xm = W / 2; xl, xr = xm - pw / 2 - 0.9, xm + pw / 2 + 0.9
    d = 0.35 * tilt  # links tiefer bei tilt=1
    t = [r"\begin{tikzpicture}[font=\sffamily\bfseries]"]
    t.append(r"\draw[black,line width=1.4pt] (%.3f,-1.4) -- (%.3f,-1.4); \draw[black,line width=1.6pt] (%.3f,-1.4) -- (%.3f,%.3f);" % (xm - 1, xm + 1, xm, xm, top))
    t.append(r"\draw[black,line width=1.6pt] (%.3f,%.3f) -- (%.3f,%.3f); \fill[black] (%.3f,%.3f) circle (0.12);" % (xl, top - d, xr, top + d, xm, top))
    for xc, dy, items in ((xl, -d, L), (xr, d, R)):
        t.append(r"\draw[black!70,line width=0.8pt] (%.3f,%.3f) -- (%.3f,%.3f) (%.3f,%.3f) -- (%.3f,%.3f);" % (xc, top + dy, xc - pw / 2 - 0.1, dy, xc, top + dy, xc + pw / 2 + 0.1, dy))
        t.append(r"\draw[black,line width=1.4pt] (%.3f,%.3f) -- (%.3f,%.3f);" % (xc - pw / 2 - 0.1, dy, xc + pw / 2 + 0.1, dy))
        t += pan(xc, dy, items)
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def umkehr(a, hin, b, rueck, leer=(), flach=False):
    """a --hin--> b, darunter b --rueck--> a; leer: Menge aus 'a','b','hin','rueck' als Kästchen; flach: niedrigeres Bild"""
    L = lambda k, v: (r"\tikz\draw[black!80,rounded corners=1pt,line width=0.6pt] (0,0) rectangle (1.3,0.7);" if k in ("hin", "rueck") else r"\phantom{00}") if k in leer else v
    gr, bg = ("12mm", 18) if flach else ("15mm", 28)
    t = [r"\begin{tikzpicture}[font=\sffamily\bfseries]"]
    t.append(r"\node[draw=black,line width=1pt,circle,minimum size=%s] (A) at (0,0) {\Large %s};" % (gr, L("a", a)))
    t.append(r"\node[draw=black,line width=1pt,circle,minimum size=%s] (B) at (6,0) {\Large %s};" % (gr, L("b", b)))
    t.append(r"\draw[hoeheD,line width=1.4pt,-{Stealth[length=3.5mm]}] (A.north east) to[bend left=%d] node[above,text=hoeheD] {\large %s} (B.north west);" % (bg, L("hin", hin)))
    t.append(r"\draw[flaecheD,line width=1.4pt,dash pattern=on 4pt off 2.5pt,-{Stealth[length=3.5mm]}] (B.south west) to[bend left=%d] node[below,text=flaecheD] {\large %s} (A.south east);" % (bg, L("rueck", rueck)))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def teile(ganz, t1, t2, w=5.0, leer=(), t3=None, h=1.0, fs=r"\LARGE"):
    """Teile-Ganzes-Bild: oben das Ganze, unten zwei (drei) Teile; leer: 'g','1','2','3'"""
    v = lambda k, x: "" if k in leer else x
    parts = [t1, t2] + ([t3] if t3 is not None else []); n = len(parts); u = w / n
    t = [r"\begin{tikzpicture}[font=\sffamily\bfseries]"]
    t.append(r"\draw[black,line width=1pt] (0,%.2f) rectangle (%.2f,%.2f); \node at (%.2f,%.2f) {%s %s};" % (h, w, 2 * h, w / 2, 1.5 * h, fs, v("g", ganz)))
    for i, p in enumerate(parts):
        t.append(r"\draw[black,line width=1pt] (%.2f,0) rectangle (%.2f,%.2f); \node at (%.2f,%.2f) {%s %s};" % (i * u, (i + 1) * u, h, (i + 0.5) * u, h / 2, fs, v(str(i + 1), p)))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def punkte(r, c, split=None, u=0.42, splitc=None, fuenf=None):
    """Punktefeld; volle Punkte grau (Toner), leere Punkte weiß; bei 10 Spalten Lücke nach der 5 (Kraft der Fünf)"""
    if fuenf is None: fuenf = (c > 5 or r > 5)
    if LEVEL == 1: u = max(u * 1.2, 0.45)
    t = [r"\begin{tikzpicture}"]
    for i in range(r):
        for j in range(c):
            fill = "black!65" if (split is None or i < split) and (splitc is None or j < splitc) else "white"
            x = j * u + (0.25 if splitc and j >= splitc and not fuenf else 0) + (0.3 * (j // 5) if fuenf else 0)
            y = -i * u - (0.25 if split and i >= split and not fuenf else 0) - (0.3 * (i // 5) if fuenf else 0)
            t.append(r"\filldraw[fill=%s,draw=black,line width=0.6pt] (%.2f,%.2f) circle (%.2f);" % (fill, x, y, 0.17 if LEVEL == 1 else 0.13))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def koord(xmin, xmax, ymin, ymax, u=0.7, pts=(), vec=(), steps=(), curve=None, labels=True, nums=True):
    """pts [(x,y,lab,pos)], vec [(x0,y0,x1,y1,lab,dash)], steps [(x,y,dx,dy)], curve (f, farbe)"""
    u = max(u, 1.0 if LEVEL == 1 else 0.75)
    t = [r"\begin{tikzpicture}[x=%.2fcm,y=%.2fcm,font=\sffamily]" % (u, u)]
    t.append(r"\draw[black!50,line width=0.5pt,step=1] (%d,%d) grid (%d,%d);" % (xmin, ymin, xmax, ymax))
    t.append(r"\draw[black,line width=1pt,-{Latex[length=2.5mm]}] (%g,0) -- (%g,0) node[right] {$x$};" % (xmin - 0.3, xmax + 0.6))
    t.append(r"\draw[black,line width=1pt,-{Latex[length=2.5mm]}] (0,%g) -- (0,%g) node[above] {$y$};" % (ymin - 0.3, ymax + 0.6))
    if nums:
        for i in range(xmin, xmax + 1):
            if i: t.append(r"\node[below,font=\sffamily\small] at (%d,0) {%s};" % (i, nz(i)))
        for j in range(ymin, ymax + 1):
            if j: t.append(r"\node[left,font=\sffamily\small] at (0,%d) {%s};" % (j, nz(j)))
    if curve:
        f, col = curve; ptsc = []
        x = xmin
        while x <= xmax + 1e-9:
            y = f(x)
            if ymin - 0.2 <= y <= ymax + 0.2: ptsc.append("(%.2f,%.2f)" % (x, y))
            x += 0.1
        if ptsc: t.append(r"\draw[%s,line width=1.3pt] plot[smooth] coordinates {%s};" % (col, " ".join(ptsc)))
    for (x, y, dx, dy) in steps:
        t.append(r"\draw[flaecheD,line width=1.2pt,dashed] (%g,%g) -- ++(%g,0) -- ++(0,%g);" % (x, y, dx, dy))
        t.append(r"\node[text=flaecheD,font=\sffamily\bfseries\small,%s] at (%g,%g) {%s};" % ("above" if (dy < 0 or y == 0) else "below", x + dx / 2, y, nz(dx)))
        t.append(r"\node[text=flaecheD,font=\sffamily\bfseries\small,right] at (%g,%g) {%s};" % (x + dx, y + dy / 2, nz(dy)))
    for v in vec:
        x0, y0, x1, y1, lab = v[:5]; dash = len(v) > 5 and v[5]
        t.append(r"\draw[hoeheD,line width=1.6pt,-{Latex[length=3mm]}%s] (%g,%g) -- (%g,%g)%s;" % (",dashed" if dash else "", x0, y0, x1, y1, (r" node[midway,above left,text=hoeheD,font=\sffamily\bfseries\small] {%s}" % lab) if lab else ""))
    for p in pts:
        x, y, lab = p[:3]; pos = p[3] if len(p) > 3 else "above right"
        t.append(r"\fill[black] (%g,%g) circle (%.2f);" % (x, y, 0.15 / u))
        if lab and labels: t.append(r"\node[%s,text=breiteD,font=\sffamily\bfseries\small] at (%g,%g) {%s};" % (pos, x, y, lab))
    t.append(r"\end{tikzpicture}")
    return pic("\n".join(t))


def koordleer(xmin, xmax, ymin, ymax, u=0.5):
    return koord(xmin, xmax, ymin, ymax, u=u)


def stelltafel(cols, rows, leer=False, w=1.3):
    """Stellenwerttafel: cols ['H','Z','E'], rows Listen von Einträgen ('' = leer)"""
    spec = "|" + "|".join(["p{%.1fcm}" % w] * len(cols)) + "|"
    t = [r"{\renewcommand{\arraystretch}{1.5}\begin{tabular}{%s}\hline" % spec.replace("p{", r">{\centering\arraybackslash}p{"), " & ".join(r"\textbf{%s}" % c for c in cols) + r"\\\hline"]
    for r in rows: t.append(" & ".join(str(x) for x in r) + r"\rule[-2.5mm]{0pt}{8mm}\\\hline")
    t.append(r"\end{tabular}}")
    return r"\adjustbox{max width=\linewidth}{" + "\n".join(t) + "}"


# ------------------------------------------------------------------ Seitenbausteine
def erklaer(links, rechts=None, lw="0.52"):
    if rechts is None: return r"\begin{erklaer}" + links + r"\end{erklaer}"
    rw = "%.2f" % (0.96 - float(lw))
    return r"\begin{erklaer}\begin{minipage}[c]{%s\linewidth}%s\end{minipage}\hfill\begin{minipage}[c]{%s\linewidth}\centering %s\end{minipage}\end{erklaer}" % (lw, links, rw, rechts)
def erklaer2(text, bild):
    return r"\begin{erklaer}" + text + r"\par\medskip{\centering " + bild + r"\par}\end{erklaer}"
def merke(t): return r"\begin{merke}\large " + t + r"\end{merke}"
def jetztdu(intro, cells, gap="6mm", spalten=2, titel="Jetzt du"):
    body = zwei(cells, gap) if spalten == 2 else (r"\par\vspace{%s}" % gap + "\n").join(cells)
    return r"\begin{jetztdu}[%s]%s\par\medskip" % (titel, intro) + "\n" + body + r"\end{jetztdu}"
def zellen(cells, gap="6mm", spalten=2):
    if gap == "fill":
        if spalten == 2: cells = [cells[i] + (r"\hfill" + cells[i + 1] if i + 1 < len(cells) else "") for i in range(0, len(cells), 2)]
        return (r"\par\vfill" + "\n").join(cells)
    return zwei(cells, gap) if spalten == 2 else (r"\par\vspace{%s}" % gap + "\n").join(cells)
def A(i, t):
    if t.startswith(r"\adjustbox"): t = r"\par\smallskip " + t
    return r"\aufg{%s)} %s" % (ABC[i], t)
def M(t, w="0.48"): return mini(t, w)

def ueben(H, nr, titel, hinweis, cells, kontr, gap="fill", spalten=2):
    H.weiter()
    lst = H.L.get(H.cur, [])
    for k in range(getattr(H, "_mark", len(lst)), len(lst)):
        lab, a, t = lst[k]; lst[k] = (H.lab, "Üben " + a, t)
    H.add(r"\schritt{%s %s · Üben}{%s}{\niveau{%d}}" % (ART[H.N], nr, titel, H.N), r"{\large %s}\par\medskip" % hinweis, zellen(cells, gap, spalten), kontrolle(kontr, int(str(nr)[0]) if str(nr)[0].isdigit() else 0) if kontr else r"\par\vfill", r"\newpage")

def legende(H, woerter, qrtext, extra=""):
    H.add(r"""\thispagestyle{info}
\section*{\sffamily\color{navy}Dein Konzeptheft}
\begin{itemize}\setlength\itemsep{2mm}
\item Lies die Erklärung im Kasten. Schau dir das Bild genau an.
\item Sprich den \textbf{Merksatz} laut nach.
\item Übe bei \textbf{Jetzt du} und auf den Seiten \textbf{Üben}. Schreibe jeden Zwischenschritt in die Kästchen.
\item Unten auf den Übungsseiten stehen die Ergebnisse durcheinander. So kannst du dich selbst kontrollieren.
\item Hinten im Heft findest du die Lösungen mit Rechenweg.
\end{itemize}""" + extra + r"""
\subsection*{\sffamily\color{navy}Wörter, die du brauchst}
""" + woerter + qr_box(qrtext) + r"\newpage")

def _sm(m): return r"\tikz[baseline=-0.7ex]{\draw[line width=0.8pt] (0,0) circle (0.3); \fill (-0.1,0.08) circle (0.035); \fill (0.1,0.08) circle (0.035); \draw[line width=0.8pt] (-0.15,%s) .. controls (0,%s) .. (0.15,%s);}" % m
SMILEYS = _sm(("-0.1", "-0.22", "-0.1")) + r"\,\," + _sm(("-0.14", "-0.14", "-0.14")) + r"\,\," + _sm(("-0.18", "-0.06", "-0.18"))
def selbstcheck(H, zeilen, stufen=None):
    """zeilen: [(Ich kann ..., Prüfaufgabe, Lösung)]; stufen: Stufennummer je Zeile für den Rückweg"""
    stufen = stufen or list(range(1, len(zeilen) + 1))
    labs = {t.split(" – ")[0]: l for t, l in H.inh}
    H.kopf("", "Selbstcheck", "Löse die Prüfaufgabe. Kreuze dann an, wie sicher du bist. Noch nicht sicher? Dann geh zurück zur Seite in der letzten Spalte.", art="Zum Schluss")
    rows = []
    for i, (k, a, s) in enumerate(zeilen):
        lab = labs.get("%s %d" % (ART[H.N], stufen[i]))
        rows.append(r"%d & %s & %s & %s & %s \\[2mm]\hline" % (i + 1, k, a, SMILEYS, (r"S.\,\pageref{%s}" % lab) if lab else ""))
        H.sol("%d)" % (i + 1), s)
    H.add(r"""{\renewcommand{\arraystretch}{1.6}\begin{tabular}{|c|>{\raggedright\arraybackslash}p{4.0cm}|>{\raggedright\arraybackslash}p{5.4cm}|c|c|}\hline
 & \textbf{Ich kann …} & \textbf{Prüfaufgabe} & \textbf{\small sicher \enspace fast \enspace noch nicht} & \textbf{\small zurück}\\\hline
""" + "\n".join(rows) + r"\end{tabular}}\newpage")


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
