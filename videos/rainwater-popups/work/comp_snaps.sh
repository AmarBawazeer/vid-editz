#!/usr/bin/env bash
# Composite HyperFrames snapshots (work/snap/frame-*-at-Ts.png) over the reference render at the same time -> work/snap/sheet_N.png
cd "$(dirname "$0")/.."; source ../../scripts/env.sh
REF=../rainwater/renders/ref_timeline1.mov; out=work/snap/c; mkdir -p $out; rm -f $out/*.png
for f in work/snap/frame-*-at-*s.png; do
  t=$(echo "$f" | sed -E 's/.*-at-([0-9.]+)s\.png/\1/')
  ffmpeg -v error -y -ss "$t" -i "$REF" -i "$f" -filter_complex "[0:v]scale=1080:1920[b];[b][1:v]overlay=format=auto,scale=360:640,drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':text='$t':x=8:y=8:fontsize=26:fontcolor=yellow:box=1:boxcolor=black@0.6" -frames:v 1 "$out/$(printf %06.2f $t).png"
done
ls $out/*.png > /dev/null && n=$(ls $out/*.png | wc -l)
i=0; ls $out/*.png | split -l 8 - $out/grp_
for g in $out/grp_*; do args=(); k=0; for p in $(cat $g); do args+=(-i $p); k=$((k+1)); done
  while [ $k -lt 8 ]; do args+=(-f lavfi -i color=black:s=360x640); k=$((k+1)); done
  ffmpeg -v error -y "${args[@]}" -filter_complex "xstack=inputs=8:grid=4x2" -frames:v 1 work/snap/sheet_$i.png; i=$((i+1)); done
rm -f $out/grp_*
