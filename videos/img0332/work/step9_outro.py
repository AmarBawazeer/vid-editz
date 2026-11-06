"""Step 9: Felicity end card (from the client's brochure) rendered in HyperFrames, placed on the Outro track where the Felix outro was."""
import base64, json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0332/work/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
LEAF = base64.b64encode(open('videos/img0332/brand/felicity_leaf_256.png', 'rb').read()).decode()
DUR_F = 168
DUR = DUR_F / 30
GOLD, CREAM = "#cfac6b", "#efe6d2"

# soft leaf branches for the corners (stem + alternating leaves)
def branch(x, y, rot, scale, n=7):
    leaves = "".join(
        f'<path d="M0 0 C 18 -22, 58 -24, 80 0 C 58 24, 18 22, 0 0 Z" transform="translate({40 + k * 52} 0) rotate({-38 if k % 2 else 38}) scale({1 - k * .06})"/>'
        for k in range(n))
    return (f'<g class="br" transform="translate({x} {y}) rotate({rot}) scale({scale})">'
            f'<path d="M0 0 C 120 -10, 260 -6, 400 10" fill="none" stroke="#2f5443" stroke-width="5"/>{leaves}</g>')


html = f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Great+Vibes&family=Cormorant+SC:wght@500;600&family=Montserrat:wght@500;600&display=block" rel="stylesheet">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.clip {{ position: absolute; inset: 0; visibility: hidden; }}
#bg {{ position: absolute; inset: 0; background: radial-gradient(120% 80% at 50% 42%, #18392f 0%, #112b24 55%, #0b1f1a 100%); }}
#leaves {{ position: absolute; inset: 0; overflow: visible; }} #leaves .br {{ fill: #24473a; }}
#grain {{ position: absolute; inset: 0; opacity: .07; background-image: radial-gradient(#fff 1px, transparent 1px); background-size: 3px 3px; }}
#card {{ position: absolute; inset: 0; transform-origin: 50% 45%; }}
.c {{ position: absolute; left: 0; width: 1080px; text-align: center; }}
#leaf {{ position: absolute; left: 470px; top: 330px; width: 140px; height: 140px; }}
#name {{ top: 500px; font: 270px/1.15 "Great Vibes", cursive; color: {GOLD}; padding: 0 60px; text-shadow: 0 6px 30px rgba(0,0,0,.35); }}
#by {{ top: 858px; font: 600 34px "Cormorant SC", serif; letter-spacing: .1em; color: {GOLD}; }}
.rule {{ position: absolute; top: 880px; height: 2px; width: 190px; background: {GOLD}; }}
#loc {{ top: 946px; font: 600 70px "Cormorant SC", serif; letter-spacing: .04em; color: {GOLD}; }}
#beh {{ top: 1036px; font: 500 44px "Cormorant SC", serif; letter-spacing: .08em; color: {CREAM}; }}
#lrs {{ top: 1136px; font: 600 40px Montserrat, sans-serif; letter-spacing: .1em; color: #fff; }}
#perf {{ top: 1220px; font: 500 26px Montserrat, sans-serif; letter-spacing: .14em; color: {CREAM}; }}
#dm {{ top: 1316px; font: 600 30px Montserrat, sans-serif; letter-spacing: .18em; color: {CREAM}; }}
#ph {{ top: 1360px; font: 600 64px "Cormorant SC", serif; letter-spacing: .06em; color: {GOLD}; }}
.prule {{ position: absolute; top: 1300px; left: 440px; width: 200px; height: 2px; background: {GOLD}; opacity: .7; }}
</style></head><body><div class="clip" data-start="0" data-duration="{DUR:.3f}" data-track-index="0">
<div id="bg"></div>
<svg id="leaves" width="1080" height="1920" viewBox="0 0 1080 1920">
<g id="bl1">{branch(-60, 120, 18, 1.5)}</g><g id="bl2">{branch(1140, 60, 150, 1.3)}</g>
<g id="bl3">{branch(-80, 1720, -24, 1.4)}</g><g id="bl4">{branch(1160, 1820, -160, 1.6)}</g></svg>
<div id="grain"></div>
<div id="card">
<img id="leaf" src="data:image/png;base64,{LEAF}">
<div class="c" id="name">Felicity</div>
<div class="rule" id="rl" style="left:190px;transform-origin:100% 50%"></div><div class="rule" id="rr" style="left:700px;transform-origin:0 50%"></div>
<div class="c" id="by">By Felix Marketing</div>
<div class="c" id="loc">Edulapally, Shadnagar</div>
<div class="c" id="beh">Behind Symbiosis College</div>
<div class="c" id="lrs">LRS INITIATED GP LAYOUT</div>
<div class="c" id="perf">PERFECT FOR INVESTMENT &amp; LIVING</div>
<div class="prule" id="pr2"></div>
<div class="c" id="dm">DM FOR MORE DETAILS</div>
<div class="c" id="ph">+91 76759 55576</div>
</div></div>
<script>
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#bg", {{ opacity: 0 }}, {{ opacity: 1, duration: .3, ease: "power2.out" }}, 0);
tl.fromTo("#grain", {{ opacity: 0 }}, {{ opacity: .07, duration: .3 }}, 0);
[["#bl1", -60, -40], ["#bl2", 60, -40], ["#bl3", -60, 40], ["#bl4", 60, 40]].forEach(([s, x, y], i) => {{
  tl.fromTo(s, {{ opacity: 0, x, y }}, {{ opacity: .9, x: 0, y: 0, duration: 1.4, ease: "power2.out" }}, .1 + i * .06);
  tl.to(s, {{ rotation: i % 2 ? 2 : -2, svgOrigin: "540 960", duration: {DUR:.2f} - 1.5, ease: "sine.inOut" }}, 1.5); }});
tl.fromTo("#leaf", {{ opacity: 0, scale: .82, clipPath: "inset(100% 0 0 0)" }}, {{ opacity: 1, scale: 1, clipPath: "inset(0% 0 0 0)", duration: .7, ease: "expo.out" }}, .25);
// the name writes itself on, left to right
tl.fromTo("#name", {{ clipPath: "inset(-10% 100% -10% 0)" }}, {{ clipPath: "inset(-10% 0% -10% 0)", duration: 1.15, ease: "power2.inOut" }}, .55);
tl.fromTo("#name", {{ y: 14 }}, {{ y: 0, duration: 1.3, ease: "power3.out" }}, .55);
tl.fromTo(["#rl", "#rr"], {{ scaleX: 0 }}, {{ scaleX: 1, duration: .55, ease: "power3.inOut" }}, 1.45);
tl.fromTo("#by", {{ opacity: 0, letterSpacing: ".3em" }}, {{ opacity: 1, letterSpacing: ".1em", duration: .7, ease: "power2.out" }}, 1.55);
[["#loc", 1.95], ["#beh", 2.15], ["#lrs", 2.45], ["#perf", 2.65], ["#dm", 3.05], ["#ph", 3.2]].forEach(([s, t]) =>
  tl.fromTo(s, {{ opacity: 0, y: 30, clipPath: "inset(100% -5% -30% -5%)" }}, {{ opacity: 1, y: 0, clipPath: "inset(-30% -5% -30% -5%)", duration: .65, ease: "expo.out" }}, t));
tl.fromTo("#pr2", {{ scaleX: 0 }}, {{ scaleX: 1, duration: .5, ease: "power3.inOut" }}, 2.9);
tl.fromTo("#card", {{ scale: 1 }}, {{ scale: 1.025, duration: {DUR:.2f}, ease: "none" }}, 0);
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;
</script></body></html>"""
open('videos/img0332/popups/Felicity_outro.html', 'w', encoding='utf-8').write(html)

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
p = json.loads(txt(call("get_project", {})))
if p["timeline"]["name"] != "Felix Reel IMG_0332":
    sys.exit("wrong timeline open")
outro = next(t for t in p["tracks"] if t["name"] == "Outro")
r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": "Felicity outro", "duration_seconds": round(DUR, 3), "place": False, "wait_seconds": 20})))
while r.get("status") not in ("done", "completed", "error", "failed"):
    r = json.loads(txt(call("get_job", {"job_id": r["job_id"], "wait_seconds": 15})))
print(r)
cmds = []
old = [c for c in outro["clips"] if c.get("name") == "Felicity outro"]
if old:
    full = json.loads(txt(call("get_clip", {"clip_ids": [c["id"] for c in old]})))["clips"]
    cmds.append({"command": "clip_delete", "input": {"ids": [c["id"] for c in full], "ripple": False}})
    cmds.append({"command": "asset_remove", "input": {"ids": [c["assetId"] for c in full]}})
cmds.append({"command": "clip_add", "input": {"id": f"felicity_outro_{len(old) + 1}", "trackId": outro["id"], "kind": "video", "start": plan["outro_at"], "duration": DUR_F,
                                             "assetId": r["asset_ids"][0], "inPoint": 0, "name": "Felicity outro", "mode": "free"}})
b = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "Felicity outro"})))
print(b["applied"], b["failed"], [x for x in b["results"] if not x.get("ok")][:2])
for s in (0.3, 1.0, 1.9, 3.0, 5.4):
    for x in call("get_frame", {"time_seconds": plan["outro_at"] / 30 + s, "width": 540})["content"]:
        if x["type"] == "image":
            open(f"{W}o_{s}.png", "wb").write(base64.b64decode(x["data"]))
