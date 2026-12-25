#!/bin/bash
# finish.sh <folder> <Name>  : join, add sound at -14 LUFS, make a check sheet
cd /home/claude/$1; ls v/[0-9]*.mp4 | sort | sed "s/.*/file '&'/" > l.txt
python3 mix.py >/dev/null; ffmpeg -y -loglevel error -f concat -i l.txt -c copy j.mp4
ffmpeg -y -loglevel error -i j.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 -c:a aac -b:a 192k -movflags +faststart $2.mp4
echo "shots $(wc -l < l.txt)"; python3 -c "import json;print('expect',json.load(open('timing.json'))['total']/30)"; ffprobe -v error -show_entries stream=codec_type,duration,width,height -of csv=p=0 $2.mp4
ffmpeg -y -loglevel error -i $2.mp4 -vf "fps=.75,scale=200:-1,tile=13x5" -frames:v 1 c.jpg
