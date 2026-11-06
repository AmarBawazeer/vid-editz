"""Step 8: cover v2. Layers in the Cover timeline (top down): Logo · Front (badges, line, snow) · Abid cutout · Back (sky tint, WINTER?, icicles,
frost) · Misty sunrise. Exports videos/img0336/cover_1080x1920.png + cover_grid_1080x1440.png. Usage: step8_cover_v2.py <ffmpeg> [--no-cutout]"""
import base64, json, os, random, subprocess, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

ffmpeg = sys.argv[1]
W = 'videos/img0336/work/'
C = W + 'cover/'
OUT = 'videos/img0336/'
F = 'videos/dilse-popups/assets/fonts/'
b64 = lambda n: base64.b64encode(open(F + n, 'rb').read()).decode()
FACE = (540, 690)          # where Abid's face lands on the cover
S = 1.22                   # his scale
SRC_FACE = (530, 800)      # face in the source frame (16.4 s)
random.seed(336)

HEAD = f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>
@font-face {{ font-family: L; src: url(data:font/ttf;base64,{b64('LucidaFax-DemiboldItalic.ttf')}); }}
@font-face {{ font-family: SB; src: url(data:font/ttf;base64,{b64('LeagueSpartan-Black.ttf')}); }}
@font-face {{ font-family: SE; src: url(data:font/ttf;base64,{b64('LeagueSpartan-ExtraBold.ttf')}); }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }} html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.clip {{ position: absolute; inset: 0; visibility: hidden; }} .c {{ position: absolute; left: 0; width: 1080px; text-align: center; white-space: nowrap; }}
svg.full {{ position: absolute; left: 0; top: 0; }}
"""
TAIL = """<script>const tl = gsap.timeline({ paused: true }); tl.to({}, { duration: 1 }, 0);
window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl;</script></body></html>"""


def flake(cx, cy, r, c="#ffffff", w=3, op=1):
    import math
    d = ""
    for a in range(3):
        an = a * math.pi / 3; dx, dy = math.cos(an) * r, math.sin(an) * r
        d += f"M{cx - dx:.1f} {cy - dy:.1f} L{cx + dx:.1f} {cy + dy:.1f} "
    for a in range(6):
        an = a * math.pi / 3; bx, by = cx + math.cos(an) * r * .62, cy + math.sin(an) * r * .62
        for s in (-1, 1):
            b = an + s * .7
            d += f"M{bx:.1f} {by:.1f} L{bx + math.cos(b) * r * .32:.1f} {by + math.sin(b) * r * .32:.1f} "
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" opacity="{op}"/>'


def snow(n, y0, y1, rmax, op):
    return "".join(f'<circle cx="{random.uniform(0, 1080):.0f}" cy="{random.uniform(y0, y1):.0f}" r="{random.uniform(1.5, rmax):.1f}" fill="#fff" opacity="{random.uniform(op * .5, op):.2f}"/>'
                   for _ in range(n))


def frost_corner(cx, cy, sx, sy, n=14):
    """A cluster of snowflakes growing out of a corner."""
    out = []
    for _ in range(n):
        dx, dy = abs(random.gauss(0, 120)), abs(random.gauss(0, 120))
        out.append(flake(cx + sx * dx, cy + sy * dy, random.uniform(10, 34), "#eaf7ff", random.uniform(2, 4), random.uniform(.45, .9)))
    return "".join(out)


# icicles hanging off the bottom edge of WINTER? (x, length)
ICI = [(150, 54), (196, 30), (262, 70), (330, 38), (402, 62), (468, 26), (612, 66), (676, 34), (742, 58), (812, 30), (876, 74), (934, 40)]
icicles = "".join(f'<path d="M{x - 13} 524 Q{x} 532 {x + 13} 524 L{x + 2} {524 + l} Q{x} {528 + l} {x - 2} {524 + l} Z" fill="url(#ice)" stroke="#0b2a44" stroke-width="3"/>'
                  for x, l in ICI)

back = HEAD + f"""
#tint {{ position: absolute; inset: 0; background:
  linear-gradient(180deg, rgba(8,26,52,.92) 0%, rgba(12,40,74,.78) 22%, rgba(30,70,110,.35) 40%, rgba(30,70,110,0) 55%),
  radial-gradient(60% 40% at 0% 0%, rgba(205,238,255,.35), rgba(205,238,255,0) 70%),
  radial-gradient(60% 40% at 100% 100%, rgba(205,238,255,.28), rgba(205,238,255,0) 70%); }}
#glow {{ position: absolute; left: 60px; top: 520px; width: 960px; height: 900px; border-radius: 50%;
  background: radial-gradient(circle, rgba(255,190,90,.55) 0%, rgba(255,170,70,.2) 40%, rgba(255,170,70,0) 68%); }}
#hy {{ top: 292px; font: 52px SE; letter-spacing: .32em; color: #eaf7ff; text-shadow: 0 3px 14px rgba(0,0,0,.6); }}
#wi {{ top: 362px; font: 226px/1 SB; letter-spacing: -.015em; color: #d7f1ff;
  -webkit-text-stroke: 10px #0b2a44; paint-order: stroke fill;
  background: linear-gradient(180deg, #ffffff 0%, #d7f1ff 45%, #9fd3f2 100%); -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent;
  filter: drop-shadow(0 0 18px rgba(205,238,255,.7)) drop-shadow(0 10px 22px rgba(0,0,0,.55)); }}
.rule {{ position: absolute; top: 320px; height: 3px; width: 150px; background: linear-gradient(90deg, rgba(234,247,255,0), #eaf7ff); }}
</style></head><body><div class="clip" data-start="0" data-duration="1" data-track-index="0">
<div id="tint"></div><div id="glow"></div>
<div class="rule" style="left:120px"></div><div class="rule" style="left:810px;transform:scaleX(-1)"></div>
<div class="c" id="hy">HYDERABAD</div>
<div class="c" id="wi">WINTER?</div>
<svg class="full" width="1080" height="1920"><defs><linearGradient id="ice" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eaf7ff"/><stop offset="1" stop-color="#9fd3f2"/></linearGradient></defs>
{icicles}{frost_corner(0, 0, 1, 1)}{frost_corner(1080, 0, -1, 1, 10)}{frost_corner(0, 1920, 1, -1, 10)}{frost_corner(1080, 1920, -1, -1)}{snow(70, 0, 1920, 4.5, .8)}</svg>
</div>""" + TAIL

front = HEAD + f"""
#fade {{ position: absolute; left: 0; right: 0; top: 1240px; bottom: 0;
  background: linear-gradient(180deg, rgba(8,20,36,0) 0%, rgba(8,20,36,.85) 24%, rgba(8,20,36,.98) 42%, rgba(8,20,36,1) 100%); }}
.badge {{ position: absolute; color: #fff; text-shadow: 0 3px 14px rgba(0,0,0,.85); }}
.badge b {{ display: block; font: 104px/1 SB; -webkit-text-stroke: 8px #0b0b0b; paint-order: stroke fill; }}
.badge span {{ display: block; font: 30px SE; letter-spacing: .16em; margin-top: 8px; -webkit-text-stroke: 5px #0b0b0b; paint-order: stroke fill; }}
#t {{ left: 140px; top: 1010px; }} #t b {{ color: #fff4d6; }} #t span {{ color: #cdeeff; }}
#m {{ right: 56px; top: 986px; text-align: right; }} #m b {{ color: #ffd21f; font-size: 150px; }} #m span {{ color: #fff4d6; }}
#line {{ top: 1440px; font: italic 64px L; color: #ffd21f; -webkit-text-stroke: 8px #0b0b0b; paint-order: stroke fill; text-shadow: 0 6px 22px rgba(0,0,0,.6); }}
#sub {{ top: 1530px; font: 32px SE; letter-spacing: .22em; color: #eaf7ff; }}
</style></head><body><div class="clip" data-start="0" data-duration="1" data-track-index="0">
<div id="fade"></div>
<svg class="full" width="1080" height="1920">
  <!-- thermometer -->
  <path d="M82 1222 V1038 A20 20 0 0 1 122 1038 V1222 A40 40 0 1 1 82 1222 Z" fill="rgba(11,11,11,.35)" stroke="#0b0b0b" stroke-width="16" stroke-linejoin="round"/>
  <path d="M82 1222 V1038 A20 20 0 0 1 122 1038 V1222 A40 40 0 1 1 82 1222 Z" fill="none" stroke="#fff4d6" stroke-width="7" stroke-linejoin="round"/>
  <rect x="93" y="1110" width="18" height="130" rx="9" fill="#ff3b47"/><circle cx="102" cy="1256" r="27" fill="#ff3b47"/>
  <path d="M132 1060 H148 M132 1100 H148 M132 1140 H148 M132 1180 H148" stroke="#fff4d6" stroke-width="5" stroke-linecap="round"/>
  <!-- sun -->
  <g transform="translate(860 1052)"><circle r="30" fill="#ffd21f" stroke="#0b0b0b" stroke-width="6"/>
  {''.join(f'<path d="M{44 * __import__("math").cos(k * 0.7854):.1f} {44 * __import__("math").sin(k * 0.7854):.1f} L{64 * __import__("math").cos(k * 0.7854):.1f} {64 * __import__("math").sin(k * 0.7854):.1f}" stroke="#0b0b0b" stroke-width="13" stroke-linecap="round"/><path d="M{44 * __import__("math").cos(k * 0.7854):.1f} {44 * __import__("math").sin(k * 0.7854):.1f} L{64 * __import__("math").cos(k * 0.7854):.1f} {64 * __import__("math").sin(k * 0.7854):.1f}" stroke="#ffd21f" stroke-width="7" stroke-linecap="round"/>' for k in range(8))}</g>
  {snow(26, 600, 1400, 3.5, .7)}{flake(250, 860, 16, "#ffffff", 3, .8)}{flake(880, 760, 12, "#ffffff", 3, .7)}{flake(330, 1380, 14, "#ffffff", 3, .6)}
</svg>
<div class="badge" id="t"><b>16–18°</b><span>THAT'S IT</span></div>
<div class="badge" id="m"><b>2</b><span>PLEASANT<br>MONTHS</span></div>
<div class="c" id="line">Sweater weather? Not quite.</div>
</div>""" + TAIL
os.makedirs(OUT + 'popups', exist_ok=True)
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
if p["timeline"]["name"] != "Felix Reel IMG_0336":
    sys.exit("wrong timeline open")
grade = json.load(open(W + 'user_grade.json'))
have = {os.path.basename(m.get("path", "")) for m in p["media"]}
new = [os.path.abspath(C + f) for f in ("abid_164_cut.png", "bg_misty.png") if f not in have]
if new:
    call("import_media_file", {"paths": new})
p = json.loads(txt(call("get_project", {})))
media = {os.path.basename(m.get("path", "")): m["id"] for m in p["media"] if m.get("path")}
logo = next(v for k, v in media.items() if "GOLD BLACK" in k)
back_id, front_id = render(back, "Cover back v2"), render(front, "Cover front v2")

call("sequence_open", {"id": "seq_cover"})
cp = json.loads(txt(call("get_project", {})))
old = [c["id"] for t in cp["tracks"] for c in t["clips"]]
main = next(t["id"] for t in cp["tracks"] if t.get("role") == "main" or t["name"] in ("Main", "Footage", "Background", "Misty sunrise"))
cmds = []
if old:
    cmds.append({"command": "clip_delete", "input": {"ids": old, "ripple": False}})
for t in cp["tracks"]:
    if t["kind"] == "video" and t["id"] != main:
        cmds.append({"command": "track_remove", "input": {"id": t["id"]}})
cmds.append({"command": "track_update", "input": {"id": main, "patch": {"name": "Misty sunrise"}}})
for tid, name in [("cv_back", "Back (WINTER?, frost)"), ("cv_abid", "Abid cutout"), ("cv_front", "Front (badges, line)"), ("cv_logo", "Logo")]:
    cmds.append({"command": "track_add", "input": {"id": tid, "kind": "video", "name": name}})
tf = lambda s, x, y: {"x": x, "y": y, "scale": s, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}
fx, fy = SRC_FACE
ab = tf(S, round(FACE[0] - 540 - (fx - 540) * S), round(FACE[1] - 960 - (fy - 960) * S))
cmds += [
    {"command": "clip_add", "input": {"id": "cv_bg", "trackId": main, "kind": "image", "start": 0, "duration": 30, "assetId": media["bg_misty.png"], "inPoint": 0,
                                      "name": "Misty sunrise", "patch": {"color": dict(grade, vignette=0)}, "mode": "free"}},
    {"command": "clip_add", "input": {"id": "cv_backc", "trackId": "cv_back", "kind": "video", "start": 0, "duration": 30, "assetId": back_id, "inPoint": 0, "name": "Back", "mode": "free"}},
    {"command": "clip_add", "input": {"id": "cv_abidc", "trackId": "cv_abid", "kind": "image", "start": 0, "duration": 30, "assetId": media["abid_164_cut.png"], "inPoint": 0,
                                      "name": "Abid (rembg cutout)", "patch": {"transform": ab, "color": dict(grade, vignette=0)}, "mode": "free"}},
    {"command": "clip_add", "input": {"id": "cv_frontc", "trackId": "cv_front", "kind": "video", "start": 0, "duration": 30, "assetId": front_id, "inPoint": 0, "name": "Front", "mode": "free"}},
    {"command": "clip_add", "input": {"id": "cv_logoc", "trackId": "cv_logo", "kind": "image", "start": 0, "duration": 30, "assetId": logo, "inPoint": 0, "name": "Felix logo",
                                      "patch": {"transform": tf(0.30, 0, 640)}, "mode": "free"}}]
r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Cover v2"})))
print("build", r["applied"], r["failed"], [x for x in r["results"] if not x.get("ok")][:3])
if False:   # Lumen's matte keyed out the blue blazer; the cutout is a rembg PNG (scripts/cutout_still.py)
    t0 = time.time()
    print("cutout", txt(wait(call("cut_out_subject", {"clip_id": "cv_abidc", "mode": "cutout", "subject": "person"})))[:200], round(time.time() - t0), flush=True)
for x in call("get_frame", {"frame": 15, "width": 1080})["content"]:
    if x["type"] == "image":
        open(OUT + 'cover_1080x1920.png', 'wb').write(base64.b64decode(x["data"]))
subprocess.run([ffmpeg, "-v", "error", "-y", "-i", OUT + 'cover_1080x1920.png', "-vf", "scale=1080:1920,crop=1080:1440:0:240", OUT + 'cover_grid_1080x1440.png'], check=True)
call("sequence_open", {"id": "seq_main"}); call("seek", {"seconds": 0})
print(json.loads(txt(call("get_project", {})))["timeline"]["name"])
