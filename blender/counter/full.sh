#!/bin/bash
cd /home/claude/bl
for i in $(seq 0 30); do for k in 1 2 3; do python3 film.py $i >full_$i.log 2>&1 && break; done; echo "$i $(date +%T)" >> full.txt; done; touch full.done
