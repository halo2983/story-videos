R=/home/claude/story-videos/blender/owl; mkdir -p $R; cd /home/claude/r11; cp *.py *.sh *.json aura.flac pages.png $R/ 2>/dev/null; cd $R; rm -f oldshots8.py mix[789].py mix10.py plan[789].py plan10.py ep7.py ep8.py ep9.py ep10.py ep4_mix.py mk.py elplan.py lines2.json fixlines.py story.json probe.py prof*.py score.py voice.py story.py mixdown.py testfx.py; du -sh $R
cd /home/claude/story-videos; git add -A; git commit -qm "$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_012ZLmWjafTo1EJ6EN1VFWQF"; git pull -q --rebase origin main; git push origin main 2>&1 | tail -1
