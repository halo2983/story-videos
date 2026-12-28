cd /home/claude/r6
timeout -k 5 ${1:-575} bash -c 'echo 15 17 18 19 20 21 22 23 24 25 26 27 28 29 30 | tr " " "\n" | xargs -P2 -I{} sh -c "[ -f fin_{} ] || { python3 film.py {} >full_{}.log 2>&1 && touch fin_{}; }"'
ls fr/*[0-9].exr | wc -l; ls fin_* 2>/dev/null | tr "\n" " "; TZ=America/Toronto date +%T
