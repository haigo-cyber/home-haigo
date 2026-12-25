#!/bin/bash
# ext.sh modul [ausgaben...] : baut ein Extended-Heft (Niveau 4). Arbeitsordner: BAU (Standard ./build)
# Beispiel: PRUEF=1 ./ext.sh ext06 seiffert evt eduki
Q=$(cd "$(dirname "$0")" && pwd); B=${BAU:-$Q/build}; mkdir -p "$B"; cp "$Q"/*.py "$Q"/logo.tex "$Q"/evt-logo.png "$B"/; cd "$B" || exit 1
mod=$1; shift; [ $# -eq 0 ] && set -- seiffert evt eduki
for a in "$@"; do
  case $a in evt) suf=_EvT;; eduki) suf=_eduki;; *) suf=;; esac
  b=$(AUSGABE=$a python3 "$mod.py" | tail -1); f=$b$suf; [ -z "$b" ] && exit 1
  for i in 1 2 3; do pdflatex -interaction=nonstopmode "$f.tex" > "$f.log2" 2>&1; done
  echo "$f: Fehler $(grep -c '^!' "$f.log2") Overfull $(grep -c 'Overfull .hbox' "$f.log2") Seiten $(pdfinfo "$f.pdf" 2>/dev/null | awk '/Pages/{print $2}') undef $(grep -c undefined "$f.log2")"
  grep -n '^!' -A3 "$f.log2" | head -8
done
