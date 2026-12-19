#!/bin/bash
cd /home/claude/k3
A=${1:-seiffert}
for m in kze kbu kzs kum krm kan kwa kks; do for l in 1 2 3; do ./mk2.sh $m:$l $A | head -1; done; done
