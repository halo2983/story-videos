#!/bin/bash
# in a video folder: rebuild from dense.json, record, mix, bundle, report
python3 dense.py && python3 voice.py 2>/dev/null; python3 -c "
import json;s=json.load(open('story.json'));w=sum(len(l[1].split()) for x in s['shots'] for l in x);t=json.load(open('timing.json'))['total']/30;print(w,'words',round(t,1),'s',round(w/t*60),'wpm')"
python3 mix.py; npx esbuild main.js --bundle --preserve-symlinks --outfile=b.js --log-level=warning
