#!/usr/bin/env bash
# Preview composite (ffmpeg, NOT the deliverable): compound + B-roll (V2/V3) + pop-ups [+ outro]. Usage: preview.sh <popups.mov> <out.mp4> [audio.wav]
cd "$(dirname "$0")/.."; source ../../scripts/env.sh
P="$1"; O="$2"; A="${3:-}"
ins=(-i renders/ref_compound.mov); fc="[0:v]setpts=PTS-STARTPTS,tpad=stop=160:stop_mode=clone[v0];"; last=v0; i=1
for c in "bx_charminar_v1 22" "bx_mohalla_v1 118" "bx_hongkong_v1 296" "bx_plane_v1 60" "bx_london_v1 188"; do
  set -- $c; ins+=(-i broll_fx/$1.mov)
  fc+="[$i:v]setpts=PTS-STARTPTS+$2/30/TB[b$i];[$last][b$i]overlay=eof_action=pass:format=auto[o$i];"; last=o$i; i=$((i+1))
done
ins+=(-i "$P"); fc+="[$i:v]setpts=PTS-STARTPTS[p];[$last][p]overlay=eof_action=pass:format=auto[o$i];"; last=o$i; i=$((i+1))
ins+=(-i broll_fx/outro_fadein_v1.mov); fc+="[$i:v]setpts=PTS-STARTPTS+607/30/TB[e];[$last][e]overlay=eof_action=pass:format=auto,format=yuv420p[vout]"
amap=(-map 0:a); [ -n "$A" ] && { ins+=(-i "$A"); amap=(-map $((i+1)):a); }
ffmpeg -v error -y "${ins[@]}" -filter_complex "$fc" -map "[vout]" "${amap[@]}" -t 25.83 -c:v libx264 -crf 20 -preset veryfast -c:a aac "$O"
