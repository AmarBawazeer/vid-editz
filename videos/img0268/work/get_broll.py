"""Fetch the chosen Pexels clips, make 1080x1920 30 fps CFR copies, log them. get_broll.py <ffmpeg> <bash>"""
import os, re, subprocess, sys, time

ffmpeg, bash = sys.argv[1:3]
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
PICKS = {
    "19444205": ("dubai_interchange_towers", "dubai skyline"),
    "5834559": ("newyork_street_flags_cabs", "new york city street"),
    "7125805": ("indian_man_laptop_office", "indian man office work laptop"),
    "7594018": ("gold_alarm_clock_hands", "clock"),
    "8027978": ("smartwatch_wrist_checking", "checking wrist watch time"),
    "13759626": ("hyderabad_it_towers", "hyderabad"),
    "13067174": ("plane_wing_landing_city", "airplane landing"),
    "9346266": ("indian_man_laptop_flags", "indian man office work laptop"),
    "16466805": ("hyderabad_metro_aerial", "hyderabad"),
}
os.makedirs("assets/stock/video", exist_ok=True)
pages = {}
for q in sorted({v[1] for v in PICKS.values()}):
    r = subprocess.run([bash, "scripts/pexels_search.sh", q, "portrait", "60"], capture_output=True, text=True)
    for line in r.stdout.splitlines():
        p = line.split()
        if len(p) >= 2:
            pages[p[0]] = p[1]
    time.sleep(4)
rows = []
for i, (name, _) in PICKS.items():
    url = pages.get(i)
    if not url:
        print("NO URL", i, name)
        continue
    raw = f"assets/stock/video/{name}_pexels-{i}_src.mp4"
    out = f"assets/stock/video/{name}_pexels-{i}.mp4"
    subprocess.run(["curl.exe", "-s", "-A", UA, "-L", "-o", raw, url], check=True)
    vf = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p"
    subprocess.run([ffmpeg, "-v", "error", "-y", "-i", raw, "-vf", vf, "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-g", "30", "-an", out], check=True)
    os.remove(raw)
    rows.append(f"{os.path.basename(out)}\tPexels\thttps://www.pexels.com/video/{i}/\tReel IMG_0268; 1080x1920 30fps CFR ({url})")
    print("ok", out, flush=True)
open("assets/stock/SOURCES.tsv", "a", encoding="utf-8").write("\n".join(rows) + "\n")
