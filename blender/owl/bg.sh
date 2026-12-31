cd /home/claude/r11
echo ${LIST:-0 27 30 28 20 21 22 24 16 13 31 33 42 40 41 39 38 34 37 36 35 43 23 25 26 29 32 1 5 18 19 3 7 9 8 2 4 6 10 11 12 14 15 17} | tr " " "\n" | xargs -P2 -I{} sh -c 'W=640; case " 0 13 16 27 30 31 " in *" {} "*) W=720;; esac; [ -f fin_{} ] || { python3 film.py {} --w $W >full_{}.log 2>&1 && touch fin_{}; }'
touch part.done
