"""Usage: pexels_photos.py "<query>" ["<query>" ...]   Prints: id width height image-url | title (Pexels PHOTO search page JSON)."""
import json, re, subprocess, sys
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
for q in sys.argv[1:]:
    html = subprocess.run(["curl", "-s", "-A", UA, "-H", "Accept: text/html,application/xhtml+xml", "-H", "Accept-Language: en-US,en;q=0.9", "-L",
                           f"https://www.pexels.com/search/{q.replace(' ', '%20')}/"], capture_output=True, text=True, encoding="utf8").stdout
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.S)
    print("==", q)
    if not m: continue
    seen = set()

    def walk(o):
        if isinstance(o, dict):
            a = o.get("attributes", o)
            if isinstance(a, dict) and isinstance(a.get("image"), dict) and isinstance(a.get("id"), int) and a["id"] not in seen:
                seen.add(a["id"]); im = a["image"]
                print(a["id"], a.get("width"), a.get("height"), im.get("download_link") or im.get("large") or im.get("medium"), "|", a.get("title"))
            for x in o.values(): walk(x)
        elif isinstance(o, list):
            for x in o: walk(x)
    walk(json.loads(m.group(1)))
