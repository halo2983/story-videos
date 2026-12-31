cd /home/claude/r13
for i in $*; do echo $i; done | xargs -P2 -I{} sh -c "[ -f fin_{} ] || { python3 film.py {} --w 576 >full_{}.log 2>&1 && touch fin_{} && echo {} \$(date +%T) >> full.txt; }"
