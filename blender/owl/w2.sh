cd /home/claude/r11; for i in $(seq 57); do [ -f all2.done ] && break; sleep 10; done; ls fr/*[0-9].exr | wc -l; ls fin_* | wc -l; pgrep -fc film.py; TZ=America/Toronto date +%T
