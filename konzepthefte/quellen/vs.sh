#!/bin/bash
# vs.sh pdf prefix per : Seiten als Bogen
cd /home/claude/k3; rm -f $2-*.png $2_sheet*.png; pdftoppm -r 50 -png $1 $2; python3 sheet.py $2 ${3:-6}
