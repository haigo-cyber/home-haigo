#!/bin/bash
# alt.sh [ausgabe]: baut die 30 Hefte Basis, Standard und Plus nebeneinander nach $BAU (Vorgabe /tmp/konzepthefte-alt)
# einzelne Hefte: HEFTE="kze:1 kpo:3 basis" ./alt.sh eduki
q=$(cd "$(dirname "$0")" && pwd); export a=${1:-seiffert} q; export BAU=${BAU:-/tmp/konzepthefte-alt}; mkdir -p "$BAU"
case $a in evt) export suf=_EvT;; eduki) export suf=_eduki;; *) export suf=;; esac
eins(){
  m=${1%%:*}; export LEVEL=${1##*:}; [ "$m" = "$1" ] && unset LEVEL; d="$BAU/$m-${LEVEL:-0}-$a"; mkdir -p "$d"; cd "$d" || exit 1
  cp "$q"/*.py "$q"/logo.tex "$q"/evt-logo.png .; rm -f Konzeptheft*.tex; AUSGABE=$a PAD=0 python3 $m.py >/dev/null || { echo "$1: Python-Fehler"; exit 1; }
  f=$(ls -t Konzeptheft*$suf.tex | head -1); f=${f%.tex}
  for i in 1 2 3; do pdflatex -interaction=nonstopmode "$f.tex" >"$f.log2" 2>&1; done
  echo "$f: Fehler $(grep -c '^!' "$f.log2") Overfull $(grep -c Overfull "$f.log2") Seiten $(pdfinfo "$f.pdf" | awk '/Pages/{print $2}') undef $(grep -c undefined "$f.log2")"
}
export -f eins
[ -n "$HEFTE" ] || HEFTE="basis standard plus $(for m in kze kbu kzs kum krm kan kwa kks kpo; do for l in 1 2 3; do echo $m:$l; done; done)"
echo $HEFTE | tr ' ' '\n' | xargs -P4 -I{} bash -c 'eins {}'
