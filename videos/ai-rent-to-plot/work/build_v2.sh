#!/usr/bin/env bash
# v2: no deadline section; Abid's own Felicity lines as narration.
# Timeline: 0-3.0 highway POV (hook, music) | 3.0-7.7 gate ("Felicity, Shadnagar... corner plot 19.5") | 7.7-13.0 layout road
# ("inside plots 18 lakh, 150 gaj") | 13.0-14.4 pillars ("call kariye, jaldi se") | 14.4-16.2 Felix flag ("aa jaaye le lijiye")
# | 15.9-21.5 Felicity outro. Writes work/base_v2.mp4 and work/mix_v3.wav.
set -e
cd "C:/Users/felix/Downloads/larp"; source scripts/env.sh
B=/c/Users/felix/Downloads/broll/landscape
O=videos/ai-rent-to-plot/work
GR="eq=contrast=1.07:saturation=1.38,vignette=angle=PI/7"
seg() { echo "[$1:v]setpts=PTS-STARTPTS,fps=30,zoompan=z='1+0.07*on/$2':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,$GR,settb=AVTB,setsar=1,format=yuv420p[$3];"; }
FC="$(seg 0 99 a)$(seg 1 150 b)$(seg 2 168 c)$(seg 3 51 d)$(seg 4 54 e)"
FC+="[5:v]setpts=PTS-STARTPTS,fps=30,scale=1080:1920,settb=AVTB,setsar=1,format=yuv420p[o];"
FC+="[a][b]xfade=transition=fade:duration=0.3:offset=3.0[ab];"
FC+="[ab][c]xfade=transition=fade:duration=0.3:offset=7.7[abc];"
FC+="[abc][d]xfade=transition=fade:duration=0.3:offset=13.0[abcd];"
FC+="[abcd][e]xfade=transition=fade:duration=0.3:offset=14.4[abcde];"
FC+="[abcde][o]xfade=transition=fade:duration=0.3:offset=15.9[v]"
ffmpeg -v error -y \
  -ss 3.0 -t 3.3 -i "$B/tree-lined-highway-approach-0150.mov" \
  -ss 9.0 -t 5.0 -i "$B/plot-entrance-gate-pillars-0180.mov" \
  -ss 0.0 -t 5.6 -i "$B/plotted-layout-markers-0172.mov" \
  -ss 0.8 -t 1.7 -i "$B/plot-boundary-pillars-clouds-0195.mov" \
  -ss 1.0 -t 1.8 -i "$B/nursery-rows-felix-flag-0171.mov" \
  -i videos/img0332/Felicity_outro_h264.mp4 \
  -filter_complex "$FC" -map "[v]" -an -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p -r 30 "$O/base_v2.mp4"
echo "base: $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O/base_v2.mp4") s"

# ---- mix ----
V=videos/img0332/work/voice_clean.wav
M=assets/stock/music/pop-groove_mixkit-1147.mp3
S=assets/stock/sfx
# voice pieces: source start, length, timeline delay ms
VO=( "0.88 4.62 3000" "6.18 5.22 7800" "11.73 1.07 13200" "19.68 0.82 14450" )
# sfx: file delay_ms gain_dB trim_s
EV=( "whoosh_mixkit-1485.mp3 100 -18 0" "writing-scribble_mixkit-2369.mp3 950 -18 0.45"
     "whoosh_mixkit-1489.mp3 3000 -18 0" "click_mixkit-1133.mp3 3300 -14 0"
     "impact_mixkit-1143.mp3 7050 -22 0" "whoosh_mixkit-1490.mp3 7700 -18 0"
     "impact_mixkit-1143.mp3 9800 -22 0" "writing-scribble_mixkit-2369.mp3 11750 -18 0.5"
     "whoosh_mixkit-1491.mp3 13000 -18 0" "impact_mixkit-1143.mp3 13220 -22 0"
     "whoosh_mixkit-1492.mp3 14400 -18 0" "whoosh_mixkit-1714.mp3 14470 -18 0"
     "whoosh_mixkit-1485.mp3 15900 -18 0" )
IN=(-i "$M"); FC="[0:a]atrim=0:21.5,aformat=sample_rates=48000:channel_layouts=stereo,loudnorm=I=-20:TP=-2:LRA=9,aresample=48000,"
FC+="volume='1-0.62*clip((t-2.7)/0.4,0,1)*(1-clip((t-15.3)/0.6,0,1))':eval=frame,afade=t=in:d=0.4,afade=t=out:st=20.0:d=1.5[mu];"
MIX="[mu]"; k=1
for v in "${VO[@]}"; do set -- $v
  IN+=(-ss "$1" -t "$2" -i "$V"); fo=$(awk -v l="$2" 'BEGIN{printf "%.2f", l-0.12}')
  FC+="[$k:a]afade=t=in:d=0.03,afade=t=out:st=$fo:d=0.12,aformat=sample_rates=48000:channel_layouts=stereo,adelay=$3:all=1[v$k];"
  MIX+="[v$k]"; k=$((k+1))
done
for e in "${EV[@]}"; do set -- $e
  IN+=(-i "$S/$1"); tr=""
  if [ "$4" != "0" ]; then st=$(awk -v t="$4" 'BEGIN{printf "%.2f", t-0.1}'); tr="atrim=0:$4,afade=t=out:st=$st:d=0.1,"; fi
  FC+="[$k:a]aformat=sample_rates=48000:channel_layouts=stereo,${tr}volume=${3}dB,adelay=$2:all=1[s$k];"
  MIX+="[s$k]"; k=$((k+1))
done
IN+=(-i "$S/riser_mixkit-2283.mp3")
FC+="[$k:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=24.3:27.3,asetpts=PTS-STARTPTS,afade=t=in:d=1.2,volume=-20dB,adelay=12900:all=1[s$k];"
MIX+="[s$k]"; k=$((k+1))
FC+="${MIX}amix=inputs=$k:normalize=0:duration=longest,alimiter=limit=0.7:level=false,aresample=48000,atrim=0:21.5[a]"
ffmpeg -v error -y "${IN[@]}" -filter_complex "$FC" -map "[a]" -c:a pcm_s16le "$O/mix_v3.wav"
echo "mix: $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$O/mix_v3.wav") s"
ffmpeg -v error -i "$O/mix_v3.wav" -af "asetnsamples=48000,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.Peak_level:file=-" -f null - | grep -oE 'Peak_level=[-0-9.]+' | sed 's/Peak_level=//' | awk '{printf "%.0f ", $1}'; echo " (peak dBFS per second)"
echo "build v2 done"
