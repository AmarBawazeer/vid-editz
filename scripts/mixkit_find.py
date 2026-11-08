"""Usage: mixkit_find.py sfx <term> | music <tag>   -> id, length, title per card (sfx url: assets.mixkit.co/active_storage/sfx/<id>/<id>-preview.mp3, music: assets.mixkit.co/music/<id>/<id>.mp3)"""
import re, subprocess, sys, html as H
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
kind, q = sys.argv[1], sys.argv[2]   # kind: sfx (free-sound-effects/<q>/) or music (free-stock-music/tag/<q>/)
url = f"https://mixkit.co/free-sound-effects/{q}/" if kind == "sfx" else f"https://mixkit.co/free-stock-music/tag/{q}/"
s = subprocess.run(["curl", "-s", "-A", UA, "-L", url], capture_output=True, text=True, encoding="utf8").stdout
for card in s.split('class="item-grid-card ')[1:]:
    i = re.search(r'item-id-value="(\d+)"', card); t = re.search(r'item-grid-card__title[^>]*>\s*([^<]+)', card)
    d = re.search(r'(\d+:\d\d)', card)
    if i: print(i.group(1), (d.group(1) if d else ""), H.unescape(t.group(1).strip()) if t else "?")
