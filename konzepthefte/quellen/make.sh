#!/bin/bash
# make.sh modul texname [ausgabe] : baut ohne leere Notizseiten (AUFFUELLEN=1: auf Vielfaches von 4 auffüllen)
cd /home/claude/k3
m=$1; a=${3:-seiffert}
case $a in evt) f=$2_EvT;; eduki) f=$2_eduki;; *) f=$2;; esac
run(){ AUSGABE=$a PAD=$1 python3 $m.py >/dev/null || exit 1; for i in 1 2 3; do pdflatex -interaction=nonstopmode $f.tex > $f.log2 2>&1; done; }
run 0
n=$(pdfinfo $f.pdf | awk '/Pages/{print $2}'); pad=$(( (4 - n % 4) % 4 ))
if [ "${AUFFUELLEN:-0}" = 1 ] && [ $pad -gt 0 ]; then run $pad; fi
echo "$f: Fehler $(grep -c '^!' $f.log2) Overfull $(grep -c Overfull $f.log2) Seiten $(pdfinfo $f.pdf | awk '/Pages/{print $2}') undef $(grep -c undefined $f.log2)"
