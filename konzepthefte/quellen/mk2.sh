#!/bin/bash
# mk2.sh modul [ausgabe]: Modul druckt den Dateinamen; baut ohne leere Notizseiten (AUFFUELLEN=1: auf Vielfaches von 4 auffüllen)
cd /home/claude/k3
m=${1%%:*}; export LEVEL=${1##*:}; a=${2:-seiffert}
case $a in evt) suf=_EvT;; eduki) suf=_eduki;; *) suf=;; esac
run(){ b=$(AUSGABE=$a PAD=$1 python3 $m.py | tail -1) || exit 1; f=$b$suf; for i in 1 2 3; do pdflatex -interaction=nonstopmode $f.tex > $f.log2 2>&1; done; }
run 0
n=$(pdfinfo $f.pdf 2>/dev/null | awk '/Pages/{print $2}'); pad=$(( (4 - ${n:-0} % 4) % 4 ))
if [ "${AUFFUELLEN:-0}" = 1 ] && [ $pad -gt 0 ]; then run $pad; fi
echo "$f: Fehler $(grep -c '^!' $f.log2) Overfull $(grep -c Overfull $f.log2) Seiten $(pdfinfo $f.pdf 2>/dev/null | awk '/Pages/{print $2}') undef $(grep -c 'undefined' $f.log2)"
grep -n "^!" -A3 $f.log2 | head -8
