"""Step 8: IMG_0357 cover as layers in a "Cover" timeline (cover-design-standard): dusk-road background (drawn, no stock),
giant NO HELMET? behind Abid's head (editable title), rembg cutout (pose B, user grade without vignette), the same realistic
helmet graphic resting on his open palm, a camera/e-challan badge, a bottom fade hiding the desk edge, "Why so stubborn?", logo.
Saves cover_1080x1920.png + cover_grid_1080x1440.png. Usage: step8_cover.py [--look] (frame only)"""
import base64, json, os, sys, time
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'videos/img0357/work')
from lumen_call import call, rpc

W = 'videos/img0357/work/'; C = 'videos/img0357/cover_peer/'; OUT = 'videos/img0357/'
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
proj = lambda: json.loads(txt(call("get_project", {})))
GRADE = json.load(open(W + 'user_grade.json'))
meta = json.load(open(W + 'ids.json', encoding='utf-8')); A = meta['assets']


def grab(path, width=1080):
    for x in call("get_frame", {"time_seconds": 0.5, "width": width})["content"]:
        if x["type"] == "image":
            open(path, "wb").write(base64.b64decode(x["data"]))


if "--look" in sys.argv:
    grab(W + 'cover_look.png', 540); sys.exit()

p = proj()
if p["name"] != "Felix Reel IMG_0357":
    sys.exit("wrong project")
tls = json.loads(txt(call("list_timelines", {})))["timelines"]
REDO = any(t["name"] == "Cover" for t in tls)
if REDO:
    call("sequence_open", {"id": next(t["id"] for t in tls if t["name"] == "Cover")})
main_id = p["timeline"]["id"]
if not REDO:
  call("sequence_create", {"id": "seq_cover57", "name": "Cover", "settings": {"width": 1080, "height": 1920, "fps": 30}, "open": True})
r = json.loads(txt(call("import_media_file", {"paths": [os.path.abspath(C + 'bg_idea_dusk_road_1080x1920.png'), os.path.abspath(C + 'cutout_B_why_28.77s_1080x1920.png')]})))
ids = dict(zip(["bg", "cut"], r["asset_ids"]))
p = proj(); T = {(t.get("role") or t["name"]): t["id"] for t in p["tracks"]}
call("track_add", {"id": "cv_cut", "kind": "video", "name": "Cutout"}); call("track_add", {"id": "cv_logo", "kind": "video", "name": "Logo"})
ORDER = ["Logo", "Overlay", "Cutout", "Titles", "Main"]
for i, n in enumerate(ORDER):
    tid = next(t["id"] for t in proj()["tracks"] if t["name"] == n)
    call("track_move", {"id": tid, "index": i})
tr = lambda x, y, s: {"x": x, "y": y, "scale": s, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}
cmds = [{"command": "clip_add", "input": {"id": "cv_bg", "trackId": T["main"], "kind": "image", "start": 0, "duration": 30, "assetId": ids["bg"], "inPoint": 0, "name": "Dusk road", "mode": "free"}},
        {"command": "clip_add", "input": {"id": "cv_abid", "trackId": "cv_cut", "kind": "image", "start": 0, "duration": 30, "assetId": ids["cut"], "inPoint": 0, "name": "Abid cutout",
                                          "patch": {"transform": tr(43, -128, 1.45), "color": dict(GRADE, vignette=0)}, "mode": "free"}},
        {"command": "clip_add", "input": {"id": "cv_logo1", "trackId": "cv_logo", "kind": "image", "start": 0, "duration": 30, "assetId": A["Felix REALESTATE GOLD BLACK.png"], "inPoint": 0,
                                          "name": "Felix logo", "patch": {"transform": tr(330, -640, 0.30)}, "mode": "free"}}]
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Cover layers"}))); print("layers", r.get("applied"), r.get("failed"))
# hook word behind the head
r = json.loads(txt(call("add_title", {"text": "NO HELMET?", "at_seconds": 0, "duration_seconds": 1, "preset": "headline", "track_id": T["titles"]})))
tid = r.get("clip_id") or r.get("id") or r.get("result")
cur = json.loads(txt(call("get_clip", {"clip_ids": [tid]})))["clips"][0]
st = dict(cur["text"]); st.update({"font": "archivo", "size": 178, "weight": 900, "color": "#FFCC00", "letterSpacing": -0.02, "background": "transparent",
                                  "shadow": 0.45, "outline": {"color": "#0b0b0b", "width": 0.06}})
call("clip_update", {"ids": [tid], "patch": {"name": "NO HELMET? (behind)", "text": st, "transform": tr(0, -478, 1), "animation": {"in": {"preset": "none", "duration": 1}, "out": {"preset": "none", "duration": 1}}}})

# graphics overlay: helmet on his palm, camera badge, bottom fade + line
import step6_helmet as h6
svg = h6.SVG.replace('<g id="fly"><g id="trk">', '<g id="fly"><g id="trk" transform="translate(884 880) rotate(-12) scale(0.9)">')
svg = svg.replace('<!-- padded rim around the face opening -->', '<path d="M-92 206 L-96 120 C-94 62 -50 40 0 40 C50 40 94 62 96 120 L92 206 Q0 236 -92 206 Z" fill="url(#inner)"/><!-- padded rim -->')
svg = svg.replace('<filter id="soft"', '<radialGradient id="inner" cx="50%" cy="35%" r="70%"><stop offset="0" stop-color="#2a2b30"/><stop offset=".7" stop-color="#101114"/><stop offset="1" stop-color="#040405"/></radialGradient><filter id="soft"', 1)
svg = svg.replace('stroke-dasharray="1" stroke-dashoffset="1"', '').replace('id="buckle" x="-14" y="274" width="28" height="12" rx="3" fill="#9aa0aa" stroke="#000" stroke-width="2" opacity="0"',
                                                                        'id="buckle" x="-14" y="274" width="28" height="12" rx="3" fill="#9aa0aa" stroke="#000" stroke-width="2"')
F = 'videos/dilse-popups/assets/fonts/'
b64 = lambda n: base64.b64encode(open(F + n, 'rb').read()).decode()
html = f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>
@font-face {{ font-family: LucidaFaxDI; src: url(data:font/ttf;base64,{b64('LucidaFax-DemiboldItalic.ttf')}); }}
@font-face {{ font-family: Spartan; src: url(data:font/ttf;base64,{b64('LeagueSpartan-ExtraBold.ttf')}); }}
* {{ margin: 0; padding: 0; }} html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }} .clip {{ position: absolute; inset: 0; visibility: hidden; }}
.fade {{ position: absolute; left: 0; top: 1440px; width: 1080px; height: 480px; background: linear-gradient(rgba(6,8,18,0), rgba(6,8,18,.92) 45%, #05060d); }}
.q {{ position: absolute; left: 0; width: 1080px; text-align: center; top: 1540px; font: 92px LucidaFaxDI; color: #ffd21f; -webkit-text-stroke: 9px #0b0b0b; paint-order: stroke fill; text-shadow: 0 6px 22px rgba(0,0,0,.6); }}
.cap {{ position: absolute; font: 800 34px Spartan; letter-spacing: .14em; text-transform: uppercase; color: #fff4d6; -webkit-text-stroke: 6px #0b0b0b; paint-order: stroke fill; }}
.red {{ color: #ff3b47; font-size: 46px; }}
</style></head><body><div class="clip" data-start="0" data-duration="1" data-track-index="0">
<div class="fade"></div>
{svg}
<svg width="1080" height="1920" style="position:absolute;left:0;top:0;overflow:visible">
 <g transform="translate(150 760)" fill="none" stroke-linejoin="round" stroke-linecap="round">
  <path d="M-62 -34 H-24 L-14 -52 H24 L34 -34 H62 V42 H-62 Z" stroke="#0b0b0b" stroke-width="16"/><path d="M-62 -34 H-24 L-14 -52 H24 L34 -34 H62 V42 H-62 Z" stroke="#fff4d6" stroke-width="7"/>
  <circle cx="0" cy="4" r="24" stroke="#0b0b0b" stroke-width="16"/><circle cx="0" cy="4" r="24" stroke="#fff4d6" stroke-width="7"/>
  <circle cx="44" cy="-18" r="6" fill="#ff3b47" stroke="none"/>
  <path d="M-92 -70 L-110 -88 M92 -70 L110 -88 M0 -78 V-100" stroke="#ffd21f" stroke-width="7"/>
 </g></svg>
<div class="cap red" style="left:60px;top:842px">E-CHALLAN</div>
<div class="cap" style="left:62px;top:900px">by photo</div>
<div class="q">Why so stubborn?</div>
</div><script>const tl = gsap.timeline({{ paused: true }}); tl.set({{}}, {{}}, 1);
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;</script></body></html>"""
os.makedirs('videos/img0357/popups/Cover', exist_ok=True); open('videos/img0357/popups/Cover/index.html', 'w', encoding='utf-8').write(html)
r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": "Cover graphics", "duration_seconds": 1, "place": False, "wait_seconds": 15})))
while str(r.get("status")) not in ("done", "completed", "error", "failed"):
    r = json.loads(txt(call("get_job", {"job_id": r.get("job_id") or r.get("id"), "wait_seconds": 15})))
call("clip_add", {"id": "cv_gfx", "trackId": T["Overlay"], "kind": "video", "start": 0, "duration": 30, "assetId": r["asset_ids"][0], "inPoint": 0, "name": "Cover graphics", "mode": "free"})
grab(W + 'cover_look.png', 540)
print("cover built; main timeline id", main_id)
