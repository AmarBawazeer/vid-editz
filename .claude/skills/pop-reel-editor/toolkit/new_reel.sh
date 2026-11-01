#!/usr/bin/env bash
# Start a new reel: new_reel.sh <folder-name> [template folder, default _kit (pop kit: kinetic lines, words behind him, face circle)]
# Copies the template's HyperFrames source (index.html, fonts/assets, config; no renders/work/broll/sfx) to videos/<name>,
# adds empty work/ broll/ renders/ and a reel.json skeleton (videos/_template/reel.json) for sfx_bake / build_reel / preview_reel.
set -e
source "$(dirname "${BASH_SOURCE[0]}")/env.sh"
name=$1; tpl=${2:-_kit}
[ -n "$name" ] || { echo "usage: new_reel.sh <name> [template]"; ls "$REEL_HOME/videos"; exit 1; }
src="$REEL_HOME/videos/$tpl"; dst="$REEL_HOME/videos/$name"
[ -d "$src" ] || { echo "no template $src"; exit 1; }
[ -e "$dst" ] && { echo "$dst exists"; exit 1; }
mkdir -p "$dst"/{work,broll,renders}
for f in "$src"/*; do                                    # top-level source files (html, data.js, face.js, config), no media
  [ -f "$f" ] || continue
  case "$f" in *.mp4|*.mov|*.png|*.jpg|*.wav|*/reel.json|*_caption.txt) ;; *) cp "$f" "$dst/" ;; esac
done
[ -d "$src/assets" ] && cp -r "$src/assets" "$dst/"
sed -i.bak "s/\"name\": \"[^\"]*\"/\"name\": \"$name\"/" "$dst/package.json" && rm -f "$dst/package.json.bak"
case "$tpl" in *cover*) ;; *) cp "$REEL_HOME/videos/_template/reel.json" "$dst/reel.json" ;; esac
echo "created $dst from $tpl"
echo "next: Resolve ref (python -X utf8 scripts/resolve_ref.py videos/$name/work) -> transcribe -> fill data.js -> render -> reel.json"
