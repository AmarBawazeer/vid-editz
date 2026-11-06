"""Step 11: cover v2. Layers in the Cover timeline (top down): Logo · Front (ribbon, facts) · Abid cutout · Back (brand, price, glow) · Site photo.
Exports videos/img0332/cover_1080x1920.png + cover_grid_1080x1440.png. Usage: step11_cover_v2.py <ffmpeg> [--no-cutout]"""
import base64, json, os, subprocess, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

ffmpeg = sys.argv[1]
W = 'videos/img0332/work/'
C = W + 'cover/'
OUT = 'videos/img0332/'
F = 'videos/dilse-popups/assets/fonts/'
b64f = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
LEAF = b64f('videos/img0332/brand/felicity_leaf_256.png')
GOLD, CREAM, GREEN = "#d4b06a", "#f3ead6", "#112b24"
FACE = (560, 1060)          # where Abid's face lands on the cover
S = 1.25                    # his scale

HEAD = f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Cormorant+SC:wght@600;700&family=Montserrat:wght@600;700;800&display=block" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>
@font-face {{ font-family: SpartanBlack; src: url(data:font/ttf;base64,{b64f(F + 'LeagueSpartan-Black.ttf')}); }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }} html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.clip {{ position: absolute; inset: 0; visibility: hidden; }} .c {{ position: absolute; left: 0; width: 1080px; text-align: center; }}
"""
TAIL = """<script>const tl = gsap.timeline({ paused: true }); tl.to({}, { duration: 1 }, 0);
window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl;</script></body></html>"""

back = HEAD + f"""
#shade {{ position: absolute; inset: 0; background:
  linear-gradient(180deg, rgba(17,43,36,.96) 0%, rgba(17,43,36,.93) 34%, rgba(17,43,36,.55) 52%, rgba(17,43,36,.15) 66%, rgba(11,31,26,.55) 86%, rgba(11,31,26,.9) 100%); }}
#glow {{ position: absolute; left: 140px; top: 820px; width: 840px; height: 840px; border-radius: 50%;
  background: radial-gradient(circle, rgba(212,176,106,.55) 0%, rgba(212,176,106,.18) 42%, rgba(212,176,106,0) 70%); }}
#leaf {{ position: absolute; left: 498px; top: 252px; width: 84px; height: 84px; }}
#name {{ top: 300px; font: 200px/1.1 "Great Vibes", cursive; color: {GOLD}; text-shadow: 0 6px 28px rgba(0,0,0,.45); }}
#loc {{ top: 552px; font: 700 40px "Cormorant SC", serif; letter-spacing: .12em; color: {CREAM}; }}
.rule {{ position: absolute; top: 576px; width: 120px; height: 2px; background: {GOLD}; }}
#from {{ top: 626px; font: 800 40px Montserrat, sans-serif; letter-spacing: .3em; color: #fff; }}
#price {{ top: 668px; font: 230px/1 SpartanBlack, "Nirmala UI", sans-serif; color: {GOLD}; letter-spacing: -.02em;
  -webkit-text-stroke: 4px rgba(0,0,0,.25); text-shadow: 0 10px 34px rgba(0,0,0,.5); }}
#price small {{ font-size: .34em; letter-spacing: .02em; color: {CREAM}; vertical-align: .9em; margin-left: 10px; }}
#price .r {{ font-size: .6em; vertical-align: .32em; margin-right: 4px; }}
</style></head><body><div class="clip" data-start="0" data-duration="1" data-track-index="0">
<div id="shade"></div><div id="glow"></div>
<img id="leaf" src="data:image/png;base64,{LEAF}">
<div class="c" id="name">Felicity</div>
<div class="rule" style="left:150px"></div><div class="rule" style="left:810px"></div>
<div class="c" id="loc">Edulapally · Shadnagar</div>
<div class="c" id="from">PLOTS FROM</div>
<div class="c" id="price"><span class="r">₹</span>18<small>LAKH</small></div>
</div>""" + TAIL

front = HEAD + f"""
#rib {{ position: absolute; left: -30px; top: 1128px; width: 450px; padding: 20px 0 18px 66px; background: #d7262f; transform: rotate(-5deg);
  box-shadow: 0 12px 30px rgba(0,0,0,.45); }}
#rib b {{ display: block; font: 800 30px Montserrat, sans-serif; letter-spacing: .14em; color: #fff; }}
#rib i {{ display: block; font: 64px/1.05 SpartanBlack, sans-serif; font-style: normal; color: #fff; letter-spacing: .01em; margin-top: 6px; }}
.fact {{ position: absolute; right: 52px; text-align: right; color: #fff; text-shadow: 0 3px 14px rgba(0,0,0,.85), 0 0 2px rgba(0,0,0,.9); }}
.fact b {{ display: block; font: 76px/1 SpartanBlack, "Nirmala UI", sans-serif; color: {GOLD}; -webkit-text-stroke: 3px rgba(0,0,0,.35); }}
.fact span {{ display: block; font: 800 26px Montserrat, sans-serif; letter-spacing: .16em; margin-top: 6px; }}
</style></head><body><div class="clip" data-start="0" data-duration="1" data-track-index="0">
<div id="rib"><b>RATES RISE AFTER</b><i>DEC 31</i></div>
<div class="fact" style="top:1236px"><b>150</b><span>GAJ PLOTS</span></div>
<div class="fact" style="top:1408px"><b>₹19.5 L</b><span>CORNER PLOT</span></div>
</div>""" + TAIL
for n, h in (("Cover_back", back), ("Cover_front", front)):
    open(f'{OUT}popups/{n}.html', 'w', encoding='utf-8').write(h)

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]


def wait(res):
    while True:
        try:
            st = json.loads(txt(res))
        except ValueError:
            return res
        if not (isinstance(st, dict) and st.get("status") == "running" and st.get("call_id")):
            return res
        time.sleep(5)
        res = call("get_tool_result", {"call_id": st["call_id"]})


def render(html, name):
    r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": name, "duration_seconds": 1, "place": False, "wait_seconds": 20})))
    while r.get("status") not in ("done", "completed", "error", "failed"):
        r = json.loads(txt(call("get_job", {"job_id": r["job_id"], "wait_seconds": 15})))
    return r["asset_ids"][0]


p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0332":
    sys.exit("wrong timeline open")
grade = json.load(open(W + 'user_grade.json'))
have = {os.path.basename(m.get("path", "")) for m in p["media"]}
new = [os.path.abspath(C + f) for f in ("abid_f82_1898.mp4", "site_pillars.png") if f not in have]
if new:
    call("import_media_file", {"paths": new})
p = json.loads(txt(call("get_project", {})))
media = {os.path.basename(m.get("path", "")): m["id"] for m in p["media"] if m.get("path")}
logo = next(v for k, v in media.items() if "GOLD BLACK" in k)
back_id, front_id = render(back, "Cover back"), render(front, "Cover front")

call("sequence_open", {"id": "seq_cover"})
cp = json.loads(txt(call("get_project", {})))
old = [c["id"] for t in cp["tracks"] for c in t["clips"]]
main = next(t["id"] for t in cp["tracks"] if t.get("role") == "main" or t["name"] in ("Main", "Footage"))
cmds = []
if old:
    cmds.append({"command": "clip_delete", "input": {"ids": old, "ripple": False}})
for t in cp["tracks"]:
    if t["kind"] == "video" and t["id"] != main:
        cmds.append({"command": "track_remove", "input": {"id": t["id"]}})
cmds.append({"command": "track_update", "input": {"id": main, "patch": {"name": "Site photo"}}})
for tid, name in [("cv_back", "Back (brand, price)"), ("cv_abid", "Abid cutout"), ("cv_front", "Front (ribbon, facts)"), ("cv_logo", "Logo")]:
    cmds.append({"command": "track_add", "input": {"id": tid, "kind": "video", "name": name}})
tf = lambda s, x, y: {"x": x, "y": y, "scale": s, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}
fx, fy = 460, 760
ab = tf(S, round(FACE[0] - 540 - (fx - 540) * S), round(FACE[1] - 960 - (fy - 960) * S))
cmds += [
    {"command": "clip_add", "input": {"id": "cv_site", "trackId": main, "kind": "image", "start": 0, "duration": 30, "assetId": media["site_pillars.png"], "inPoint": 0,
                                      "name": "Site photo (Felicity layout)", "patch": {"color": dict(grade, vignette=0)}, "mode": "free"}},
    {"command": "clip_add", "input": {"id": "cv_backc", "trackId": "cv_back", "kind": "video", "start": 0, "duration": 30, "assetId": back_id, "inPoint": 0, "name": "Back", "mode": "free"}},
    {"command": "clip_add", "input": {"id": "cv_abidc", "trackId": "cv_abid", "kind": "video", "start": 0, "duration": 30, "assetId": media["abid_f82_1898.mp4"], "inPoint": 0,
                                      "name": "Abid", "patch": {"transform": ab, "color": dict(grade, vignette=0)}, "mode": "free"}},
    {"command": "clip_add", "input": {"id": "cv_frontc", "trackId": "cv_front", "kind": "video", "start": 0, "duration": 30, "assetId": front_id, "inPoint": 0, "name": "Front", "mode": "free"}},
    {"command": "clip_add", "input": {"id": "cv_logoc", "trackId": "cv_logo", "kind": "image", "start": 0, "duration": 30, "assetId": logo, "inPoint": 0, "name": "Felix logo",
                                      "patch": {"transform": tf(0.26, -380, 610)}, "mode": "free"}}]
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Cover v2"})))
print("build", r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])
if "--no-cutout" not in sys.argv:
    t0 = time.time()
    print("cutout", round(time.time() - t0), txt(wait(call("cut_out_subject", {"clip_id": "cv_abidc", "mode": "cutout", "subject": "person"})))[:200], flush=True)
for x in call("get_frame", {"frame": 15, "width": 1080})["content"]:
    if x["type"] == "image":
        open(OUT + 'cover_1080x1920.png', 'wb').write(base64.b64decode(x["data"]))
subprocess.run([ffmpeg, "-v", "error", "-y", "-i", OUT + 'cover_1080x1920.png', "-vf", "crop=1080:1440:0:240", OUT + 'cover_grid_1080x1440.png'], check=True)
call("sequence_open", {"id": "seq_main"}); call("seek", {"seconds": 0})
print(json.loads(txt(call("get_project", {})))["timeline"]["name"])
print(txt(call("save_project", {}))[:40])
