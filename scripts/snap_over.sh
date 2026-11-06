#!/usr/bin/env bash
# snap_over.sh <snapdir> <bg video> <bg seconds> <zoom> <out.png>: lay each HyperFrames snapshot PNG over one background frame, tile 4 across.
d="$1"; v="$2"; t="$3"; z="$4"; out="$5"
ffmpeg -nostdin -v error -y -ss "$t" -i "$v" -frames:v 1 -vf "scale=1080:1920,scale=iw*$z:ih*$z,crop=1080:1920" "$d/_bg.png"
i=0; args=(); fc=""
for f in "$d"/frame-*.png; do args+=(-i "$f"); i=$((i+1)); done
fc="[0]split=$i$(for k in $(seq 1 $i); do printf "[b$k]"; done);"
for k in $(seq 1 $i); do fc+="[b$k][$k]overlay,scale=360:640[o$k];"; done
fc+="$(for k in $(seq 1 $i); do printf "[o$k]"; done)hstack=$i"
ffmpeg -nostdin -v error -y -i "$d/_bg.png" "${args[@]}" -filter_complex "$fc" "$out"
