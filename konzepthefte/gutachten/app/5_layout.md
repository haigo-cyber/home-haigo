# Gutachten 5: Layout und UI-Gestaltung

Gutachter: Layouter und UI-Designer für Lernsoftware und digitale Tafeln.
Gegenstand: Reiter „Grundkonzepte“ in mathe-werkzeuge.html, Version 21.12.2026, Nr. 41.
Grundlage: Screenshots mit Playwright in vier Größen: Tafel 1920×1080, Desktop 1400×900, Tablet 1024×768 und Handy 390×844. Ich habe alle zehn Konzepte mit „Alle Schritte zeigen“ aufgenommen, dazu die eingeklappte Seitenleiste, drei Schrittwechsel, einen Sprung samt Zurück-Leiste und zum Vergleich ein Erklär-Thema. Gemessen habe ich die Bildbreiten, die tatsächliche Schriftgröße in den SVG-Bildern (font-size mal Skalierung), die Kachelmaße der vier Reiter und den Überlauf auf dem Handy. Skripte und Bilder liegen in /tmp/layout/.
Hinweis: Während meiner Prüfung wurde die Datei schon geändert. Die Schrittüberschriften haben jetzt den Halbgeviertstrich („Klasse 5 – Anteil“), die Seitenleiste zeigt die Namen ohne „Konzept:“, und in kks steht „Ausblick Oberstufe“. Die Kopfzeile und die Tooltips zeigen aber weiter „Konzept: …“. Meine Befunde beziehen sich auf den Stand nach diesen Änderungen.
Gutachten 1 bis 4 habe ich gelesen. Ihre Punkte wiederhole ich nicht. Wo ein Vorgänger etwas nur genannt und an das Layout weitergereicht hat (G1 5.2, G2 2.9 und 4.2, G3 5.3 und 5.4), liefere ich Befund und Maße.

# 1 Gesamturteil

Der Reiter übernimmt das dunkle Kartenlayout der App sauber. Die Schrittkarten, der grüne Knopf „Nächster Schritt“ in der rechten Spalte, die Sprungknöpfe als Pillen und die Schriftfamilie sind dieselben wie in den Erklär-Themen. Wer die App kennt, findet sich sofort zurecht. Die Rechteck-, Streifen-, Waage- und Zahlenstrahlbilder sind an der Tafel gut lesbar (Bildschrift 24 bis 31 px bei 1920 px Breite), und die Farben Blau, Grün und Orange bedeuten dasselbe wie in „Brüche plus und minus“.

Drei Dinge stören die Arbeit an der Tafel. Erstens füllen Kernsatz, Leitbild und ein einzelner Knopf den ersten Bildschirm. Den ersten Schritt sieht man ohne Scrollen nicht vollständig, auf dem Tablet nur seine Überschrift. Zweitens sind die Bilder zu schmal, weil sie auf 34rem begrenzt sind. An der Tafel bleibt rechts neben jedem Bild etwa die halbe Karte leer, und das Koordinatensystem hat 14 px kleine Achsenzahlen, die sich zum Teil überdecken. Drittens liegt die Zurück-Leiste nach einem Sprung unter der Kopfzeile: auf dem Desktop verdeckt, auf dem Tablet ganz aus dem Bild gescrollt. Dazu kommt ein Farbproblem: Das Gelb der Konzepte und das Orange des Quiz und der Ergebnisse liegen nur etwa 8 Grad im Farbton auseinander.

# 2 Die vier Reiter in der Seitenleiste

2.1 Sollte: Die Zeilen im 2×2-Raster sind ungleich hoch. Gemessen bei 1400 px: Lernpfad und Quiz 112 × 62 px, Erklären und Grundkonzepte 112 × 77 px. Bei 1920 px sind es 70 und 87 px, bei 1024 px 56 und 69 px. Ursache: „Grund­konzepte“ bricht am weichen Trennstrich in zwei Zeilen um, die Nachbarkachel „Erklären“ wird mit hochgezogen, die obere Reihe nicht. Das Raster wirkt dadurch schief, und die ausgewählte gelbe Kachel ist größer als die anderen, schon bevor sie angetippt wird.
Vorschlag:
```css
.app:not(.collapsed) .modes { grid-auto-rows: 1fr; }
.app:not(.collapsed) .mode .mt { font-size: .8rem; }
```
Alternativ als Beschriftung nur „Konzepte“ und „Grundkonzepte“ im Tooltip und in der Kopfzeile. Auf dem Handy passt „Grundkonzepte“ in eine Zeile, dort ist alles in Ordnung (112 × 56 px, alle vier gleich).

2.2 Sollte: In der eingeklappten Seitenleiste (67 px breit) stehen die vier Reiter untereinander, ohne Beschriftung (57 × 62 px, ausreichend groß). Darunter folgen die zehn Konzepte nur noch als Symbole von etwa 18 px, ohne Nummer. Mehrere Symbole sind sich zu ähnlich (Zerlegen, Zahlenstrahl, Umkehraufgabe: jeweils waagrechte Striche). Den Namen erfährt man nur über den Tooltip, und der lautet noch „Konzept: Teilen am Rechteck“. An der Tafel gibt es keinen Mauszeiger, also auch keinen Tooltip. Vorschlag: In der eingeklappten Leiste unter jedes Symbol die Nummer 1 bis 10 setzen (die Nummern gibt es in der offenen Leiste schon), Symbol auf 1.4rem vergrößern, Tooltip ohne „Konzept:“.
```css
.app.collapsed .nav-item[data-m="konz"] { flex-direction: column; gap: .1rem; }
.app.collapsed .nav-item[data-m="konz"] svg { width: 1.4rem; height: 1.4rem; }
.app.collapsed .nav-item[data-m="konz"] .n { display: block; font-size: .75rem; }
```
(Klassennamen nach dem tatsächlichen Markup.)

2.3 Kann: Die ausgewählte Reiterkachel (gelber Rahmen, braungelber Grund) und der ausgewählte Listeneintrag (braungelber Balken, gelbe Nummer) haben dieselbe Farbe und fast dieselbe Fläche. Zwei gleich starke Markierungen in einer Spalte konkurrieren. Vorschlag: den Listeneintrag nur mit einem 4 px breiten gelben Balken links und weißer Schrift markieren, ohne Flächenfarbe. So entsteht eine klare Rangfolge: Bereich stark, Eintrag leiser.

# 3 Der erste Bildschirm eines Konzepts

3.1 Muss: Der erste Schritt liegt unter dem Falz. Kernsatz, Leitbild und Steuerkarte stehen in einer Karte über den Schritten. Gemessen in „Teilen am Rechteck“: Der erste Schritt beginnt bei 1920×1080 auf Höhe 765 px, bei 1400×900 auf 670 px, bei 1024×768 auf 630 px. Auf dem Tablet sieht man vom Schritt also nur die Überschrift, an der Tafel nur den oberen Rand des Bildes. In der Waage (kleineres Leitbild) beginnt der Schritt bei 1400 px auf 452 px. Das ist besser, aber das Leitbild und das Bild von Schritt 1 stehen dann wieder beide auf dem Schirm (siehe G3 4.5). Die Lehrkraft muss vor jedem Konzept zuerst scrollen.
Vorschlag ab 1100 px Breite: Kernsatz und Leitbild nebeneinander statt untereinander, Leitbild verkleinert.
```css
@media (min-width: 1100px) {
  html:not(.phone) .kkern { display: grid; grid-template-columns: minmax(0, 1.3fr) minmax(0, 1fr); gap: 1.2rem; align-items: center; }
  html:not(.phone) .kkern svg { max-height: 24vh; width: auto !important; max-width: 100%; margin: 0 !important; }
}
```
Damit wird die Kopfkarte in krd etwa 220 px niedriger, und der erste Schritt mit Bild passt auf allen drei Querformaten in den ersten Bildschirm.

3.2 Sollte: Der Knopf „Kurzerklärung: aus“ steht in neun Konzepten allein in einer eigenen Zeile, mit etwa 60 px Leerraum darüber und darunter (Screenshots desk_kwa_start.png, desk_collapsed.png). Ein einzelner Umschalter wird so zur Zwischenüberschrift und trennt Kernsatz und Schritte optisch. Die übrigen Steuerknöpfe (zurück, alle, neu starten) stehen ohnehin in der Navigationsspalte der Schrittkarte. Vorschlag: den Umschalter in die Navigationsspalte unter „Alle Schritte zeigen“ verschieben oder rechts neben den Kernsatz setzen, und den leeren `<p class="note" id="…Msg">` ohne Inhalt nicht rendern oder mit `.note:empty { display:none }` ausblenden. Wird „Kurzerklärung“ nach G3 5.2 durch „Nur meine Stufe“ ersetzt, gilt dasselbe für den neuen Knopf.

3.3 Kann: Der Kernsatz ist das wichtigste Element des Reiters, sieht aber aus wie eine fette Absatzzeile (21,9 px, Gewicht 700, gelber Strich links). Der Titel in der Kopfzeile ist mit 27 px größer. Vorschlag: Kernsatz auf 1.45rem setzen (an der Tafel etwa 26 px), Zeilenlänge auf 46rem begrenzen, damit er nicht über die ganze Breite von 1580 px läuft (heute bis zu 130 Zeichen je Zeile).
```css
.kkt { font-size: 1.45rem; line-height: 1.3; max-width: 46rem; }
```

# 4 Bildgrößen und Proportionen

4.1 Muss: Die Bilder sind an der Tafel auf die halbe Kartenbreite begrenzt. Alle Konzeptbilder haben `max-width:34rem` (Funktion svg(), Zeile etwa 17270). Bei 1920 px ist die Textspalte der Schrittkarte 1284 px breit. Das breiteste Bild hat 730 px, die meisten liegen zwischen 250 und 660 px. Rechts daneben bleiben 550 bis 1030 px leer. Das Bild ist aber das, was die Klasse aus der letzten Reihe erkennen soll.
Gemessene Breiten bei 1920 px (Bild / verfügbare Breite):
- kks, alle neun Bilder: 254 bis 443 / 1284 px
- krm Punktefeld: 171 px, Kernaufgaben: 227 px
- kbu, alle Bilder: 262 bis 483 px
- kpo Zehnerpotenzen: 245 px, Quadratzahlen: 281 px
- kze Würfelreihen: 462 bis 620 px breit, aber nur 71 px hoch
Vorschlag: Die Grenze an die Bildschirmgröße koppeln und die Höhe als eigentliche Grenze nehmen. Für Tafelbreiten:
```css
@media (min-width: 1600px) {
  [id^="panel-k"] .ubody svg[role="img"] { max-width: 52rem !important; max-height: 52vh; width: auto; }
}
```
Für Bilder mit kleiner Grundfläche (Punktefeld, Kernaufgaben, Zehnerpotenzen, alle Koordinatenbilder) zusätzlich eine Mindesthöhe, damit sie mitwachsen:
```css
[id^="panel-k"] .ubody svg.ksmall { min-height: 18rem; width: auto; }
```
(Klasse ksmall in svg() setzen, wenn die viewBox-Breite unter 400 liegt.) G2 4.2 hat die Größen am Desktop gemessen. Die Ursache ist dieselbe 34rem-Grenze und die kleine viewBox: Das Punktefeld hat eine viewBox von 206 × 152, also wird es nie größer, egal wie breit der Schirm ist.

4.2 Muss: Koordinatenbilder (kks). Die Achsenzahlen sind bei 1920 px 13,7 px groß, die Punktbeschriftungen 18 px. Das ist die kleinste Schrift im ganzen Reiter, kleiner als die Fließtextschrift. Dazu kommen Überdeckungen (Zoom z_kks_laenge.png, z_kks_parabel.png, desk_kks_all.png):
- Die Achsenbeschriftung „y“ liegt auf der obersten Zahl der y-Achse („y“ über „5“), „x“ liegt auf der letzten Zahl der x-Achse („4x“, „5x“, „6x“). Das kommt in allen neun Bildern vor.
- In „Graphen verschieben“ liegt „(2|1)“ auf der x-Achse, „S(2|1)“ berührt die Parabel.
- Im Leitbild steht „6x“ direkt am Rand und wird bei 1400 px angeschnitten.
Vorschlag: viewBox um 30 Einheiten nach rechts und oben erweitern, „x“ und „y“ jenseits der Pfeilspitze setzen (x: rechts neben der Spitze mit text-anchor start, y: links neben der Spitze mit text-anchor end), Achsenzahlen in der viewBox auf font-size 20 statt 15, Punktbeschriftungen mit einem dunklen Rand (paint-order: stroke; stroke: #0d1016; stroke-width: 4px), damit sie über Gitterlinien und Graphen lesbar bleiben.
```css
[id^="panel-k"] svg text { paint-order: stroke; stroke: #0d1016; stroke-width: 4px; stroke-linejoin: round; }
```
Ziel: Achsenzahlen an der Tafel mindestens 22 px.

4.3 Sollte: Uneinheitliche Bildmaßstäbe innerhalb eines Konzepts. Beim Durchschalten springt die Bildgröße von Schritt zu Schritt. In krm: Punktefeld 149 px, Kernaufgaben 198 px, Malkreuz 636 px (bei 1400 px). In kpo: Zehnerpotenzen 214 px, danach Primfaktoren 520 px. In kze: Primfaktorbaum 350 px zwischen zwei Rechtecken mit 636 px. Die Kästchen im Punktefeld sind etwa 20 px groß, die Einheitskästchen in Potenzieren (Quadratzahlen) etwa 45 px. Vorschlag: pro Konzept eine feste Einheit festlegen (zum Beispiel 1 Kästchen oder 1 Punkt = 40 viewBox-Einheiten) und die viewBox danach berechnen. Dann bleibt die Größe beim Weiterschalten ruhig, und gleiche Dinge sehen gleich groß aus. Das passt zu G2 2.6 (Einheitsraster in krm).

4.4 Kann: Bilder stehen links in der Karte. Bei schmalen Bildern (Punktefeld, Zehnerpotenzen, Quadrat) entsteht eine große leere rechte Fläche, und auf der Tafel steht das Bild weit weg vom Mittelpunkt, auf den die Klasse schaut. Vorschlag: Bilder unter 50 % der Textbreite zentrieren.
```css
[id^="panel-k"] .ubody svg[role="img"] { margin-inline: auto !important; }
```
Für die Rechteckbilder mit Beschriftung links (Höhe) gilt das genauso, sie sind symmetrisch aufgebaut.

4.5 Kann: kze Würfelreihen und kan Streifen (Klasse 5, Prozent, Wahrscheinlichkeit) haben ein Seitenverhältnis von etwa 7 : 1. Sie wirken als dünnes Band. Ab 1600 px bekommen sie mit 4.1 mehr Breite; zusätzlich Würfel und Streifenhöhe in der viewBox um ein Drittel erhöhen (Streifen 64 statt 48 Einheiten hoch).

# 5 Lesbarkeit aus 5 m Entfernung

Bezugsgröße: Eine 75-Zoll-Tafel mit 1920 px Breite hat etwa 0,86 mm je Pixel. Als Faustregel aus der Präsentationstechnik braucht man etwa 3 mm Versalhöhe je Meter Leseabstand, für 5 m also etwa 15 mm, das sind rund 17 px Versalhöhe oder eine Schriftgröße von etwa 24 px.

Gemessen bei 1920 px und Schriftgröße 100 %:
| Element | Größe | aus 5 m |
|---|---|---|
| Bildschrift Rechteck, Streifen, Waage | 24 bis 31 px | gut |
| Knopf „Nächster Schritt“ | 22,8 px, 900 | gut |
| Kernsatz | 21,9 px, 700 | knapp |
| Schrittüberschrift | 21,0 px, 700 | knapp |
| Fließtext im Schritt | 18,2 px, 400 | zu klein |
| Sprungknöpfe | 17,3 px | zu klein, für die Klasse aber auch nicht gedacht |
| „Zum Thema:“ grau | 16,8 px, #99a3b1 | zu klein und zu blass |
| Klassenlabel (kkl) gelb | 15,5 px, 700 | zu klein |
| Achsenzahlen kks | 13,7 px | nicht lesbar |
| Punktefeld krm, Zahlen | 18,2 px | zu klein |

5.1 Sollte: Ab 1600 px die Grundschrift im Konzept-Reiter anheben. Es gibt einen Schieber „Schriftgröße“, aber er steht auf 100 %, und die Lehrkraft stellt ihn vor der Stunde selten um. Vorschlag: einen eigenen Maßstab für die Konzeptseiten auf großen Schirmen, der den Schieber weiter wirken lässt.
```css
@media (min-width: 1600px) {
  [id^="panel-k"] .ubody { font-size: 1.25em; }      /* ~23 px */
  [id^="panel-k"] .utitle { font-size: 1.3em; }      /* ~27 px */
  [id^="panel-k"] .kkl { font-size: 1rem; }
}
```
Mit 3.1 (Kernsatz und Leitbild nebeneinander) und 4.1 (größere Bilder) bleibt der Platz dafür.

5.2 Kann: Die Schrittüberschrift „Klasse 6 – Plus und Minus“ steht in einem Gewicht und einer Farbe. Für die Lehrkraft ist die Klasse die Orientierung, für die Klasse der Titel. Vorschlag: die Klassenangabe als kleines Etikett vor den Titel setzen (Schrift 0,8em, Gewicht 700, Konzeptfarbe auf dunklem Grund, Rundung 0.4rem), den Titel in voller Größe. Das löst nebenbei den Trenner (G4 2.1) typografisch statt mit einem Zeichen und trennt die Klassenangabe sauber vom Titel, falls sie nach G3 4.1 per Schalter ausgeblendet wird.
```css
.utitle .kstufe { display:inline-block; font-size:.8em; padding:.1em .5em; margin-right:.5em; border-radius:.4rem; background:rgba(255,209,102,.16); color:#ffd166; }
```

# 6 Raster und Abstände

6.1 Sollte: Die Klassenspalte im Kasten „Wo kommt das vor?“ und im Schritt „Der rote Faden“ hat `min-width:6.2rem`. Seit „Ausblick Oberstufe“ und „Klasse 7 und 8“ dazugekommen sind, reichen 6,2rem nicht mehr. In kks stoßen „Ausblick Oberstufe“ und der Titel ohne Abstand aneinander („Ausblick OberstufeVektoren im Raum“ optisch), und die Titel stehen nicht mehr in einer Flucht. Vorschlag: beide Listen als Raster mit einer automatisch breiten ersten Spalte.
```css
.kwhere, .kfaden { display: grid; grid-template-columns: max-content 1fr; column-gap: 1rem; row-gap: .45rem; align-items: center; }
.kwr, .kfaden > div { display: contents; }
.kkl { min-width: 0; }
```
Die Sprungknöpfe einer Zeile kommen dann in einen eigenen Wrapper mit flex-wrap.

6.2 Kann: Zwischen den Schrittkarten sind 15 px Abstand, innen 19 × 21 px Polsterung. Die Karten wirken an der Tafel gedrängt im Vergleich zum großen Leerraum rechts neben den Bildern. Vorschlag: ab 1600 px Abstand 1.4rem, Polsterung 1.4rem 1.8rem. Wichtiger ist aber 4.1, damit der Raum innerhalb der Karte genutzt wird.

6.3 Kann: Die Sprungknöpfe („Zum Thema: … →“) stehen in der Schrittkarte unter dem Bild, linksbündig auf der Textkante, die Navigationsknöpfe rechts in der eigenen Spalte. Bei kurzen Schritten (kze, Klasse 1) endet die Schrittkarte durch die Navigationsspalte 60 px tiefer als der Inhalt. Das ist in Ordnung, entspricht dem Rest der App und braucht keine Änderung.

# 7 Farbsystem

7.1 Sollte: Konzeptgelb und Quizorange sind zu nah beieinander. Konzepte nutzen #ffd166 (Farbton etwa 42°), das Quiz und die Ergebnisfarbe in Text und Bild (Klasse zo) #ffb347 (etwa 35°). Dazu kommt das orange Zahlenabzeichen an „Lernhilfen“. Auf einem Beamer oder einer Tafel mit kräftiger Farbsättigung und im Tageslicht verschmelzen beide zu „gelb-orange“. In krd stehen der gelbe Reiter, der gelb gerahmte Kernsatz, der orange gerahmte Knopf „Quiz“ und orange Ergebniszahlen auf einem Bildschirm (tafel_krd_start.png). Die Farbe kann so nicht mehr sagen, wo man ist.
Vorschlag, in dieser Reihenfolge:
- Konzeptfarbe deutlich gelber und heller machen, etwa #f5e050 (Farbton etwa 53°), dann liegen 18° zwischen Konzept und Quiz. Die Kontraste auf #0d1016 bleiben über 12 : 1.
- Die Konzeptfarbe nur für Rahmen und Markierungen nutzen (Reiter, Kernsatz-Strich, Klassenetikett), nie für Inhalt. Inhaltlich bleiben Blau, Grün, Orange die Bedeutungsfarben.
- Den Knopf „Quiz“ im Konzept-Reiter (krd) nicht orange rahmen, sondern wie die anderen Knöpfe neutral mit dem Quiz-Symbol davor. Die Farbe des Bereichs Quiz gehört zum Reiter Quiz, nicht in einen fremden Bereich.

7.2 Sollte: Im Schritt „Der rote Faden“ steht der Kernsatz in Orange (T(c.kern, "zo")), oben im Kopf ist er weiß mit gelbem Strich. Orange ist in allen Schritten die Farbe für Ergebnisse. Der Kernsatz ist kein Rechenergebnis, und im selben Schritt sind die Klassenlabels gelb. Vorschlag: Kernsatz im letzten Schritt genau wie oben setzen (weiß, Klasse kkern mit gelbem Strich). Dann erkennt man ihn als denselben Satz wieder.

7.3 Kann: Das Grün von „Lernpfad“ (#5fd06f) ist zugleich die Farbe des Knopfs „Nächster Schritt“ und die Farbe der Höhe in den Rechteckbildern. Für den Konzept-Reiter ist das unkritisch, weil Grün dort nie Bereichsfarbe ist. Ich nenne es nur, weil 7.1 ein Bereichsfarbsystem verlangt: Wenn man es festschreibt, sollte man die vier Bereichsfarben (Lernpfad, Quiz, Erklären, Konzepte) aus der Bildpalette herausnehmen oder sie wenigstens im Stilblatt (G4) getrennt führen.

# 8 Übergänge und Sprünge

8.1 Muss: Die Zurück-Leiste nach einem Sprung ist nicht sichtbar (G1 5.2 hat das nur angedeutet). Gemessen nach einem Sprung aus kan zu „Brüche plus und minus“:
- 1400 × 900: Leiste bei 63 bis 100 px, Kopfzeile 0 bis 96 px. Die Leiste liegt fast ganz unter der Kopfzeile. Weil die Kopfzeile unten in einen Verlauf ausläuft (Zeile 492: linear-gradient bis rgba(…,0)), schimmert „Zurück zu …“ blass durch (desk_jump.png).
- 1920 × 1080: Leiste bei 119 bis 161 px, Kopfzeile bis 110 px. Hier ist sie sichtbar, aber nur weil die Seite nicht gescrollt ist.
- 1024 × 768: Leiste bei −157 px, also ganz aus dem Bild gescrollt (tab_jump.png).
Damit fehlt auf zwei von drei Querformaten der einzige Rückweg in das Konzept. Vorschlag: Die Leiste klebt unter der Kopfzeile, und nach dem Sprung wird nach oben gescrollt.
```css
#kcxBackBar:not([hidden]) { position: sticky; top: var(--topbar-h, 4.3rem); z-index: 29; padding: .4rem 0; background: var(--bg); }
#kcxBack { border-color: #ffd166; color: #fff; font-weight: 700; }
```
Und im Klick-Handler nach `window.showTab(target)`: `scrollTo({ top: 0 })`. Die gelbe Umrandung zeigt, dass der Knopf zurück in den Konzept-Bereich führt.

8.2 Sollte: Beim Sprung wechselt die Seitenleiste in den Bereich Erklären und klappt dort eine Gruppe auf. Der gelbe Reiter ist nicht mehr markiert, die Konzeptliste verschwindet. Zusammen mit 8.1 wirkt der Sprung wie ein Verlassen ohne Rückkehr. Vorschlag: solange die Zurück-Leiste sichtbar ist, die Kachel „Grundkonzepte“ mit einem gestrichelten gelben Rahmen markieren (aria-selected bleibt bei Erklären). Damit sieht man: Ich bin in Erklären, komme aber aus den Konzepten.
```css
.mode[data-mode="konz"].from { border: 2px dashed #ffd166; }
```

8.3 Kann: Beim Weiterschalten wird der neue Schritt oben ausgerichtet (gemessen: Oberkante 104 bis 120 px, direkt unter der Kopfzeile). Das ist an der Tafel gut, weil der neue Schritt immer an derselben Stelle steht. Es gibt aber keinen Übergang. Der neue Schritt erscheint schlagartig, und die alten Schritte springen um die Höhe des neuen Schritts nach unten. Vorschlag: eine kurze Einblendung nur für den neuen Schritt, die bei reduzierter Bewegung entfällt.
```css
@media (prefers-reduced-motion: no-preference) {
  .ustep.cur { animation: kIn .25s ease-out; }
  @keyframes kIn { from { opacity: 0; transform: translateY(-8px); } to { opacity: 1; transform: none; } }
}
```
Ob die Schritte künftig in Klassenreihenfolge von oben nach unten stehen (G1 4.3, G3 8), ändert daran nichts: Auch dann soll der neue Schritt sanft erscheinen und nicht das Bild verschieben.

8.4 Kann: Nach dem ersten Weiterschalten ist der Kernsatz aus dem Bild gescrollt. Für die Tafel wäre es hilfreich, wenn der Kernsatz als schmale Zeile oben sichtbar bliebe. Vorschlag: eine einzeilige, klebende Kopfzeile im Panel mit dem Kernsatz in 1rem (gekürzt mit text-overflow: ellipsis, beim Antippen ganz). Nur auf Bildschirmen über 800 px Höhe.

# 9 Handy (390 × 844)

9.1 Sollte: Die Kopfzeile ist überfüllt. Sichtbar sind Menü, „Wörter“ mit Text, „Gast“ mit Text, die Versionsnummer in drei Zeilen („Version / 21.12.2026 / · Nr. 41“), Lernhilfen und zwei Pfeile. Für den Titel bleiben 43 px (G3 5.3 nennt nur die Folge). Die Ursache: #mwVer ist auf dem Handy nicht ausgeblendet, und die Beschriftungen „Wörter“ und „Gast“ bleiben stehen. Vorschlag:
```css
html.phone #mwVer { display: none; }
html.phone .topbar .plbtn .lbl, html.phone .topbar #userBtn .lbl { display: none; }
```
(Selektor für „Gast“ nach dem Markup.) Damit gewinnt der Titel etwa 170 px und zeigt „Koordinatensystem und …“. Die Versionsnummer gehört auf dem Handy ins Menü unter „Vollbild“.

9.2 Sollte: Waagrechter Überlauf. Die Seite ist 392 px breit statt 390 px (scrollWidth 392). Die Ursache ist ein `.controls`-Block, der von −2 bis 392 px reicht. Auf dem Handy kann die Seite dadurch beim Wischen seitlich wackeln. In krd liegen außerdem die vier Modusknöpfe in einer waagrecht scrollenden Zeile: „Terme teilen“ ist nicht zu sehen, „Ausklammern“ wird am Rand angeschnitten, und es gibt keinen Hinweis, dass man wischen kann. Vorschlag:
```css
html.phone [id^="panel-k"] .controls { margin-inline: 0; max-width: 100%; display: grid; grid-template-columns: 1fr 1fr; gap: .4rem; }
html.phone [id^="panel-k"] .controls > button { min-height: 44px; }
```
Vier Modi als 2×2-Raster, wie die Reiter in der Seitenleiste.

9.3 Sollte: Auf dem Handy belegen Kernsatz und Leitbild etwa 350 px, also 40 % der Höhe, und das Leitbild ist in kze, kbu und kks dasselbe Bild wie in Schritt 1 (phone_kks_start.png). Zwei gleiche Bilder übereinander kosten auf dem Handy einen ganzen Bildschirm. Vorschlag, unabhängig von G3 4.5 (dort inhaltlich begründet): auf dem Handy das Leitbild nur zeigen, solange Schritt 1 nicht offen ist, oder es in ein aufklappbares Feld „Bild zum Kernsatz“ legen.
```css
html.phone .kkern svg { max-height: 22vh; width: auto; }
```
als Mindestlösung.

9.4 Kann: Im Handymenü sind die Konzepte sauber gesetzt, die Einträge sind 50 px hoch, die Reiterkacheln gleich groß. Schriftgröße und Sprechtempo stehen aber mit ihrem Wert („100 %“) in einer eigenen Zeile unter dem Namen. Das ist uneinheitlich mit der Desktop-Leiste (Name und Wert in einer Zeile). Keine Priorität.

# 10 Konsistenz mit dem Rest der App

10.1 Sollte: Brüche in Bildern. Das Erklär-Thema „Brüche plus und minus“ setzt die Brüche im Bild zweistöckig und farbig neben den Streifen, mit einer Legende darunter (erster Bruch, zweiter Bruch, Ergebnis). Der Konzept-Streifen setzt „3/4“ mit Schrägstrich und hat keine Legende. G4 2.5 fordert die zweistöckigen Brüche aus typografischer Sicht. Aus Layoutsicht ergänze ich: Die Legende des Erklär-Themas sollte in kan, Plus und Minus, und in krm, Brüche, mit denselben drei Farbfeldern übernommen werden. Das spricht die Farbbedeutung aus (G3 3.3) und sieht in beiden Bereichen gleich aus.

10.2 Kann: Die Erklär-Themen haben einen Schieber „Größe“ für das Bild in der Steuerzeile, die Konzepte nicht. Mit 4.1 wird er weniger nötig. Wenn 4.1 nicht umgesetzt wird, sollte der Schieber auch in die Konzepte.

10.3 Kann: Der Kasten „Wo kommt das vor?“ ist in den Konzepten offen, der Wortspeicher in den Erklär-Themen ist ein zugeklapptes details. G3 5.1 fordert das Zuklappen aus sonderpädagogischer Sicht. Für das Layout spricht dafür, dass derselbe Kartentyp in beiden Bereichen gleich aussieht.

# 11 Priorisierte Liste

Muss
1. Zurück-Leiste nach einem Sprung unter der Kopfzeile kleben lassen und nach dem Sprung nach oben scrollen. Heute ist sie bei 1400 px verdeckt und bei 1024 px aus dem Bild gescrollt (8.1).
2. Erster Schritt im ersten Bildschirm: Kernsatz und Leitbild ab 1100 px nebeneinander, Leitbild auf 24vh begrenzen (3.1).
3. Bildgrenze 34rem an der Tafel aufheben (52rem, max-height 52vh), kleine Bilder mit Mindesthöhe (4.1).
4. Koordinatenbilder: Achsenzahlen mindestens 22 px an der Tafel, „x“ und „y“ hinter die Pfeilspitzen, Beschriftungen mit dunklem Rand, viewBox erweitern (4.2).

Sollte
5. Reiterraster mit gleich hohen Zeilen (grid-auto-rows:1fr) (2.1).
6. Eingeklappte Seitenleiste: Nummern unter den Konzeptsymbolen, größere Symbole, Tooltip ohne „Konzept:“ (2.2).
7. Einzelnen Knopf „Kurzerklärung“ in die Navigationsspalte verschieben, leere Meldungszeilen ausblenden (3.2).
8. Gleicher Bildmaßstab innerhalb eines Konzepts (4.3).
9. Ab 1600 px größere Schrift im Konzept-Reiter: Fließtext etwa 23 px, Schrittüberschrift etwa 27 px, Klassenlabels 18 px (5.1).
10. Klassenspalte in „Wo kommt das vor?“ und „Der rote Faden“ als Raster mit max-content (6.1).
11. Konzeptgelb von Quizorange trennen (#f5e050 statt #ffd166), Quiz-Knopf in krd neutral, Konzeptfarbe nur für Markierungen (7.1).
12. Kernsatz im Schritt „Der rote Faden“ weiß wie oben, nicht orange (7.2).
13. Beim Sprung die Herkunft an der Kachel „Grundkonzepte“ markieren (8.2).
14. Handy: Versionsnummer und Knopfbeschriftungen in der Kopfzeile ausblenden (9.1), Überlauf von 2 px beheben, krd-Modi als 2×2-Raster (9.2), Leitbild auf dem Handy verkleinern oder einklappen (9.3).
15. Legende der Bedeutungsfarben wie im Erklär-Thema Brüche übernehmen (10.1).

Kann
16. Ausgewählten Konzepteintrag leiser markieren als den Reiter (2.3).
17. Kernsatz größer und mit begrenzter Zeilenlänge (3.3).
18. Schmale Bilder zentrieren (4.4), flache Bänder (Würfelreihe, Streifen) höher (4.5).
19. Klassenangabe als Etikett vor dem Schritttitel (5.2).
20. Mehr Abstand zwischen und in den Schrittkarten an der Tafel (6.2).
21. Bereichsfarben im Stilblatt von der Bildpalette trennen (7.3).
22. Sanfte Einblendung des neuen Schritts mit prefers-reduced-motion (8.3), klebende Kernsatzzeile ab 800 px Höhe (8.4).
23. Größe-Schieber und zugeklappter Kasten wie in den Erklär-Themen (10.2, 10.3).
