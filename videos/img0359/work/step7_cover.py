"""Step 7: cover in its own Lumen timeline "Cover" (editable layers, top down): Logo · Front (JUST DO IT note, Efforts strip) · Abid cutout ·
Back (ALTITUDE paper letters, note, mountain) · Mountains. Layers prepared by larp-5b in work/cover/ (see cover_notes.txt).
Exports videos/img0359/cover_1080x1920.png + cover_grid_1080x1440.png. Usage: step7_cover.py <ffmpeg>"""
import base64, json, os, subprocess, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

ffmpeg = sys.argv[1]
W = 'videos/img0359/work/'; C = W + 'cover/'; OUT = 'videos/img0359/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]


def render(html, name):
    r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": name, "duration_seconds": 1, "place": False, "wait_seconds": 20})))
    while r.get("status") not in ("done", "completed", "error", "failed"):
        r = json.loads(txt(call("get_job", {"job_id": r["job_id"], "wait_seconds": 15})))
    return r["asset_ids"][0]


p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0359":
    sys.exit("wrong timeline open")
reel = p["timeline"]["id"]
grade = json.load(open(W + 'user_grade.json'))
have = {os.path.basename(m.get("path", "")) for m in p["media"]}
new = [os.path.abspath(C + f) for f in ("abid_cut.png", "bg.png") if f not in have]
if new:
    call("import_media_file", {"paths": new})
p = json.loads(txt(call("get_project", {})))
media = {os.path.basename(m.get("path", "")): m["id"] for m in p["media"] if m.get("path")}
logo = next(v for k, v in media.items() if "GOLD BLACK" in k)
back_id = render(open(C + 'cover_back.html', encoding='utf-8').read(), "Cover back")
front_id = render(open(C + 'cover_front.html', encoding='utf-8').read(), "Cover front")

print(txt(call("sequence_create", {"id": "seq_cover", "name": "Cover", "open": True}))[:120])
cp = json.loads(txt(call("get_project", {})))
assert cp["timeline"]["name"] == "Cover", cp["timeline"]
main = next(t["id"] for t in cp["tracks"] if t.get("role") == "main")
cmds = [{"command": "track_remove", "input": {"id": t["id"]}} for t in cp["tracks"] if t["kind"] == "video" and t["id"] != main]
cmds.append({"command": "track_update", "input": {"id": main, "patch": {"name": "Mountains"}}})
for tid, name in [("cv_back", "Back (ALTITUDE, note, mountain)"), ("cv_abid", "Abid cutout"), ("cv_front", "Front (JUST DO IT, Efforts)"), ("cv_logo", "Logo")]:
    cmds.append({"command": "track_add", "input": {"id": tid, "kind": "video", "name": name}})
tf = lambda s, x, y: {"x": x, "y": y, "scale": s, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}
cmds += [
    {"command": "clip_add", "input": {"id": "cv_bg", "trackId": main, "kind": "image", "start": 0, "duration": 30, "assetId": media["bg.png"], "inPoint": 0,
                                      "name": "Mountains", "patch": {"color": dict(grade, vignette=0)}, "mode": "free"}},
    {"command": "clip_add", "input": {"id": "cv_backc", "trackId": "cv_back", "kind": "video", "start": 0, "duration": 30, "assetId": back_id, "inPoint": 0, "name": "Back", "mode": "free"}},
    {"command": "clip_add", "input": {"id": "cv_abidc", "trackId": "cv_abid", "kind": "image", "start": 0, "duration": 30, "assetId": media["abid_cut.png"], "inPoint": 0,
                                      "name": "Abid (rembg cutout)", "patch": {"transform": tf(1.15, 115, 0), "color": dict(grade, vignette=0)}, "mode": "free"}},
    {"command": "clip_add", "input": {"id": "cv_frontc", "trackId": "cv_front", "kind": "video", "start": 0, "duration": 30, "assetId": front_id, "inPoint": 0, "name": "Front", "mode": "free"}},
    {"command": "clip_add", "input": {"id": "cv_logoc", "trackId": "cv_logo", "kind": "image", "start": 0, "duration": 30, "assetId": logo, "inPoint": 0, "name": "Felix logo",
                                      "patch": {"transform": tf(0.26, 365, -163)}, "mode": "free"}}]
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Cover"})))
print("build", r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])
for x in call("get_frame", {"frame": 15, "width": 1080})["content"]:
    if x["type"] == "image":
        open(OUT + 'cover_1080x1920.png', 'wb').write(base64.b64decode(x["data"]))
subprocess.run([ffmpeg, "-v", "error", "-y", "-i", OUT + 'cover_1080x1920.png', "-vf", "scale=1080:1920,crop=1080:1440:0:240", OUT + 'cover_grid_1080x1440.png'], check=True)
call("sequence_open", {"id": reel}); call("seek", {"seconds": 0})
print(json.loads(txt(call("get_project", {})))["timeline"]["name"])
