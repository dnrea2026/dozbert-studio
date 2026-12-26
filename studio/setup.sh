#!/bin/bash
# Prepares a fresh workspace: packages, font, voice model. Safe to run again.
set -e
cd "$(dirname "$0")"
command -v ffmpeg >/dev/null || (apt-get update -q && apt-get install -yq ffmpeg)
python3 -c "import cairocffi,kokoro_onnx,soundfile,cv2,fontTools,brotli" 2>/dev/null || pip install --break-system-packages -q cairocffi kokoro-onnx soundfile opencv-python-headless fonttools brotli
if ! fc-list | grep -qi lilita; then
  T=$(mktemp -d); (cd "$T" && npm pack @fontsource/lilita-one --silent >/dev/null && tar xzf ./*.tgz); mkdir -p ~/.fonts
  python3 - "$T" <<'P'
import sys,os
from fontTools.ttLib import TTFont
f=TTFont(sys.argv[1]+'/package/files/lilita-one-latin-400-normal.woff2');f.flavor=None;f.save(os.path.expanduser('~/.fonts/Lilita.ttf'))
P
  fc-cache -f
fi
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
mkdir -p models
[ -s models/full.onnx ] || curl -fsSL -o models/full.onnx $B/kokoro-v1.0.onnx
[ -s models/v.bin ] || curl -fsSL -o models/v.bin $B/voices-v1.0.bin
fc-list | grep -i lilita; ls -la models; echo READY
