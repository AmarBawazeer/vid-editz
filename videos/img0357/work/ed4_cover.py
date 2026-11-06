"""Editorial redesign of IMG_0357, step 4: the cover, as layers in a "Cover editorial" timeline (cover-design-standard, editorial kit).
Layers: a rendered ground (deep espresso to bronze, gold hairline curves like the Felix outro, soft light), the giant hook word as an
editable Fraunces title behind the head, the rembg cutout of Abid (pose B, user grade without vignette), a rendered overlay
(tracked label, gold hairlines, italic serif line, two small facts), the logo. Saves cover_editorial_1080x1920.png + the 3:4 grid crop.
Usage: ed4_cover.py"""
import base64, json, os, subprocess, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'videos/img0357/work')
from lumen_call import call, rpc
import editorial_mg as E

W = 'videos/img0357/work/'; OUT = 'videos/img0357/'; NAME = "Cover editorial"
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "ed", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
proj = lambda: json.loads(txt(call("get_project", {})))
GRADE = json.load(open(W + 'user_grade.json'))
meta = json.load(open(W + 'ids.json', encoding='utf-8')); A = meta['assets']
p = proj()
if p["name"] != "Felix Reel IMG_0357":
    sys.exit("wrong project")
main_id = next(t["id"] for t in json.loads(txt(call("list_timelines", {})))["timelines"] if t["name"] == "Felix Reel IMG_0357 editorial")
cut_id = next(m["id"] for m in p["media"] if m["name"].startswith("cutout_B_why"))


def render(html, name):
    r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": name, "duration_seconds": 1, "place": False, "wait_seconds": 15})))
    while str(r.get("status")) not in ("done", "completed", "error", "failed"):
        r = json.loads(txt(call("get_job", {"job_id": r.get("job_id") or r.get("id"), "wait_seconds": 15})))
    return r["asset_ids"][0]


# ---- ground: espresso/bronze gradient, two gold hairline curves (outro language), a warm light top-left, fine grain against banding
ground = E.page("""<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920">
<defs>
 <linearGradient id="bg" x1="0" y1="0" x2="0.3" y2="1"><stop offset="0" stop-color="#2A1E12"/><stop offset=".55" stop-color="#17110A"/><stop offset="1" stop-color="#0E0A06"/></linearGradient>
 <radialGradient id="lt" cx="22%" cy="14%" r="60%"><stop offset="0" stop-color="#8C6A2A" stop-opacity=".55"/><stop offset="1" stop-color="#8C6A2A" stop-opacity="0"/></radialGradient>
 <radialGradient id="lt2" cx="80%" cy="92%" r="55%"><stop offset="0" stop-color="#5F4731" stop-opacity=".5"/><stop offset="1" stop-color="#5F4731" stop-opacity="0"/></radialGradient>
 <linearGradient id="gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#E3B04B" stop-opacity="0"/><stop offset=".5" stop-color="#F0CF8A"/><stop offset="1" stop-color="#E3B04B" stop-opacity="0"/></linearGradient>
 <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope=".06"/></feComponentTransfer></filter>
</defs>
<rect width="1080" height="1920" fill="url(#bg)"/><rect width="1080" height="1920" fill="url(#lt)"/><rect width="1080" height="1920" fill="url(#lt2)"/>
<path d="M-40 420 C260 300 520 120 1120 40" fill="none" stroke="url(#gl)" stroke-width="2.2" opacity=".9"/>
<path d="M-40 470 C300 360 560 170 1120 90" fill="none" stroke="url(#gl)" stroke-width="1.2" opacity=".6"/>
<path d="M-40 1500 C360 1560 700 1700 1120 1880" fill="none" stroke="url(#gl)" stroke-width="2.2" opacity=".9"/>
<path d="M-40 1560 C380 1620 720 1760 1120 1940" fill="none" stroke="url(#gl)" stroke-width="1.2" opacity=".6"/>
<rect width="1080" height="1920" filter="url(#grain)" opacity=".5"/>
</svg>""", "", 1)

# ---- overlay: label above the hook, hairlines, the italic line and two facts low in the frame (inside the 3:4 crop: y 240-1680)
overlay = E.page(E.label("l", "Camera challans · Hyderabad", 404, 30, "gold") + E.line("q", "hi", "Why so stubborn?", 1430, 104)
                 + E.label("f1", "Your safety", 1600, 30, left=236) + E.label("f2", "Your money", 1600, 30, left=600),
                 """tl.set(["#l", "#f1", "#f2"], { opacity: 1 }, 0); tl.set("#q", { opacity: 1 }, 0); tl.set("#q > span", { yPercent: 0 }, 0);
rule(380, 700, 452, 0, .01); rule(300, 780, 1572, 0, .01); vrule(540, 1596, 1640, 0, .01, GD, 1.5);""", 1)

tls = json.loads(txt(call("list_timelines", {})))["timelines"]
old = next((t for t in tls if t["name"] == NAME), None)
if old:
    call("sequence_open", {"id": old["id"]})
    p = proj()
    ids = [c["id"] for t in p["tracks"] for c in t["clips"]]
    if ids:
        call("clip_delete", {"ids": ids, "ripple": False})
else:
    call("sequence_create", {"id": "seq_cover_ed", "name": NAME, "settings": {"width": 1080, "height": 1920, "fps": 30}, "open": True})
p = proj(); assert p["timeline"]["name"] == NAME
T = {t["name"]: t["id"] for t in p["tracks"]}
for n in ("Ground", "Behind", "Cutout", "Overlay", "Logo"):
    if n not in T:
        call("track_add", {"id": "cved_" + n.lower(), "kind": "video", "name": n}); T[n] = "cved_" + n.lower()
order = ["Logo", "Overlay", "Cutout", "Behind", "Ground"]
for i, n in enumerate(order):
    call("track_move", {"id": T[n], "index": i})
g_id = render(ground, "Cover ground (ed)"); o_id = render(overlay, "Cover overlay (ed)")
tr = lambda x, y, s: {"x": x, "y": y, "scale": s, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}
cmds = [{"command": "clip_add", "input": {"id": "cved_g", "trackId": T["Ground"], "kind": "video", "start": 0, "duration": 30, "assetId": g_id, "inPoint": 0, "name": "Ground", "mode": "free"}},
        {"command": "clip_add", "input": {"id": "cved_abid", "trackId": T["Cutout"], "kind": "image", "start": 0, "duration": 30, "assetId": cut_id, "inPoint": 0, "name": "Abid cutout",
                                          "patch": {"transform": tr(43, -128, 1.45), "color": dict(GRADE, vignette=0)}, "mode": "free"}},
        {"command": "clip_add", "input": {"id": "cved_o", "trackId": T["Overlay"], "kind": "video", "start": 0, "duration": 30, "assetId": o_id, "inPoint": 0, "name": "Overlay", "mode": "free"}},
        {"command": "clip_add", "input": {"id": "cved_logo", "trackId": T["Logo"], "kind": "image", "start": 0, "duration": 30, "assetId": A["Felix REALESTATE GOLD BLACK.png"], "inPoint": 0,
                                          "name": "Felix logo", "patch": {"transform": tr(330, -700, 0.30)}, "mode": "free"}}]
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Cover editorial layers"}))); print("layers", r.get("applied"), r.get("failed"))
r = json.loads(txt(call("add_title", {"text": "NO HELMET?", "at_seconds": 0, "duration_seconds": 1, "preset": "headline", "track_id": T["Behind"]})))
tid = r.get("clip_id") or r.get("id") or r.get("result")
cur = json.loads(txt(call("get_clip", {"clip_ids": [tid]})))["clips"][0]
st = dict(cur["text"]); st.update({"font": "fraunces", "size": 196, "weight": 500, "color": "#FBF3E2", "letterSpacing": 0.05, "uppercase": True, "background": "transparent",
                                  "shadow": 0.35, "outline": {"color": "#E3B04B", "width": 0}})
call("clip_update", {"ids": [tid], "patch": {"name": "NO HELMET? (behind)", "text": st, "transform": tr(0, -372, 1), "animation": {"in": {"preset": "none", "duration": 1}, "out": {"preset": "none", "duration": 1}}}})
for x in call("get_frame", {"time_seconds": 0.5, "width": 1080})["content"]:
    if x["type"] == "image":
        open(OUT + 'cover_editorial_1080x1920.png', "wb").write(base64.b64decode(x["data"]))
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", OUT + 'cover_editorial_1080x1920.png', "-vf", "crop=1080:1440:0:240", OUT + 'cover_editorial_grid_1080x1440.png'], check=True)
call("sequence_open", {"id": main_id})
print("cover saved; timeline open:", proj()["timeline"]["name"])
