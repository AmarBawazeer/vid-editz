# usage: prev_ids.sh id... -> work/prev/<id>.png (4 frames from the smallest file, labelled)
cd "$(dirname "$0")"
for id in "$@"; do
  url=$(grep -m1 "^$id " pexels_full.txt | awk '{print $5}')
  [ -z "$url" ] && { echo "no url $id"; continue; }
  curl -s -L -A "Mozilla/5.0" -o prev/$id.mp4 "$url"
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 prev/$id.mp4)
  ffmpeg -v error -y -i prev/$id.mp4 -vf "fps=4/$d,scale=-2:300,tile=4x1,drawtext=fontfile='C\:/Windows/Fonts/arial.ttf':text='$id':x=8:y=8:fontsize=28:fontcolor=yellow:box=1:boxcolor=black" -frames:v 1 prev/$id.png
done
