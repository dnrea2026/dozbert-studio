#!/bin/bash
# Renders every scene with two workers, joins them and adds the sound: ./build.sh Output_Name
set -e
N=$(python3 -c "from film import S;print(len(S))" 2>/dev/null)
python3 film.py render $(seq 0 2 $((N-1))) 2>/dev/null & A=$!
python3 film.py render $(seq 1 2 $((N-1))) 2>/dev/null; wait $A
for i in $(seq 0 $((N-1))); do echo "file sc$i.mp4"; done > l.txt
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-15:TP=-1.5:LRA=14,aresample=48000" -c:a aac -b:a 224k -shortest -movflags +faststart $1.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv $1.mp4; ls -l $1.mp4; echo BUILT
