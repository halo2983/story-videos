cd /home/claude/r11
while pgrep -f "bash bg.sh" >/dev/null; do sleep 3; done
rm -f part.done; LIST="42 41 $(seq -s' ' 0 43)" bash bg.sh; touch all2.done
