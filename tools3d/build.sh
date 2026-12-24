#!/bin/bash
# build.sh out.mp4 : narration, shots, sound. build.sh --still : contact sheet only (sheet.jpg)
set -e
python3 voice.py; npx esbuild main.js --bundle --outfile=b.js --log-level=error
[ "$1" = --still ] && { python3 film.py --still; exit; }
rm -rf v; python3 film.py; python3 mix.py; ls v/*.mp4 | sort | sed "s/.*/file '&'/" > l.txt
ffmpeg -y -loglevel error -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 44100 -c:a aac -b:a 192k -shortest -movflags +faststart "$1"
