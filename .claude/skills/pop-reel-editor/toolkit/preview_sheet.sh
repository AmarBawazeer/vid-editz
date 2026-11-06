#!/usr/bin/env bash
# Usage: pexels_search.sh ... | preview_sheet.sh <out.png> <workdir>
# Reads "<id> <best_url> <small_url>" lines, downloads the small file, grabs 3 frames (20/50/80 %), labels with id, tiles all rows.
cd "$(dirname "$0")/.."; source scripts/env.sh
out="$1"; wd="$2"; mkdir -p "$wd"; rows=()
while read -r id best small; do
  f="$wd/$id.mp4"; [ -s "$f" ] || curl -s -L -A "Mozilla/5.0" -o "$f" "$small"
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f" 2>/dev/null); [ -z "$d" ] && continue
  echo "$id $best $d" >> "$wd/index.txt"
  for p in 0.2 0.5 0.8; do
    t=$(awk -v d="$d" -v p="$p" 'BEGIN{print d*p}')
    ffmpeg -v error -y -ss "$t" -i "$f" -frames:v 1 -vf "scale=-2:240,pad=iw:ih:0:0" "$wd/${id}_$p.png"
  done
  ffmpeg -v error -y -i "$wd/${id}_0.2.png" -i "$wd/${id}_0.5.png" -i "$wd/${id}_0.8.png" -filter_complex "[0][1][2]hstack=3,drawtext=fontfile='videos/_kit/assets/fonts/Montserrat-ExtraBold.ttf':text='$id  ${d%.*}s':x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.7" "$wd/row_$id.png"
  rows+=("$wd/row_$id.png")
done
n=${#rows[@]}; [ "$n" -eq 0 ] && exit 1
# scale all rows to the same width, then stack
args=(); fc=""; for i in "${!rows[@]}"; do args+=(-i "${rows[$i]}"); fc+="[$i]scale=540:320:force_original_aspect_ratio=decrease,pad=540:320:0:0[r$i];"; done
for i in "${!rows[@]}"; do fc+="[r$i]"; done
cols=2; fc+="xstack=inputs=$n:layout="; lay=""
for i in "${!rows[@]}"; do c=$((i%cols)); r=$((i/cols)); lay+="$((c*540))_$((r*320))|"; done
fc+="${lay%|}:fill=black"
[ "$n" -eq 1 ] && fc="[0]scale=540:-2" 
ffmpeg -v error -y "${args[@]}" -filter_complex "$fc" -frames:v 1 "$out" && echo "sheet: $out ($n clips)"
