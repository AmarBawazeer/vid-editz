#!/usr/bin/env bash
# Preview picture track: five Felicity site clips (4K iPhone, portrait), each with a slow 7 % push-in,
# the ffmpeg stand-in for the user's Lumen grade, 0.3 s dissolves on every cut, then the Felicity outro (ungraded).
# Timeline: 0-3.2 highway POV | 3.2-6.3 entrance gate | 6.3-9.4 layout markers | 9.4-13.6 boundary pillars + sky
#           13.6-15.4 Felix flag | 15.1-20.7 Felicity outro.  Output: work/base_v1.mp4 (video only, 30 fps).
set -e
cd "C:/Users/felix/Downloads/larp"; source scripts/env.sh
B=/c/Users/felix/Downloads/broll/landscape
O=videos/ai-rent-to-plot/work
GR="eq=contrast=1.07:saturation=1.38,vignette=angle=PI/7"
seg() { echo "[$1:v]setpts=PTS-STARTPTS,fps=30,zoompan=z='1+0.07*on/$2':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,$GR,settb=AVTB,setsar=1,format=yuv420p[$3];"; }
FC="$(seg 0 105 a)$(seg 1 102 b)$(seg 2 102 c)$(seg 3 135 d)$(seg 4 69 e)"
FC+="[5:v]setpts=PTS-STARTPTS,fps=30,scale=1080:1920,settb=AVTB,setsar=1,format=yuv420p[o];"
FC+="[a][b]xfade=transition=fade:duration=0.3:offset=3.2[ab];"
FC+="[ab][c]xfade=transition=fade:duration=0.3:offset=6.3[abc];"
FC+="[abc][d]xfade=transition=fade:duration=0.3:offset=9.4[abcd];"
FC+="[abcd][e]xfade=transition=fade:duration=0.3:offset=13.6[abcde];"
FC+="[abcde][o]xfade=transition=fade:duration=0.3:offset=15.1[v]"
ffmpeg -v error -y \
  -ss 3.0 -t 3.5 -i "$B/tree-lined-highway-approach-0150.mov" \
  -ss 9.0 -t 3.4 -i "$B/plot-entrance-gate-pillars-0180.mov" \
  -ss 1.0 -t 3.4 -i "$B/plotted-layout-markers-0172.mov" \
  -ss 0.8 -t 4.5 -i "$B/plot-boundary-pillars-clouds-0195.mov" \
  -ss 1.0 -t 2.3 -i "$B/nursery-rows-felix-flag-0171.mov" \
  -i videos/img0332/Felicity_outro_h264.mp4 \
  -filter_complex "$FC" -map "[v]" -an -c:v libx264 -preset fast -crf 15 -pix_fmt yuv420p -r 30 "$O/base_v1.mp4"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$O/base_v1.mp4"
echo "base done"
