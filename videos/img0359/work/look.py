"""look.py <tag> t1 t2 ... : grab Lumen frames (width 360) and tile them into work/<tag>.png with time labels."""
import base64, json, subprocess, sys, os
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc
W = 'videos/img0359/work/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
tag, ts = sys.argv[1], [float(x) for x in sys.argv[2:]]
paths = []
for t in ts:
    for c in call("get_frame", {"time_seconds": t, "width": 360})["content"]:
        if c["type"] == "image":
            pth = f"{W}_f_{t:06.2f}.png"; open(pth, "wb").write(base64.b64decode(c["data"])); paths.append((t, pth))
ff = os.environ.get("FFMPEG", "ffmpeg")
args = [ff, "-v", "error", "-y"]
for t, pth in paths:
    args += ["-i", pth]
n = len(paths); cols = min(n, 6)
lab = ";".join(f"[{i}:v]drawtext=fontfile='C\:/Windows/Fonts/arial.ttf':text='{t:.2f}':x=6:y=6:fontsize=26:fontcolor=yellow:box=1:boxcolor=black@0.5[v{i}]" for i, (t, _) in enumerate(paths))
layout = "|".join(f"{(i % cols) * 360}_{(i // cols) * 640}" for i in range(n))
fc = lab + ";" + "".join(f"[v{i}]" for i in range(n)) + (f"xstack=inputs={n}:layout={layout}:fill=black" if n > 1 else "null")
subprocess.run(args + ["-filter_complex", fc, W + tag + ".png"], check=True)
for _, pth in paths:
    os.remove(pth)
print(W + tag + ".png")
