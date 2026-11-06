#!/usr/bin/env bash
# tile.sh out.png w h cols in1.png in2.png ... : scale each to w x h and tile in a grid
out=$1; w=$2; h=$3; cols=$4; shift 4; n=$#; args=(); lay=()
for i in $(seq 0 $((n-1))); do lay+=("$(( (i%cols)*w ))_$(( (i/cols)*h ))"); done
f=""; for i in $(seq 0 $((n-1))); do f+="[$i]scale=$w:$h[s$i];"; done
for i in $(seq 0 $((n-1))); do f+="[s$i]"; done
for x in "$@"; do args+=(-i "$x"); done
ffmpeg -nostdin -v error -y "${args[@]}" -filter_complex "${f}xstack=inputs=$n:layout=$(IFS='|'; echo "${lay[*]}"):fill=black" "$out"
