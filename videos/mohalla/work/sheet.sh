#!/usr/bin/env bash
# sheet.sh <video> <out.png> t1 t2 ... (24 times) -> 6x4 contact sheet with index labels
source "$(dirname "$0")/../../../scripts/env.sh"; V="$1"; O="$2"; shift 2
args=(); for t in "$@"; do args+=(-ss $t -i "$V"); done; n=$#; fc=""
for i in $(seq 0 $((n-1))); do fc+="[$i:v]trim=end_frame=1,scale=270:480,drawtext=fontfile='C\:/Windows/Fonts/arial.ttf':text='$i':fontsize=22:fontcolor=red:x=6:y=6[s$i];"; done
for i in $(seq 0 $((n-1))); do fc+="[s$i]"; done
ffmpeg -v error -y "${args[@]}" -filter_complex "${fc}xstack=inputs=$n:grid=6x4" -frames:v 1 "$O"
