#!/usr/bin/env bash
# comp_snaps.sh <snapdir> <out.jpg>: overlay each frame-NN-at-Ts.png on the reference render at T, tile 6 per row (small)
cd /c/Users/user/Downloads/larp; source scripts/env.sh; cd /c/Users/user/Downloads/larp
d=$1; out=$2; tmp=$d/comp; mkdir -p $tmp; ins=(); n=0
for p in $(ls $d/frame-*-at-*.png | sort); do
  t=$(echo $p | sed -E 's/.*-at-([0-9.]+)s\.png/\1/')
  ffmpeg -v error -y -ss $t -i videos/barkat/renders/ref_compound.mov -i $p -filter_complex "[0][1]overlay,scale=360:640,drawtext=fontfile='C\:/Windows/Fonts/arialbd.ttf':text='$t':x=8:y=8:fontsize=26:fontcolor=red" -frames:v 1 $tmp/c_$t.jpg
  ins+=(-i $tmp/c_$t.jpg); n=$((n+1))
done
cols=6; rows=$(( (n+cols-1)/cols )); lay=""
for ((i=0;i<n;i++)); do lay+="$((i%cols*360))_$((i/cols*640))|"; done
ffmpeg -v error -y "${ins[@]}" -filter_complex "xstack=inputs=$n:layout=${lay%|}:fill=black" $out
