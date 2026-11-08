#!/usr/bin/env bash
# Preview composite (ffmpeg, NOT the deliverable): compound + B-roll (V2/V3) + pop-ups. Usage: preview.sh <popups.mov> <out.mp4> [audio.wav]
cd "$(dirname "$0")/.."; source ../../scripts/env.sh
P="$1"; O="$2"; A="${3:-}"
ins=(-i renders/ref_compound.mp4); fc="[0:v]setpts=PTS-STARTPTS[v0];"; last=v0; i=1
for c in "bx_flag_v1 17" "bx_home_v1 105" "bx_office_v1 124" "bx_typing_v1 168" "bx_lounge_v1 213" "bx_focus_v1 299"; do
  set -- $c; ins+=(-i broll_fx/$1.mov)
  fc+="[$i:v]setpts=PTS-STARTPTS+$2/30/TB[b$i];[$last][b$i]overlay=eof_action=pass:format=auto[o$i];"; last=o$i; i=$((i+1))
done
ins+=(-i "$P"); fc+="[$i:v]setpts=PTS-STARTPTS[p];[$last][p]overlay=eof_action=pass:format=auto,format=yuv420p[vout]"
amap=(-map 0:a); [ -n "$A" ] && { ins+=(-i "$A"); amap=(-map $((i+1)):a); }
ffmpeg -v error -y "${ins[@]}" -filter_complex "$fc" -map "[vout]" "${amap[@]}" -t 13.5 -c:v libx264 -crf 20 -preset veryfast -c:a aac "$O"
