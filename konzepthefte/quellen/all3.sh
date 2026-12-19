#!/bin/bash
cd /home/claude/k3
for A in seiffert evt eduki; do
  ./buildall.sh $A
  for t in basis:Konzeptheft_1_Basis_Teilen_am_Rechteck standard:Konzeptheft_1_Standard_Teilen_am_Rechteck plus:Konzeptheft_1_Plus_Teilen_am_Rechteck; do ./make.sh ${t%%:*} ${t##*:} $A; done
done
echo FERTIG
