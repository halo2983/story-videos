#!/bin/bash
# setup.sh : prepares a fresh computer for blender/hd. Safe to run again. Ends with "SETUP OK" only if everything works.
H=$(dirname "$(realpath "$0")"); A=${ASR:-/home/claude/asr}; W=${WORK:-/home/claude/r6}
mkdir -p "$A" /home/claude/kit "$W/st"; cp "$H/tts.py" "$A/"; [ -f /home/claude/kit/fredoka.ttf ] || cp "$H/fredoka.ttf" /home/claude/kit/
[ -f /home/claude/kit/mont.ttf ] || cp "$H/mont.ttf" /home/claude/kit/
cp -n "$H/cinzel.ttf" /home/claude/kit/Cinzel.ttf
pip install -q --break-system-packages bpy scipy mido shapely sherpa-onnx soundfile opencv-python-headless pillow numpy OpenEXR 2>&1 | tail -2
command -v fluidsynth >/dev/null && [ -f /usr/share/sounds/sf2/FluidR3_GM.sf2 ] || { (apt-get update -qq; apt-get install -y -qq fluidsynth fluid-soundfont-gm ffmpeg) 2>&1 | tail -2; }
B=https://github.com/k2-fsa/sherpa-onnx/releases/download
get(){ [ -d "$A/$2" ] || { curl -sSL --retry 3 -o "$A/m.tar.bz2" "$B/$1/$2.tar.bz2" && tar xjf "$A/m.tar.bz2" -C "$A" && rm -f "$A/m.tar.bz2"; }; }
get tts-models sherpa-onnx-supertonic-3-tts-int8-2026-05-11
get asr-models sherpa-onnx-whisper-base.en
[ -f "$W/shots.py" ] || cp "$H/../hd/"* "$W/"; mkdir -p "$W/fr"
E=0
python3 -c "import bpy,shapely,scipy,mido,cv2,soundfile,PIL,OpenEXR" 2>/dev/null || { echo "MISSING: python packages"; E=1; }
python3 -c "import sys;sys.path.insert(0,'$A');import tts;a,r=tts.say('In this town, everything works.',5,1.0);assert len(a)>r" 2>/dev/null || { echo "MISSING: voice"; E=1; }
ls "$A"/sherpa-onnx-whisper-base.en/*tokens* >/dev/null 2>&1 || { echo "MISSING: speech check"; E=1; }
command -v fluidsynth >/dev/null && [ -f /usr/share/sounds/sf2/FluidR3_GM.sf2 ] || { echo "MISSING: music samples"; E=1; }
ffmpeg -hide_banner -filters 2>/dev/null | grep -q rubberband || { echo "MISSING: ffmpeg rubberband"; E=1; }
[ $E = 0 ] && echo "SETUP OK, work folder $W"
