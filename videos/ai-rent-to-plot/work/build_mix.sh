#!/usr/bin/env bash
# Preview sound mix: Abid's cleaned voice (IMG_0332 "December 31 deadline ... aa jaiye le lijiye", source 15.30-20.60 s)
# placed at 9.4 s so every pop-up lands on its word; a pop instrumental at -22 LUFS, dipped 8 dB under the voice;
# whooshes on the cuts, a click on the map pin, impacts on the slams, scribbles on the drawn lines, a riser into the outro.
# Output: work/mix_v2.wav (48 kHz stereo, 20.7 s).
set -e
cd "C:/Users/felix/Downloads/larp"; source scripts/env.sh
V=videos/img0332/work/voice_clean.wav
M=assets/stock/music/pop-groove_mixkit-1147.mp3
S=assets/stock/sfx
O=videos/ai-rent-to-plot/work
# file  delay_ms  gain_dB  trim_s(0 = whole file)
EV=( "whoosh_mixkit-1485.mp3 100 -18 0"
     "writing-scribble_mixkit-2369.mp3 950 -18 0.45"
     "whoosh_mixkit-1489.mp3 3200 -18 0"
     "click_mixkit-1133.mp3 3700 -14 0"
     "whoosh_mixkit-1490.mp3 6300 -18 0"
     "impact_mixkit-1143.mp3 7500 -22 0"
     "whoosh_mixkit-1491.mp3 9400 -18 0"
     "impact_mixkit-1143.mp3 9450 -22 0"
     "impact_mixkit-1143.mp3 12280 -22 0"
     "writing-scribble_mixkit-2369.mp3 12900 -18 0.6"
     "whoosh_mixkit-1492.mp3 13600 -18 0"
     "whoosh_mixkit-1714.mp3 13820 -18 0"
     "whoosh_mixkit-1485.mp3 15100 -18 0" )
IN=(-ss 15.30 -t 5.30 -i "$V" -i "$M")
FC="[0:a]afade=t=in:d=0.03,afade=t=out:st=5.15:d=0.15,aformat=sample_rates=48000:channel_layouts=stereo,adelay=9400:all=1[vo];"
FC+="[1:a]atrim=0:20.7,aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-20:TP=-2:LRA=9,aresample=48000,"
FC+="volume='1-0.62*clip((t-9.0)/0.4,0,1)*(1-clip((t-14.9)/0.6,0,1))':eval=frame,afade=t=in:d=0.4,afade=t=out:st=19.2:d=1.5[mu];"
MIX="[vo][mu]"; k=2
for e in "${EV[@]}"; do set -- $e
  IN+=(-i "$S/$1")
  tr=""; if [ "$4" != "0" ]; then st=$(awk -v t="$4" 'BEGIN{printf "%.2f", t-0.1}'); tr="atrim=0:$4,afade=t=out:st=$st:d=0.1,"; fi
  FC+="[$k:a]aformat=sample_rates=48000:channel_layouts=stereo,${tr}volume=${3}dB,adelay=$2:all=1[s$k];"
  MIX+="[s$k]"; k=$((k+1))
done
# riser: the last 3 s of a 27 s riser file, swelling into the outro at 15.1 s
IN+=(-i "$S/riser_mixkit-2283.mp3")
FC+="[$k:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=24.3:27.3,asetpts=PTS-STARTPTS,afade=t=in:d=1.2,volume=-20dB,adelay=12100:all=1[s$k];"
MIX+="[s$k]"; k=$((k+1))
FC+="${MIX}amix=inputs=$k:normalize=0:duration=longest,alimiter=limit=0.7:level=false,aresample=48000,atrim=0:20.7[a]"
ffmpeg -v error -y "${IN[@]}" -filter_complex "$FC" -map "[a]" -c:a pcm_s16le "$O/mix_v2.wav"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$O/mix_v2.wav"
ffmpeg -v info -i "$O/mix_v2.wav" -af ebur128 -f null - 2>&1 | grep -E 'I:|Peak:' | tail -3
echo "mix done"
