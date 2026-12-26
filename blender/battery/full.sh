#!/bin/bash
cd /home/claude/rb; rm -f full.done
seq 0 36 | xargs -P2 -I{} sh -c 'for k in 1 2 3; do python3 film.py {} >full_{}.log 2>&1 && break; done; echo "{} $(date +%T)" >> full.txt'
touch full.done
