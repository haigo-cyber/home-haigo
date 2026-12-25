#!/bin/bash
# gesamt.sh [ausgaben...] : baut das Gesamtheft Extended aus ext01 bis ext10. Arbeitsordner wie bei ext.sh (BAU)
Q=$(cd "$(dirname "$0")" && pwd); B=${BAU:-$Q/build}/gesamt
[ $# -eq 0 ] && set -- seiffert evt eduki
eine() {
  a=$1; D=$B-$a; mkdir -p "$D"; cp "$Q"/*.py "$Q"/logo.tex "$Q"/evt-logo.png "$D"/; cd "$D" || exit 1
  export AUSGABE=$a; for i in 01 02 03 04 05 06 07 08 09 10; do GESAMT=1 python3 ext$i.py || exit 1; done
  case $a in evt) suf=_EvT;; eduki) suf=_eduki;; *) suf=;; esac
  f=$(python3 gesamt.py | tail -1)$suf; [ "$f" = "$suf" ] && exit 1
  for i in 1 2 3; do pdflatex -interaction=nonstopmode "$f.tex" > "$f.log2" 2>&1; done
  echo "$f: Fehler $(grep -c '^!' "$f.log2") Overfull $(grep -c 'Overfull .hbox' "$f.log2") Seiten $(pdfinfo "$f.pdf" | awk '/Pages/{print $2}') undef $(grep -c undefined "$f.log2")"
  grep '^!' -A3 "$f.log2" | head -8
}
for a in "$@"; do eine "$a" & done; wait
