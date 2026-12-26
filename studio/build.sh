#!/bin/bash
# Run inside an episode folder: ../../studio/build.sh Output_Name   (needs meta.json, voice.wav, mix.wav and r.py)
set -e
N=$(python3 -c "import json;print(max(l['s'] for l in json.load(open('meta.json'))['l'])+1)")
rm -f sc*.mp4 tmp*.mp4
python3 r.py render $(seq 0 2 $((N-1))) & A=$!
[ "$N" -gt 1 ] && python3 r.py render $(seq 1 2 $((N-1)))
wait $A
for i in $(seq 0 $((N-1))); do echo "file sc$i.mp4"; done > l.txt
O=../../videos/$1.mp4
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 192k -movflags +faststart "$O"
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv "$O"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O")
python3 -c "import sys;d=float('$D');sys.exit(0 if 20<=d<=58 else 'Length %.1f s is outside 20-58 s'%d)"
ffmpeg -i "$O" -af ebur128 -f null - 2>&1 | grep "I:" | tail -1
echo "BUILT $O"
