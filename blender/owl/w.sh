cd /home/claude/r11
for i in $(seq 58); do [ -f part.done ] && break; pgrep -f "bash bg.sh" >/dev/null || { [ -f part.done ] || { echo restart; (nohup setsid bash bg.sh >> bg.log 2>&1 &); }; }; sleep 10; done
ls fr/*[0-9].exr | wc -l; ls fin_* | wc -l; TZ=America/Toronto date +%T
