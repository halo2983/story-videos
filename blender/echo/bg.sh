cd /home/claude/r10
echo ${LIST:-0 2 19 21 22 23 24 25 26 27 28 29 31 10 11 12 32 39 40 15 16 17 18 38 1 3 4 5 6 7 8 9 13 14 20 30 33 34 35 36 37} | tr " " "\n" | xargs -P2 -I{} sh -c "[ -f fin_{} ] || { python3 film.py {} >full_{}.log 2>&1 && touch fin_{}; }"
