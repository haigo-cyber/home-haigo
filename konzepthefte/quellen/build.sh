#!/bin/bash
# build.sh name  -> kompiliert und erzeugt Seitenbilder
cd /home/claude/k3
f=$1
python3 ${2:-basis}.py >/dev/null || exit 1
pdflatex -interaction=nonstopmode $f.tex > $f.log1 2>&1; pdflatex -interaction=nonstopmode $f.tex > $f.log2 2>&1; pdflatex -interaction=nonstopmode $f.tex > $f.log2 2>&1
grep -n "^!" -A4 $f.log2 | head -20; echo "Overfull: $(grep -c Overfull $f.log2)"; grep "Output written" $f.log2
