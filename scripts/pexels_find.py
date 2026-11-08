"""Usage: pexels_find.py <portrait|landscape|any> "<query>" ["<query>" ...]
Prints: id width height best-url(<=4K) smallest-url | title, read from the search page's __NEXT_DATA__ JSON.
Titles say where a clip really is ("charminar" also returns Lucknow/Lahore); the orientation filter is ignored when few clips match."""
import json,re,subprocess,sys
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
orient=sys.argv[1]
for q in sys.argv[2:]:
    html=subprocess.run(["curl","-s","-A",UA,"-H","Accept: text/html,application/xhtml+xml","-H","Accept-Language: en-US,en;q=0.9","-L",f"https://www.pexels.com/search/videos/{q.replace(' ','%20')}/"+(f"?orientation={orient}" if orient!='any' else "")],capture_output=True,text=True,encoding="utf8").stdout
    m=re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>',html,re.S)
    print("==",q)
    if not m: continue
    seen=set()
    def walk(o):
        if isinstance(o,dict):
            a=o.get("attributes",o)
            if isinstance(a,dict) and "video" in a and isinstance(a.get("id"),int) and a["id"] not in seen:
                seen.add(a["id"]); v=a["video"]; files=v.get("video_files",[]) if isinstance(v,dict) else []
                files=[f for f in files if f.get("link")]
                best=max((f for f in files if f["width"]*f["height"]<=8294400),key=lambda f:f["width"]*f["height"],default=None)
                sm=min(files,key=lambda f:f["width"]*f["height"],default=None)
                print(a["id"],a["width"],a["height"],(best or {}).get("link",""),(sm or {}).get("link",""),"|",a.get("title"))
            for x in o.values(): walk(x)
        elif isinstance(o,list):
            for x in o: walk(x)
    walk(json.loads(m.group(1)))
