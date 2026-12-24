#!/bin/bash
# Run from tools3d/. Needs node, ffmpeg and Google Chrome.
set -e
pip install --break-system-packages -q kokoro-onnx soundfile fonttools brotli playwright pillow numpy 2>/dev/null
python3 -c "import cv2" 2>/dev/null || pip install --break-system-packages -q opencv-python-headless
[ -f package.json ] || npm init -y >/dev/null
npm i --silent three@0.170.0 esbuild @fontsource/fredoka
python3 -c "from fontTools.ttLib import TTFont as T;f=T('node_modules/@fontsource/fredoka/files/fredoka-latin-700-normal.woff2');f.flavor=None;f.save('fredoka.ttf')"
echo '<!doctype html><style>@font-face{font-family:Fredoka;src:url(fredoka.ttf);font-weight:700}</style><body><script src="b.js"></script>' > p.html
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in voices-v1.0.bin kokoro-v1.0.onnx; do [ -s $f ] || curl -fsSL -o $f $B/$f; done; echo ready
