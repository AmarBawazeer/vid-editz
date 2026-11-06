import base64, json, subprocess, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

ffmpeg = sys.argv[1]
OUT = 'videos/img0268/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
reel = json.loads(txt(call("get_project", {})))["timeline"]["id"]
call("sequence_open", {"id": "seq_cover"})
tr = {"x": 315, "y": -800, "scale": 0.33, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}
print(txt(call("clip_update", {"ids": ["cov_lg"], "patch": {"transform": tr}})))
for c in call("get_frame", {"frame": 10, "width": 1080})["content"]:
    if c["type"] == "image":
        open(OUT + 'cover_1080x1920.png', 'wb').write(base64.b64decode(c["data"]))
subprocess.run([ffmpeg, "-v", "error", "-y", "-i", OUT + 'cover_1080x1920.png', "-vf", "scale=1080:1920,crop=1080:1440:0:240", OUT + 'cover_grid_1080x1440.png'], check=True)
call("sequence_open", {"id": reel})
p = json.loads(txt(call("get_project", {})))
print(p["timeline"], p.get("file"), p.get("unsaved_changes"), p["duration_seconds"])
