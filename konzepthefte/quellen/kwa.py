# Konzeptheft 8: Waage – Basis, Standard, Plus
from heftlib import *

LV = int(os.environ.get("LEVEL", "1"))
TIT = "Waage"
MI = "$-$"


def basis():
    H = Heft(8, "kwa", 1, TIT, "Gleich heißt gleich schwer:\\\\ergänzen, wegnehmen, die Box knacken.", waage(["x", "3"], ["8"], W=9),
             "Verstehen mit Bild \\enspace·\\enspace Üben mit Bild \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Das Gleichheitszeichen bedeutet \enquote{ist gleich viel wie}, nicht \enquote{das Ergebnis kommt}. An der Waage wird das sichtbar. Daraus entwickeln sich Ergänzungsaufgaben, Gleichungen mit beiden Seiten und das Lösen von Gleichungen mit einer Box (Variable).\par\smallskip
\textbf{Bild.} Gewichte tragen Zahlen, die Box ist unbekannt. Was auf einer Seite weggenommen wird, wird auch auf der anderen weggenommen.\par\smallskip
\textbf{Zwischenschritte.} Bei jeder Box-Aufgabe wird der Schritt notiert (\enquote{beide Seiten minus 3}), dann die neue Waage.\par\smallskip
\textbf{Häufige Fehler.} 4 + 5 = $\square$ + 3 wird mit 9 gefüllt. Bei der Box wird nur auf einer Seite weggenommen.""")
    legende(H, r"""\begin{tabular}{@{}ll@{}}
\textbf{die Waage} & zwei Schalen; im Gleichgewicht sind beide gleich schwer\\
\textbf{das Gleichheitszeichen} & = heißt: links ist gleich viel wie rechts\\
\textbf{das Gewicht} & eine bekannte Zahl\\
\textbf{die Box} & eine unbekannte Zahl, oft x genannt\\
\textbf{die Gleichung} & eine Waage im Gleichgewicht, mit Zahlen geschrieben\\
\end{tabular}""", "Der QR-Code öffnet das Konzept „Waage“ in den Seifferts Mathe-Werkzeugen.")

    H.kopf(1, "Das Gleichheitszeichen", "")
    H.add(erklaer(r"""Links liegen 3 und 4. Rechts liegt 7.\par
3 + 4 ist gleich viel wie 7: Die Waage ist im \textbf{Gleichgewicht}.\par\medskip
\textbf{3 + 4 = 7} \enspace und auch \enspace \textbf{7 = 3 + 4}""", waage(["3", "4"], ["7"], W=7.5), lw="0.5"))
    H.add(merke("Das Zeichen = heißt: Links ist gleich viel wie rechts.\\par Das Zeichen ≠ heißt: nicht gleich viel. Ist eine Seite schwerer, kippt die Waage."))
    J = [(["2", "5"], ["7"], True), (["4", "4"], ["9"], False), (["6"], ["1", "5"], True), (["3", "3"], ["2", "4"], True)]
    cells = []
    for i, (L, R, ok) in enumerate(J):
        sl, sr = sum(map(int, L)), sum(map(int, R))
        cells.append(M(A(i, waage(L, R, W=6.5, tilt=(sl > sr) - (sl < sr)) + r"\par\smallskip %s \enspace %s \enspace %s\par\smallskip Gleichgewicht (ja/nein)? %s" % (" + ".join(L), lz(0.6), " + ".join(R), lz(1.2)))))
        H.sol(A(i, ""), "%s %s %s; %s" % (" + ".join(L), "=" if ok else "≠", " + ".join(R), "ja" if ok else "nein"))
    H.add(jetztdu("Setze = oder ≠ ein. Ist die Waage im Gleichgewicht?", cells, "5mm"), r"\newpage")
    U = [("5 + 3", "8"), ("9", "4 + 6"), ("2 + 7", "3 + 6"), ("10", "5 + 5"), ("4 + 4", "3 + 6"), ("6 + 2", "1 + 7")]
    cells = []
    for i, (l, r) in enumerate(U):
        ok = eval(l) == eval(r)
        cells.append(M(A(i, waage(l.split(" + "), r.split(" + "), W=6.5, tilt=(eval(l) > eval(r)) - (eval(l) < eval(r))) + r"\par\smallskip %s \enspace %s \enspace %s" % (l, lz(0.6), r))))
        H.sol(A(i, ""), "%s %s %s" % (l, "=" if ok else "≠", r))
    ueben(H, 1, "Das Gleichheitszeichen", "Rechne beide Seiten aus. Setze = oder ≠ ein.", cells, ["8 = 8", "9 ≠ 10", "9 = 9", "10 = 10", "8 ≠ 9", "8 = 8"])

    H.kopf(2, "Ergänzen an der Waage", "")
    H.add(erklaer(r"""\textbf{7 + $\square$ = 10}\par Links fehlt etwas, damit beide Seiten gleich schwer sind.\par
Ich ergänze: 7 + \textbf{3} = 10.""", waage(["7", "?"], ["10"], W=7.5), lw="0.5"))
    H.add(merke("Ich frage: Wie viel fehlt, damit beide Seiten gleich schwer sind?"))
    J = [(["5", "?"], ["9"]), (["?", "6"], ["14"]), (["12"], ["8", "?"]), (["?", "3"], ["11"])]
    cells = []
    for i, (L, R) in enumerate(J):
        known = sum(int(x) for x in L + R if x != "?")
        tot = int(R[0]) if "?" in L else int(L[0])
        miss = tot - (known - tot)
        cells.append(M(A(i, waage(L, R, W=6.5) + r"\par\smallskip %s = %s" % (" + ".join(L).replace("?", lz(0.8)), " + ".join(R).replace("?", lz(0.8))))))
        H.sol(A(i, ""), "Es fehlt %d" % miss)
    H.add(jetztdu("Welche Zahl gehört zum Fragezeichen? Schreibe sie ins Kästchen.", cells, "5mm"), r"\newpage")
    U = [("4 + ?", "10"), ("? + 8", "15"), ("20", "? + 12"), ("? + 7", "13"), ("16", "9 + ?"), ("? + 25", "40")]
    cells = []
    for i, (l, r) in enumerate(U):
        Ls, Rs = l.split(" + "), r.split(" + ")
        tot = int(r) if "?" in l else int(l)
        known = sum(int(x) for x in (Ls if "?" in l else Rs) if x != "?")
        cells.append(M(A(i, waage(Ls, Rs, W=6.5) + r"\par\smallskip %s = %s" % (l.replace("?", lz(0.8)), r.replace("?", lz(0.8))))))
        H.sol(A(i, ""), str(tot - known))
    ueben(H, 2, "Ergänzen", "Schreibe die fehlende Zahl ins Kästchen.", cells, ["6", "7", "8", "6", "7", "15"])

    H.kopf(3, "Rechnungen auf beiden Seiten", "")
    H.add(erklaer(r"""\textbf{4 + 5 = $\square$ + 3}\par
Links: 4 + 5 = 9. Rechts muss auch 9 sein.\par
$\square$ + 3 = 9, also $\square$ = \textbf{6}.\par\medskip
Achtung: Nicht 9 in das Kästchen schreiben!""", waage(["4", "5"], ["?", "3"], W=7.5), lw="0.5"))
    H.add(merke("Ich rechne zuerst die volle Seite aus. Dann ergänze ich die andere Seite."))
    J = [("6 + 2", "? + 5"), ("3 + 9", "? + 4"), ("10 + 5", "8 + ?"), ("7 + 7", "? + 10")]
    cells = []
    for i, (l, r) in enumerate(J):
        tot = eval(l); k = int([x for x in r.split(" + ") if x != "?"][0])
        cells.append(M(A(i, waage(l.split(" + "), r.split(" + "), W=6.5) + r"\par\smallskip Links: %s \enspace Also: %s = %s" % (lz(0.8), l, r.replace("?", lz(0.8))))))
        H.sol(A(i, ""), "Links %d; %s = %s" % (tot, l, r.replace("?", str(tot - k))))
    H.add(jetztdu("Rechne erst links. Dann ergänze rechts.", cells, "5mm"), r"\newpage")
    U = [("5 + 4", "? + 6"), ("8 + 8", "10 + ?"), ("12 + 3", "? + 9"), ("9 + 6", "7 + ?"), ("20 + 5", "? + 15"), ("11 + 9", "? + 14")]
    cells = []
    for i, (l, r) in enumerate(U):
        tot = eval(l); k = int([x for x in r.split(" + ") if x != "?"][0])
        cells.append(M(A(i, waage(l.split(" + "), r.split(" + "), W=6.5) + r"\par\smallskip Links: %s \enspace Also: %s = %s" % (lz(0.8), l, r.replace("?", lz(0.8))))))
        H.sol(A(i, ""), str(tot - k))
    ueben(H, 3, "Rechnungen auf beiden Seiten", "Rechne zuerst die Seite ohne Fragezeichen aus. Ergänze dann die andere Seite.", cells, [str(eval(l) - int([x for x in r.split(" + ") if x != "?"][0])) for l, r in U])

    H.kopf(4, "Die Box knacken", "")
    H.add(erklaer(r"""\textbf{x + 3 = 8}: In der Box steckt eine unbekannte Zahl x.\par
Ich nehme auf \textbf{beiden Seiten} 3 weg. Die Waage bleibt im Gleichgewicht.\par
Übrig: \textbf{x = 5}.\par Probe: 5 + 3 = 8.""", waage(["x", "3"], ["8"], W=7.5) + r"\par\smallskip " + waage(["x"], ["5"], W=7.5), lw="0.5"))
    H.add(merke("Was ich links wegnehme, nehme ich auch rechts weg. So bleibt die Waage im Gleichgewicht."))
    J = [(4, 9), (6, 10)]
    cells = []
    for i, (a, c) in enumerate(J):
        cells.append(M(A(i, waage(["x", str(a)], [str(c)], W=6.5) + r"\par\smallskip x + %d = %d \enspace | beide Seiten $-$ %d\par\smallskip x = %s \enspace Probe: %s + %d = %d" % (a, c, a, lz(0.8), lz(0.8), a, c))))
        H.sol(A(i, ""), "x = %d; Probe %d + %d = %d" % (c - a, c - a, a, c))
    H.add(jetztdu("Nimm auf beiden Seiten gleich viel weg. Hinter dem Strich steht, was du tust.", cells, "5mm"), r"\newpage")
    U = [(5, 12), (8, 13), (3, 20), (9, 18), (10, 25), (6, 14)]
    cells = []
    for i, (a, c) in enumerate(U):
        cells.append(M(A(i, waage(["x", str(a)], [str(c)], W=6.5) + r"\par\smallskip x + %d = %d \enspace | $-$ %s\par\smallskip x = %s \enspace Probe: \linie" % (a, c, lz(0.7), lz(0.8)))))
        H.sol(A(i, ""), "| − %d; x = %d" % (a, c - a))
    ueben(H, 4, "Die Box knacken", "Schreibe hinter den Strich, was du auf beiden Seiten wegnimmst. Mache die Probe.", cells, [str(c - a) for a, c in U])

    H.kopf(5, "Mehrere Boxen", "")
    H.add(erklaer(r"""\textbf{2x + 1 = 7}: zwei gleiche Boxen und ein Gewicht 1.\par
Beide Seiten $-$ 1: \enspace 2x = 6.\par
Zwei Boxen wiegen 6, eine Box wiegt die Hälfte: \textbf{x = 3}.\par Probe: 2 \mal 3 + 1 = 7.""", waage(["x", "x", "1"], ["7"], W=7.5), lw="0.5"))
    H.add(merke("Ich nehme erst die Gewichte weg. Dann teile ich durch die Anzahl der Boxen."))
    J = [(2, 0, 8), (3, 0, 12), (2, 3, 13), (3, 2, 14)]
    cells = []
    for i, (k, a, c) in enumerate(J):
        if a == 0:
            cells.append(M(A(i, waage(["x"] * k, [str(c)], W=6.5) + r"\par\smallskip %dx = %d \enspace | : %d\par\smallskip x = %s\par\smallskip {\small Die %d wird gleich auf %d Boxen verteilt.}" % (k, c, k, lz(0.8), c, k))))
            H.sol(A(i, ""), "x = %d" % (c // k))
        else:
            cells.append(M(A(i, waage(["x"] * k + [str(a)], [str(c)], W=6.5) + r"\par\smallskip %dx + %d = %d \enspace | $-$ %d\par\smallskip %dx = %s \enspace | : %d\par\smallskip x = %s" % (k, a, c, a, k, lz(0.8), k, lz(0.8)))))
            H.sol(A(i, ""), "%dx = %d; x = %d" % (k, c - a, (c - a) // k))
    H.add(jetztdu("Bei a) und b) teilst du nur. Bei c) und d) nimmst du zuerst weg, dann teilst du.", cells, "5mm"), r"\newpage")
    U = [(2, 4, 10), (3, 3, 18), (5, 2, 22), (2, 7, 19), (4, 4, 24), (3, 6, 30)]
    cells = []
    for i, (k, a, c) in enumerate(U):
        cells.append(M(A(i, waage(["x"] * k + [str(a)], [str(c)], W=6.5) + r"\par\smallskip %dx + %d = %d \enspace | %s\par\smallskip %dx = %s \enspace | %s\par\smallskip x = %s" % (k, a, c, lz(0.8), k, lz(0.9), lz(0.8), lz(0.8)))))
        H.sol(A(i, ""), "| − %d → %dx = %d | : %d → x = %d" % (a, k, c - a, k, (c - a) // k))
    ueben(H, 5, "Mehrere Boxen", "Nimm zuerst weg. Teile dann. Schreibe jeden Schritt hinter den Strich.", cells, [str((c - a) // k) for k, a, c in U])

    selbstcheck(H, [
        ("das Gleichheitszeichen richtig setzen.", r"6 + 3 \enspace %s \enspace 4 + 5" % lz(0.6), "="),
        ("an der Waage ergänzen.", r"%s + 9 = 15" % lz(0.8), "6"),
        ("Rechnungen auf beiden Seiten lösen.", r"7 + 6 = %s + 8" % lz(0.8), "5"),
        ("die Box knacken.", r"x + 7 = 12, \enspace x = %s" % lz(0.8), "5"),
        ("mehrere Boxen lösen.", r"3x + 2 = 17, \enspace x = %s" % lz(0.8), "5")])
    H.finish()


def standard():
    H = Heft(8, "kwa", 2, TIT, "Gleichungen ohne Bild:\\\\umformen wie an der Waage.", waage(["x", "x", "x", "2"], ["x", "8"], W=9),
             "Trainieren ohne Bild \\enspace·\\enspace Brücken zum Fachunterricht \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Gleichungen werden wie Waagen gelöst: Auf beiden Seiten wird dasselbe getan. Trainiert werden Gleichungen mit einem Schritt, mit zwei Schritten, mit x auf beiden Seiten und mit Klammern sowie das Aufstellen aus Sachaufgaben.\par\smallskip
\textbf{Zwischenschritte.} Jede Umformung steht rechts hinter einem senkrechten Strich (| $-$ 2). Die Probe gehört immer dazu.""")
    H.kopf("", "Kurz und bündig: Gleichungen", "", art="Vorweg")
    H.add(erklaer(r"""\textbf{Ein Schritt:} \enspace x + 7 = 15 \enspace | $-$ 7 \enspace→ x = 8\par\smallskip
\textbf{Zwei Schritte:} \enspace 3x + 2 = 17 \enspace | $-$ 2 \enspace→ 3x = 15 \enspace | : 3 \enspace→ x = 5\par\smallskip
\textbf{x auf beiden Seiten:} \enspace 5x + 1 = 2x + 13 \enspace | $-$ 2x \enspace→ 3x + 1 = 13\par\smallskip
\textbf{Klammer:} \enspace 2(x + 3) = 14 \enspace | : 2 \enspace→ x + 3 = 7\par\smallskip
\textbf{Probe:} \enspace x einsetzen, beide Seiten ausrechnen, vergleichen"""))
    H.add(merke("Was ich auf einer Seite tue, tue ich auch auf der anderen. Ich schreibe es hinter den Strich."))
    H.add(qr_box("Der QR-Code öffnet das Konzept „Waage“ in den Seifferts Mathe-Werkzeugen."), r"\newpage")

    def gl(i, t, sol, lines=3):
        return M(A(i, r"\textbf{%s}\par\smallskip " % t + r"\par\smallskip ".join([r"\linie \enspace | %s" % lz(1.2)] * (lines - 1)) + r"\par\smallskip x = %s \enspace Probe: \linie" % lz(1.0)))
    H.kopf(1, "Ein Schritt", "Ein Schritt auf beiden Seiten genügt. Er heißt Umformung. Schreibe ihn hinter den Strich.")
    T1 = [("x + 12 = 30", "| − 12; x = 18"), ("x $-$ 8 = 15", "| + 8; x = 23"), ("x + 2,5 = 7", "| − 2,5; x = 4,5"), ("6x = 42", "| : 6; x = 7"), ("x : 4 = 9", "| · 4; x = 36"), ("45 = x + 17", "| − 17; x = 28"), ("x $-$ 13 = $-$4", "| + 13; x = 9"), ("0,5x = 6", "| : 0,5; x = 12")]
    cells = []
    for i, (t, s) in enumerate(T1):
        cells.append(gl(i, t, s, 2)); H.sol(A(i, t.replace("$-$", "−")), s)
    H.add(zellen(cells, "8mm"))
    H.add(kontrolle([s.rsplit("x = ", 1)[1] for t, s in T1], 81), r"\newpage")

    H.kopf(2, "Zwei Schritte", "Erst die Zahl ohne x wegbringen, dann durch die Zahl vor x teilen.")
    T2 = [("3x + 4 = 19", "| − 4 → 3x = 15 | : 3 → x = 5"), ("5x $-$ 7 = 28", "| + 7 → 5x = 35 | : 5 → x = 7"), ("2x + 9 = 25", "| − 9 → 2x = 16 | : 2 → x = 8"), ("4x $-$ 3 = 1", "| + 3 → 4x = 4 | : 4 → x = 1"),
          ("7x + 1,5 = 22,5", "| − 1,5 → 7x = 21 | : 3 → x = 3"), ("x : 3 + 5 = 11", "| − 5 → x : 3 = 6 | · 3 → x = 18"), ("10 = 2x $-$ 6", "| + 6 → 16 = 2x | : 2 → x = 8"), ("6x + 8 = 8", "| − 8 → 6x = 0 | : 6 → x = 0")]
    T2[4] = ("7x + 1,5 = 22,5", "| − 1,5 → 7x = 21 | : 7 → x = 3")
    cells = []
    for i, (t, s) in enumerate(T2):
        cells.append(gl(i, t, s, 3)); H.sol(A(i, t.replace("$-$", "−")), s)
    H.add(zellen(cells, "7mm"))
    H.add(kontrolle([s.rsplit("x = ", 1)[1] for t, s in T2], 82), r"\newpage")

    H.kopf(3, "x auf beiden Seiten", "Zuerst alle x auf eine Seite bringen: Nimm die kleinere Anzahl x auf beiden Seiten weg.")
    H.add(erklaer2(r"""\textbf{3x + 2 = x + 8}: Ich nehme auf beiden Seiten eine Box weg: \enspace 2x + 2 = 8.\par Dann $-$ 2: \enspace 2x = 6. \enspace Dann : 2: \enspace x = 3.""", waage(["x", "x", "x", "2"], ["x", "8"], W=10)))
    T3 = [("5x + 1 = 2x + 13", "| − 2x → 3x + 1 = 13 | − 1 → 3x = 12 | : 3 → x = 4"), ("4x + 6 = x + 21", "| − x → 3x + 6 = 21 | − 6 → 3x = 15 | : 3 → x = 5"), ("7x $-$ 4 = 3x + 8", "| − 3x → 4x − 4 = 8 | + 4 → 4x = 12 | : 4 → x = 3"),
          ("x + 20 = 3x $-$ 4", "| − x → 20 = 2x − 4 | + 4 → 24 = 2x | : 2 → x = 12")]
    cells = []
    for i, (t, s) in enumerate(T3):
        cells.append(M(A(i, r"\textbf{%s}\par\smallskip " % t + r"\par\smallskip ".join([r"\linie"] * 4) + r"\par\smallskip x = %s \enspace Probe: \linie" % lz(1.0)))); H.sol(A(i, t.replace("$-$", "−")), s)
    H.add(r"\aufg{1}Jetzt ohne Kästchen für die Umformung. Schreibe sie hinter einen Strich.\par\medskip" + zellen(cells, "6mm"))
    H.add(kontrolle([s.rsplit("x = ", 1)[1] for t, s in T3], 83), r"\newpage")

    H.kopf(4, "Klammern", "Entweder erst die Klammer ausmultiplizieren oder beide Seiten durch die Zahl vor der Klammer teilen.")
    T4 = [("2(x + 3) = 14", "| : 2 → x + 3 = 7 | − 3 → x = 4"), ("5(x $-$ 1) = 30", "| : 5 → x − 1 = 6 | + 1 → x = 7"), ("3(2x + 1) = 27", "| : 3 → 2x + 1 = 9 | − 1 → 2x = 8 | : 2 → x = 4"), ("4(x + 2) = 2x + 18", "4x + 8 = 2x + 18 | − 2x → 2x + 8 = 18 | − 8 → 2x = 10 | : 2 → x = 5"),
          ("2(x + 5) = 3(x + 1)", "2x + 10 = 3x + 3 | − 2x → 10 = x + 3 | − 3 → x = 7"), ("6 + 2(x $-$ 4) = 12", "6 + 2x − 8 = 12: 2x − 2 = 12 | + 2 → 2x = 14 | : 2 → x = 7")]
    cells = []
    for i, (t, s) in enumerate(T4):
        cells.append(M(A(i, r"\textbf{%s}\par\smallskip " % t + kfeld(3.0, 7.5) + r"\par\smallskip x = %s \enspace Probe: \linie" % lz(1.0)))); H.sol(A(i, t.replace("$-$", "−")), s)
    H.add(r"\aufg{1}Ohne Gerüst. Schreibe jede Zeile mit Umformung ins Rechenfeld.\par\medskip" + zellen(cells, "6mm"))
    H.add(kontrolle([s.rsplit("x = ", 1)[1] for t, s in T4], 84), r"\newpage")

    H.kopf(5, "Gleichungen aufstellen", "Schreibe zuerst auf, was x ist. Dann die Gleichung, dann die Lösung und einen Antwortsatz.")
    T5 = [("Lea denkt sich eine Zahl. Sie nimmt sie mal 4 und addiert 7. Sie erhält 39. Welche Zahl denkt sich Lea?", "x = Leas Zahl; 4x + 7 = 39; x = 8"), ("Ein Rechteck ist 3 cm länger als breit. Sein Umfang (alle vier Seiten zusammen) ist 30 cm. Wie breit ist es?", "x + x + 3 + x + x + 3 = 30: 4x + 6 = 30; x = 6 cm breit, 9 cm lang"),
          ("Tom ist 3 Jahre älter als Mia. Zusammen sind sie 25 Jahre alt. Wie alt sind Tom und Mia?", "x = Alter von Mia; x + x + 3 = 25; x = 11: Mia ist 11, Tom 14"), ("Ein Taxi kostet 4 € Grundpreis und 2,50 € pro km. Die Fahrt kostete 29 €. Wie weit war sie?", "4 + 2,5x = 29; x = 10 km")]
    for i, (t, s) in enumerate(T5):
        H.add(r"\aufg{%d}%s\par\smallskip x ist: \linie\par\smallskip Gleichung: \linie\par\smallskip" % (i + 1, t) + kfeld(4.0) + r"\par\smallskip Lösung: x = %s" % lz(1.2) + antwort(1) + ("" if i == 1 else r"\par\vspace{8mm}"))
        H.sol("%d)" % (i + 1), s)
        if i == 1: H.weiter()  # Aufgabe 3 und 4 stehen auf der nächsten Seite
    H.add(r"\newpage")

    H.kopf("A", "Zwei Waagen: Gleichungssysteme", "Zwei Waagen gelten gleichzeitig. Ich verbinde sie, bis nur noch eine Unbekannte übrig ist.", art="Brücke")
    H.add(erklaer2(r"""\textbf{x + y = 10} \enspace und \enspace \textbf{x $-$ y = 2}\par
\textbf{Addieren:} +y und $-$y heben sich auf. 2x = 12, also x = 6. Einsetzen: 6 + y = 10, y = 4.\par
\textbf{Subtrahieren:} Steht in beiden +y, ziehe ich ab: 2x + y = 11 und x + y = 7, also x = 4.\par
\textbf{Einsetzen:} Bei y = 2x schreibe ich 2x für y: x + y = 15 wird x + 2x = 15.\par
Bild zu x + y = 10 und x = y + 2 (dasselbe wie x $-$ y = 2):""", waage(["x", "y"], ["10"], W=7).replace(r"max width=\linewidth", r"max width=0.44\linewidth") + r"\hfill" + waage(["x"], ["y", "2"], W=7).replace(r"max width=\linewidth", r"max width=0.44\linewidth")))
    TA = [("x + y = 12, x − y = 4", "2x = 16: x = 8, y = 4"), ("x + y = 9, x − y = 1", "x = 5, y = 4"), ("2x + y = 11, x + y = 7", "subtrahieren: x = 4, y = 3"), ("x + 2y = 10, x + y = 7", "subtrahieren: y = 3, x = 4"), ("y = 2x, x + y = 15", "einsetzen: 3x = 15, x = 5, y = 10"), ("3x + y = 14, x + y = 6", "subtrahieren: 2x = 8, x = 4, y = 2")]
    cells = []
    for i, (t, s) in enumerate(TA):
        cells.append(M(A(i, r"\textbf{%s}\par\smallskip " % t.replace("−", "$-$") + kfeld(2.0, 7.0) + r"\par\smallskip x = %s, \enspace y = %s" % (lz(0.8), lz(0.8)))))
        H.sol(A(i, t), s)
    H.add(zellen(cells, "6mm") + r"\newpage")

    H.kopf("B", "Gleichwertige Terme", "Zwei Terme sind gleichwertig, wenn die Waage für jede Zahl x im Gleichgewicht bleibt.", art="Brücke")
    TB = [("2(x + 3)", "2x + 6", True), ("3x + x", "4x", True), ("(x + 1)²", "x² + 1", False), ("5x $-$ 2x", "3", False), ("x + x + x", "3x", True), ("2(x $-$ 4)", "2x $-$ 4", False)]
    rows = [["%s) %s" % (ABC[k], t), u, " ", " ", " ", " "] for k, (t, u, ok) in enumerate(TB)]
    H.add(r"\aufg{1}Setze x = 1, 2 und 5 ein. Findest du einen Unterschied, sind die Terme nicht gleichwertig. Stimmen alle drei, vermute ich Gleichwertigkeit und prüfe mit Rechengesetzen (Ausmultiplizieren, Zusammenfassen). Verbessere falsche rechte Terme.\par\medskip" + stelltafel(["Term links", "Term rechts", "x = 1", "x = 2", "x = 5", r"gleich-\newline wertig?"], rows, w=2.2))
    for i, (t, u, ok) in enumerate(TB):
        corr = {"(x + 1)²": "x² + 2x + 1", "5x $-$ 2x": "3x", "2(x $-$ 4)": "2x − 8"}
        H.sol(A(i, ""), ("ja (Rechengesetz: ausmultiplizieren bzw. zusammenfassen)" if ok else "nein, richtig: " + corr[t]))
    H.add(r"\par\vspace{6mm}\aufg{2}Warum reicht es nicht, nur eine Zahl einzusetzen? Finde ein Beispiel." + antwort(2) + r"\newpage")
    H.sol("2)", "Bei einer Zahl können zufällig beide gleich sein: 2x und x + 2 sind bei x = 2 gleich (4), sonst nicht.")
    H.finish()


def plus():
    H = Heft(8, "kwa", 3, TIT, "Waagen erforschen:\\\\Rätsel, Ungleichungen, Sonderfälle.", waage(["x", "x", "2"], ["x", "x", "5"], W=9, tilt=-1),
             "Waagerätsel \\enspace·\\enspace Ungleichungen \\enspace·\\enspace Sonderfälle \\enspace·\\enspace Lösungen")
    H.lehrer(r"""\textbf{Ziel.} Für Kinder, die Gleichungen sicher lösen. Sie lösen Waagerätsel mit Symbolen, entdecken Gleichungen ohne oder mit unendlich vielen Lösungen, arbeiten mit kippenden Waagen (Ungleichungen) und mit Brüchen.\par\smallskip
\textbf{Zwischenschritte.} Jede Umformung wird notiert; Begründungen enthalten ein \enquote{weil}.""")
    H.kopf(1, "Waagerätsel", "Kreis, Dreieck und Quadrat sind verschiedene Gewichte. Alle Waagen sind im Gleichgewicht.")
    H.add(r"""\aufg{1}\textbf{Waage 1:} Kreis + Kreis = Dreieck. \enspace \textbf{Waage 2:} Dreieck + Kreis = 12. \enspace Wie schwer sind Kreis und Dreieck?\par\smallskip""" + kfeld(2.5) + antwort(1) + r"\par\vspace{3mm}")
    H.sol("1)", "Dreieck = 2 Kreise, also 3 Kreise = 12: Kreis 4, Dreieck 8")
    H.add(r"""\aufg{2}\textbf{Waage 1:} Quadrat + Quadrat = Dreieck + Kreis. \enspace \textbf{Waage 2:} Dreieck = Kreis + Kreis + Kreis. \enspace \textbf{Waage 3:} Kreis = 3. Wie schwer ist das Quadrat?\par\smallskip""" + kfeld(2.5) + antwort(1) + r"\par\vspace{3mm}")
    H.sol("2)", "Dreieck 9, 2 Quadrate = 12, Quadrat 6")
    H.add(r"""\aufg{3}\textbf{Waage 1:} 3 Äpfel = 2 Birnen. \enspace \textbf{Waage 2:} 1 Birne + 1 Apfel = 250 g. Wie schwer ist ein Apfel?\par\smallskip""" + kfeld(2.5) + antwort(1) + r"\par\vspace{3mm}")
    H.sol("3)", "Birne = 1,5 Äpfel; 2,5 Äpfel = 250 g; Apfel 100 g, Birne 150 g")
    H.add(r"\aufg{4}Erfinde ein eigenes Waagerätsel mit zwei Waagen und genau einer Lösung.\par\smallskip" + kfeld(3.0) + r"\newpage")
    H.sol("4)", "individuell")
    H.kopf(2, "Keine oder unendlich viele Lösungen", "Manchmal verschwindet x beim Umformen. Was bedeutet das?")
    T2 = [("2x + 3 = 2x + 5", "2x weg: 3 = 5 ist falsch: keine Lösung"), ("3(x + 2) = 3x + 6", "ausmultipliziert: 3x + 6 = 3x + 6: jede Zahl ist Lösung"), ("4x $-$ 1 = 2(2x + 1)", "4x − 1 = 4x + 2: keine Lösung"), ("5x + 2 = 2 + 5x", "jede Zahl ist Lösung")]
    for i, (t, s) in enumerate(T2):
        H.add(r"\aufg{%d}\textbf{%s} \enspace Forme um. Wie viele Lösungen gibt es?\par\smallskip" % (i + 1, t) + kfeld(1.5) + antwort(1) + r"\par\vspace{3mm}")
        H.sol("%d)" % (i + 1), s)
    H.add(r"\aufg{5}Erkläre an der Waage, warum 2x + 3 = 2x + 5 keine Lösung hat." + antwort(2) + r"\newpage")
    H.sol("5)", "Auf beiden Seiten liegen gleich viele Boxen; rechts liegt mehr Gewicht. Die Waage kippt für jedes x nach rechts.")
    H.kopf(3, "Die Waage kippt: Ungleichungen", "x + 3 < 8 heißt: Die linke Seite ist leichter. Welche Zahlen passen?")
    T3 = [("x + 3 < 8", "x < 5"), ("2x $-$ 1 > 9", "x > 5"), ("3x + 4 ≤ 19", "x ≤ 5"), ("5 $-$ x > 2", "| − 5 → −x > −3 | · (−1), Zeichen dreht sich → x < 3")]
    for i, (t, s) in enumerate(T3):
        H.add(r"\aufg{%d}\textbf{%s}: Forme um. Markiere die ganzen Zahlen, die passen, am Zahlenstrahl.\par\smallskip\linie\par\smallskip\linie\par\smallskip " % (i + 1, t) + r"\begin{minipage}[c]{0.78\linewidth}" + zstrahl(-2, 10, 1, W=14, labs="all") + r"\end{minipage}\hfill x %s" % lz(1.8) + r"\par\vspace{2mm}")
        H.sol("%d)" % (i + 1), s)
    H.add(r"\aufg{5}Warum dreht sich das Zeichen um, wenn man beide Seiten mit $-$1 malnimmt? Probiere mit 2 < 5." + antwort(2) + r"\newpage")
    H.sol("5)", "2 < 5, aber −2 > −5: Am Zahlenstrahl werden die Seiten gespiegelt.")
    H.kopf(4, "Gleichungen mit Brüchen", "Tipp: Mache zuerst die Brüche weg, indem du beide Seiten mit dem Nenner malnimmst.")
    T4 = [(r"\(\dfrac{x}{3}\) + 2 = 7", "| − 2 → \\(\\frac{x}{3}\\) = 5 | · 3 → x = 15"), (r"\(\dfrac{x + 4}{2}\) = 9", "| · 2 → x + 4 = 18 | − 4 → x = 14"), (r"\(\dfrac{x}{2}\) + \(\dfrac{x}{3}\) = 10", "| · 6 → 3x + 2x = 60: x = 12"), (r"\(\dfrac{3x}{4}\) = 18", "| · 4 → 3x = 72 | : 3 → x = 24")]
    for i, (t, s) in enumerate(T4):
        H.add(r"\aufg{%d}\textbf{%s}\par\smallskip" % (i + 1, t) + kfeld(2.0) + r"\par\smallskip x = %s" % lz(1.0) + r"\par\vspace{3mm}")
        H.sol("%d)" % (i + 1), s)
    H.add(r"\newpage")
    H.kopf(5, "Offene Aufgaben", "Mehrere Lösungen sind möglich.")
    H.add(r"\aufg{1}Erfinde drei verschiedene Gleichungen, die alle die Lösung x = 7 haben: eine leichte, eine mit Klammer, eine mit x auf beiden Seiten.\par\smallskip" + kfeld(4.0) + r"\par\vspace{3mm}")
    H.sol("1)", "z.\\,B. x + 5 = 12; 3(x − 2) = 15; 4x − 3 = 2x + 11")
    H.add(r"\aufg{2}Handytarif A: 10 € pro Monat und 5 ct pro Minute. Tarif B: 20 € pro Monat, alle Minuten inklusive. Ab wie vielen Minuten ist B günstiger? Stelle eine Gleichung auf.\par\smallskip" + kfeld(4.0) + antwort(1) + r"\newpage")
    H.sol("2)", "10 + 0,05x = 20: x = 200. Bei mehr als 200 Minuten ist B günstiger.")
    H.finish()


{1: basis, 2: standard, 3: plus}[LV]()
