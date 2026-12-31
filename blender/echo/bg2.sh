while pgrep -f "bash bg.sh" >/dev/null; do sleep 5; done
cd /home/claude/r10; LIST="21 3 6 $(seq -s' ' 0 40)" bash bg.sh
