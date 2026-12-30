R=/home/claude/story-videos/blender/echo; mkdir -p $R; cd /home/claude/r10; cp *.py *.sh *.json aura.flac $R/ 2>/dev/null; rm -f $R/oldshots*.py $R/old_*.py $R/ep[1-8]*.py $R/mix8.py $R/plan8.py $R/mix9.py $R/plan9.py $R/mk.py $R/elplan.py; du -sh $R
cd /home/claude/story-videos; git add -A; git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_012ZLmWjt4xKCTTCaK7Gp6Vi"; git pull -q --rebase origin main; git push origin main 2>&1 | tail -1
