#!/usr/bin/env bash
# Preview composite: picture track + Felix logo (top-right, up to the outro) + animated text overlay (alpha) + sound mix.
# Usage: compose.sh <overlay.mov> <out.mp4>. Also writes work/sheet_<out>.png (16 frames at the text moments) to check.
set -e
cd "C:/Users/felix/Downloads/larp"; source scripts/env.sh
O=videos/ai-rent-to-plot
OV="${1:-$O/work/overlay_v1.mov}"; OUT="${2:-$O/teaser_v1.mp4}"; MIX="${3:-$O/work/mix_v1.wav}"; BASE="${4:-$O/work/base_v1.mp4}"
ffmpeg -v error -y -i "$BASE" -i "$OV" -i "assets/brand/Felix REALESTATE GOLD BLACK.png" -i "$MIX" \
  -filter_complex "[2:v]scale=660:660[lg];[0:v][lg]overlay=525:-120:enable='lt(t,15.25)'[b1];[b1][1:v]overlay=0:0:format=auto:eof_action=pass,format=yuv420p[v]" \
  -map "[v]" -map 3:a -c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest "$OUT"
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of csv=p=0 "$OUT" | tr '\n' ' '; echo
W="$O/work/frames_$(basename "$OUT" .mp4)"; mkdir -p "$W"; i=0; args=""
for t in 0.6 1.3 2.4 4.2 5.2 7.0 7.9 8.6 9.9 10.7 12.0 12.6 13.3 14.3 14.9 15.3; do
  ffmpeg -v error -y -ss $t -i "$OUT" -frames:v 1 -vf "scale=270:480,drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':text='${t}s':x=4:y=4:fontsize=18:fontcolor=yellow:box=1:boxcolor=black@0.7" "$W/$i.png"
  args+="-i $W/$i.png "; i=$((i+1))
done
lay=""; for k in $(seq 0 15); do c=$((k%4)); r=$((k/4)); lay+="$((c*270))_$((r*480))|"; done
ffmpeg -v error -y $args -filter_complex "$(for k in $(seq 0 15); do echo -n "[$k]"; done)xstack=inputs=16:layout=${lay%|}" "$O/work/sheet_$(basename "$OUT" .mp4).png"
echo "composite done: $OUT"
