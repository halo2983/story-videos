#!/bin/bash
# Run from tools/. Installs the narrator and checks the drawing tools.
set -e
pip install --break-system-packages -q kokoro-onnx soundfile numpy pillow 2>/dev/null
python3 -c "import cv2" 2>/dev/null || pip install --break-system-packages -q opencv-python-headless
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in voices-v1.0.bin kokoro-v1.0.int8.onnx; do [ -s $f ] || curl -fsSL -o $f $B/$f; done
command -v rsvg-convert ffmpeg >/dev/null && echo ready
