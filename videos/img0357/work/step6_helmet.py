"""Helmet motion graphic on Abid's head for "isake baavajood bhi log helmet nahi pehente" (src 16.24-19.12, timeline 332-419).
User (2026-11-04): no B-roll here, animate a realistic helmet on Abid with motion graphics, footage untouched.
Open-face helmet, front view, drawn in SVG with gradients (glossy black shell, gold Felix stripe, smoked flip-up visor with
reflection, padded rim + inner shadow, cheek pads, chin strap). Per-frame head track from helmet_track.json (u2net matte).
It drops in and lands on his head, rides along with him, then is yanked off and spins away on "nahi pehente".
The clip gets the footage clip's transform + keyframes so the punch-in matches. Writes videos/img0357/popups/Helmet/index.html.
Usage: step6_helmet.py [--render]"""
import json, os, sys, time
sys.path.insert(0, 'scripts')

W = 'videos/img0357/work/'
TR = json.load(open(W + 'helmet_track.json'))
F0 = 487                 # first source frame of the span (timeline frame 332)
N = len(TR)
LAND, OFF = 16.95, 18.40  # source seconds: lands on the head / gets yanked off
loc = lambda s: round(s - F0 / 30, 3)

frames = []
for t in TR:
    s = t["w"] / 200
    frames.append(f'tl.set(trk, {{ attr: {{ transform: "translate({t["cx"]:.1f} {t["top"]:.1f}) rotate({t["roll"] * .35:.2f}) scale({s:.4f})" }} }}, {(t["frame"] - F0) / 30:.4f});')

SVG = """
<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;left:0;top:0;overflow:visible">
<defs>
 <radialGradient id="shell" cx="35%" cy="22%" r="85%"><stop offset="0" stop-color="#8a8f99"/><stop offset=".18" stop-color="#3a3d44"/><stop offset=".55" stop-color="#121317"/><stop offset="1" stop-color="#030304"/></radialGradient>
 <linearGradient id="rim" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c2d31"/><stop offset="1" stop-color="#121214"/></linearGradient>
 <linearGradient id="gold" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#8a6420"/><stop offset=".45" stop-color="#f3d27a"/><stop offset=".6" stop-color="#e3b04b"/><stop offset="1" stop-color="#7a5418"/></linearGradient>
 <linearGradient id="visor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b4a5c" stop-opacity=".92"/><stop offset=".6" stop-color="#1a222c" stop-opacity=".88"/><stop offset="1" stop-color="#0c1016" stop-opacity=".9"/></linearGradient>
 <linearGradient id="refl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".75"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>
 <filter id="soft2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>
 <filter id="drop" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="12" stdDeviation="14" flood-color="#000" flood-opacity=".5"/></filter>
 <clipPath id="shellclip"><path id="shellpath" d="M-108 205 L-124 120 C-132 0 -78 -40 0 -40 C78 -40 132 0 124 120 L108 205 Q100 214 92 206 L96 120 C94 62 50 40 0 40 C-50 40 -94 62 -96 120 L-92 206 Q-100 214 -108 205 Z"/></clipPath>
</defs>
<g id="fly"><g id="trk"><g id="hel" filter="url(#drop)">
 <!-- shadow the helmet casts on the face, just inside the opening -->
 <path d="M-96 120 C-94 62 -50 40 0 40 C50 40 94 62 96 120 L92 200" fill="none" stroke="#000" stroke-opacity=".5" stroke-width="22" filter="url(#soft2)" transform="translate(0 10)"/>
 <!-- shell -->
 <path d="M-108 205 L-124 120 C-132 0 -78 -40 0 -40 C78 -40 132 0 124 120 L108 205 Q100 214 92 206 L96 120 C94 62 50 40 0 40 C-50 40 -94 62 -96 120 L-92 206 Q-100 214 -108 205 Z" fill="url(#shell)" stroke="#000" stroke-width="3"/>
 <g clip-path="url(#shellclip)">
  <!-- gold centre stripe, narrowing towards the brow -->
  <path d="M-15 -60 L15 -60 L10 44 L-10 44 Z" fill="url(#gold)"/>
  <path d="M-30 -60 L-24 -60 L-17 46 L-21 46 Z M30 -60 L24 -60 L17 46 L21 46 Z" fill="#e3b04b" opacity=".85"/>
  <!-- glossy highlight + rim light -->
  <ellipse cx="-62" cy="6" rx="34" ry="14" transform="rotate(-38 -62 6)" fill="#ffe8c4" opacity=".6" filter="url(#soft)"/>
  <ellipse cx="-84" cy="40" rx="8" ry="40" transform="rotate(-12 -84 40)" fill="#fff" opacity=".18" filter="url(#soft)"/>
  <path d="M114 40 C126 90 126 150 110 200" fill="none" stroke="#9aa6b8" stroke-opacity=".35" stroke-width="6" filter="url(#soft)"/>
  <!-- lower edge rubber trim -->
  <path d="M-124 120 L-108 205 L-92 206 M124 120 L108 205 L92 206" fill="none" stroke="#2a2a2e" stroke-width="10"/>
 </g>
 <!-- padded rim around the face opening -->
 <path d="M-92 206 L-96 120 C-94 62 -50 40 0 40 C50 40 94 62 96 120 L92 206" fill="none" stroke="url(#rim)" stroke-width="16" stroke-linejoin="round"/>
 <path d="M-92 206 L-96 120 C-94 62 -50 40 0 40 C50 40 94 62 96 120 L92 206" fill="none" stroke="#55575d" stroke-width="2.5" transform="translate(0 -7)"/>
 <!-- vents -->
 <path d="M-58 -26 l-14 10 M58 -26 l14 10 M-40 -34 l-10 10 M40 -34 l10 10" stroke="#000" stroke-width="5" stroke-linecap="round" opacity=".8"/>
 <!-- flip-up smoked visor resting on the brow -->
 <g id="vis">
  <path d="M-122 70 C-116 -8 -62 -26 0 -26 C62 -26 116 -8 122 70 L104 74 C96 22 54 6 0 6 C-54 6 -96 22 -104 74 Z" fill="url(#visor)" stroke="#000" stroke-width="3"/>
  <path d="M-96 18 C-60 -8 -20 -16 30 -14" fill="none" stroke="url(#refl)" stroke-width="7" stroke-linecap="round"/>
  <path d="M10 -6 C50 -6 86 4 108 24" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width="4" stroke-linecap="round"/>
  <circle cx="-115" cy="72" r="5.5" fill="#26272b" stroke="#6d717a" stroke-width="2"/><circle cx="115" cy="72" r="5.5" fill="#26272b" stroke="#6d717a" stroke-width="2"/>
 </g>
 <!-- chin strap (draws on after landing) -->
 <path id="strap" d="M-94 200 C-80 260 -30 280 0 280 C30 280 80 260 94 200" fill="none" stroke="#141416" stroke-width="7" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
 <path id="strap2" d="M-94 200 C-80 260 -30 280 0 280 C30 280 80 260 94 200" fill="none" stroke="#5a5c62" stroke-width="2.5" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="translate(0 -3)"/>
 <rect id="buckle" x="-14" y="274" width="28" height="12" rx="3" fill="#9aa0aa" stroke="#000" stroke-width="2" opacity="0"/>
</g></g></g>
</svg>"""


def html():
    dur = N / 30
    return f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>* {{ margin: 0; padding: 0; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }} .clip {{ position: absolute; inset: 0; visibility: hidden; }}</style></head><body>
<div class="clip" data-start="0" data-duration="{dur:.4f}" data-track-index="0">{SVG}</div>
<script>
const tl = gsap.timeline({{ paused: true }}), trk = document.getElementById("trk");
{"".join(frames)}
// drop in from above with a slight wobble, land with a squash on the head
tl.fromTo("#fly", {{ y: -900, rotation: -18, svgOrigin: "600 820" }}, {{ y: 0, rotation: 0, duration: {loc(LAND):.3f}, ease: "power2.in" }}, 0);
tl.fromTo("#hel", {{ scaleY: 1, scaleX: 1, svgOrigin: "0 120" }}, {{ keyframes: [{{ scaleY: .93, scaleX: 1.04, duration: .06, ease: "power2.out" }}, {{ scaleY: 1.02, scaleX: .99, duration: .09 }}, {{ scaleY: 1, scaleX: 1, duration: .12, ease: "power2.inOut" }}] }}, {loc(LAND):.3f});
tl.fromTo("#vis", {{ rotation: -14, svgOrigin: "0 80" }}, {{ rotation: 0, duration: .35, ease: "back.out(3)" }}, {loc(LAND):.3f});
tl.to(["#strap", "#strap2"], {{ attr: {{ "stroke-dashoffset": 0 }}, duration: .3, ease: "power2.out" }}, {loc(LAND) + .12:.3f});
tl.to("#buckle", {{ opacity: 1, duration: .08 }}, {loc(LAND) + .38:.3f});
// "nahi pehente": strap pops, helmet is yanked off and spins away
tl.to(["#strap", "#strap2", "#buckle"], {{ opacity: 0, duration: .06 }}, {loc(OFF):.3f});
tl.to("#fly", {{ keyframes: [{{ y: 26, duration: .07, ease: "power2.out" }}, {{ y: -1100, x: 420, rotation: 48, duration: .48, ease: "power3.in" }}], svgOrigin: "600 820" }}, {loc(OFF):.3f});
tl.set({{}}, {{}}, {dur:.4f});
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;</script></body></html>"""


if __name__ == "__main__":
    h = html()
    os.makedirs('videos/img0357/popups/Helmet', exist_ok=True)
    open('videos/img0357/popups/Helmet/index.html', 'w', encoding='utf-8').write(h)
    print("helmet", N, "frames", len(h) // 1024, "KB; lands", loc(LAND), "off", loc(OFF))
    if "--render" in sys.argv:
        from lumen_call import call, rpc
        rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
        txt = lambda r: r["content"][0]["text"]
        r = json.loads(txt(call("render_hyperframes_html", {"html": h, "name": "Helmet", "duration_seconds": round(N / 30, 4), "place": False, "wait_seconds": 15})))
        while str(r.get("status")) not in ("done", "completed", "error", "failed"):
            r = json.loads(txt(call("get_job", {"job_id": r.get("job_id") or r.get("id"), "wait_seconds": 15})))
        print(str(r)[:200])
        if r.get("asset_ids"):
            d = json.load(open(W + 'popups.json')); d["Helmet"] = r["asset_ids"][0]; json.dump(d, open(W + 'popups.json', 'w'), indent=1)
