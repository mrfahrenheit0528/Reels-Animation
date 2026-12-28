#!/bin/bash
# bash build_anak.sh WORKDIR AUDIO.wav OUT.mp4   (renders 4 parts in parallel, then joins with audio)
cd "$(dirname "$0")"; export PAGE=${PAGE:-anak.html}; W=$1; pids=()
for k in 0 1 2 3; do node render.js part $W/$k.mp4 $k/4 & pids+=($!); done
for p in ${pids[@]}; do wait $p || exit 1; done
for k in 0 1 2 3; do echo "file '$W/$k.mp4'"; done > $W/l.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i $W/l.txt -i "$2" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart "$3" && echo built
