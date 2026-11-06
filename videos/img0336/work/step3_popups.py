"""Step 3: render the pop-ups inside Lumen (HyperFrames), from videos/img0332/work/step3_popups.py. Motion language: TEMPERATURE.
Frost that creeps over a word with crystals popping along it, mercury rising in a line-art thermometer, a knit stitch that sews
itself under a line, sun rays that draw on and turn, a sun rising over a horizon; odometer numbers land on the music beats.
HTML sources are saved in videos/img0336/popups/. Usage: step3_popups.py [id ...] (default: all). Writes work/popups.json."""
import base64, json, os, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0336/work/'
F = 'videos/dilse-popups/assets/fonts/'
b64 = lambda n: base64.b64encode(open(F + n, 'rb').read()).decode()
BEATS = json.load(open(W + 'beats.json'))['beat_seconds']
G = {g["id"]: g for g in json.load(open(W + 'plan.json', encoding='utf-8'))["gfx"]}


def snap(t, win=0.15):
    """Timeline second -> the nearest beat (1 frame early) when one is within win, else t."""
    b = min(BEATS, key=lambda x: abs(x - t))
    return b - 1 / 30 if abs(b - t) <= win else t


CSS = f"""
@font-face {{ font-family: LucidaFaxDI; src: url(data:font/ttf;base64,{b64('LucidaFax-DemiboldItalic.ttf')}); }}
@font-face {{ font-family: Spartan; src: url(data:font/ttf;base64,{b64('LeagueSpartan-ExtraBold.ttf')}); }}
@font-face {{ font-family: SpartanBlack; src: url(data:font/ttf;base64,{b64('LeagueSpartan-Black.ttf')}); }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.clip {{ position: absolute; inset: 0; visibility: hidden; }}
:root {{ --y: #ffd21f; --c: #fff4d6; --r: #ff3b47; --ice: #cdeeff; --k: #0b0b0b; }}
.en {{ font-family: LucidaFaxDI, serif; color: var(--y); -webkit-text-stroke: 8px var(--k); paint-order: stroke fill; text-shadow: 0 6px 22px rgba(0,0,0,.55); line-height: 1.1; }}
.caps {{ font-family: Spartan, sans-serif; color: var(--c); letter-spacing: .14em; text-transform: uppercase; -webkit-text-stroke: 6px var(--k); paint-order: stroke fill; text-shadow: 0 4px 16px rgba(0,0,0,.6); }}
.big {{ font-family: SpartanBlack, "Nirmala UI", "Segoe UI", sans-serif; color: var(--y); -webkit-text-stroke: 11px var(--k); paint-order: stroke fill; text-shadow: 0 8px 26px rgba(0,0,0,.6); line-height: 1; letter-spacing: -.02em; }}
.abs {{ position: absolute; }}
.odo {{ display: inline-flex; align-items: flex-start; line-height: 1.2; }}
.dg {{ display: inline-block; height: 1.2em; overflow: hidden; vertical-align: top; padding: 0 .1em; margin: 0 -.1em;
  -webkit-mask-image: linear-gradient(transparent, #000 13%, #000 87%, transparent); mask-image: linear-gradient(transparent, #000 13%, #000 87%, transparent); }}
.dg > span {{ display: block; }} .dg > span > b {{ display: block; height: 1.2em; line-height: 1.2em; font-weight: inherit; text-align: center; }}
svg.full {{ position: absolute; left: 0; top: 0; overflow: visible; }}
"""
JS = """
const NS = "http://www.w3.org/2000/svg", tl = gsap.timeline({ paused: true }), ease = "power3.out";
const el = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; };
const G = () => document.querySelector("#g");
// a line drawn on: black underlay + coloured stroke, both draw together
const line = (d, c = "#fff4d6", w = 6, g = G()) => [["#0b0b0b", w + 8], [c, w]].map(([s, sw]) => el("path", { d, fill: "none", stroke: s, "stroke-width": sw, "stroke-linecap": "round", "stroke-linejoin": "round", pathLength: 1, "stroke-dasharray": 1, "stroke-dashoffset": 1 }, g));
const draw = (p, t, d = .45, e = "power3.inOut") => tl.to(p, { attr: { "stroke-dashoffset": 0 }, duration: d, ease: e }, t);
const rect = (x, y, w, h) => `M${x} ${y} H${x + w} V${y + h} H${x} Z`;
const wipe = (s, t, d = .5) => tl.fromTo(s, { opacity: 1, clipPath: "inset(-30% 106% -30% -6%)" }, { clipPath: "inset(-30% -6% -30% -6%)", duration: d, ease: "expo.out" }, t);
const rise = (s, t, d = .5) => tl.fromTo(s, { opacity: 1, clipPath: "inset(100% -6% -30% -6%)", y: 40 }, { clipPath: "inset(-30% -6% -30% -6%)", y: 0, duration: d, ease: "expo.out" }, t);
// filled plot: a gold block that grows from its road edge
const fill = (x, y, w, h, t, c = "#ffd21f", o = 1, d = .32) => { const r = el("rect", { x, y, width: w, height: h, fill: c, "fill-opacity": o }, G()); tl.fromTo(r, { scaleY: 0, transformOrigin: "50% 100%" }, { scaleY: 1, duration: d, ease: "power4.out" }, t); return r; };
// odometer: each digit column rolls through 0-9 and lands on the target; lands at time `land`
function odo(sel, str, land, roll = .55, stagger = .07) {
  const host = document.querySelector(sel); host.classList.add("odo"); host.innerHTML = "";
  const cols = [];
  [...str].forEach((ch) => { const s = document.createElement("span");
    if (/[0-9]/.test(ch)) { s.className = "dg"; const strip = document.createElement("span"); const n = +ch;
      for (let k = 0; k <= 10 + n; k++) { const b = document.createElement("b"); b.textContent = k % 10; strip.appendChild(b); }
      s.appendChild(strip); cols.push([strip, 10 + n]); } else { s.textContent = ch; }
    host.appendChild(s);
    if (s.className === "dg") { const m = document.createElement("span"); m.textContent = ch; host.appendChild(m);
      const fz = parseFloat(getComputedStyle(host).fontSize);
      s.style.width = (m.getBoundingClientRect().width + .2 * fz) + "px"; host.removeChild(m); } });
  const fs = parseFloat(getComputedStyle(host).fontSize) * 1.2, last = cols.length - 1;
  cols.forEach(([strip, n], i) => tl.fromTo(strip, { y: 0 }, { y: -n * fs, duration: roll + (last - i) * stagger, ease: "power3.out" }, land - roll - (last - i) * stagger));
}
const pop = (s, t) => tl.fromTo(s, { scale: 1 }, { keyframes: [{ scale: 1.08, duration: .07, ease: "power2.out" }, { scale: 1, duration: .22, ease: "power2.inOut" }] }, t);
const out = (s, t) => tl.to(s, { opacity: 0, y: -16, duration: .18, ease: "power3.in", stagger: { each: .02, from: "end" } }, t);
const arrow = (x, y, ang, c = "#fff4d6", g = G()) => { const p = el("path", { d: "M-16 -11 L0 0 L-16 11", fill: "none", stroke: c, "stroke-width": 6, "stroke-linecap": "round", "stroke-linejoin": "round", transform: `translate(${x} ${y}) rotate(${ang})` }, g); return p; };
"""


def page(body, script, dur):
    return f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>{CSS}</style></head><body>
<div class="clip" data-start="0" data-duration="{dur:.3f}" data-track-index="0"><svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920"><g id="g"></g></svg>{body}</div>
<script>{JS}
{script}
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;</script></body></html>"""


def span(gid):
    g = G[gid]; s0 = g["start"] / 30; d = (g["end"] - g["start"]) / 30
    return d, (lambda t, w=0.15: round(snap(t, w) - s0, 3)), (lambda t: round(t - s0, 3))


FX = """
// ---- temperature language ----
// frost: an icy copy of the element creeps over it left to right; crystals pop along the front (x0..x1 at height y)
function frost(sel, t, x0, x1, y, d = .55, n = 7, text = null) {
  const src = document.querySelector(sel), ice = src.cloneNode(true);
  if (text !== null) ice.textContent = text;   // odometers: the clone shows the landed number, not the strip
  ice.id = src.id + "_ice"; ice.classList.add("iced"); ice.style.transform = "none"; ice.style.translate = "none"; ice.style.scale = "none"; ice.style.rotate = "none"; src.parentNode.appendChild(ice);
  tl.fromTo(ice, { opacity: 1, clipPath: "inset(-30% 104% -30% -4%)" }, { clipPath: "inset(-30% -4% -30% -4%)", duration: d, ease: "power2.inOut" }, t);
  for (let k = 0; k < n; k++) { const x = x0 + (x1 - x0) * (k + .5) / n, yy = y + ((k * 37) % 5 - 2) * 18, s = .6 + (k * 13 % 5) * .12;
    const c = flake(x, yy, 16 * s, "#ffffff", 3, false);
    tl.fromTo(c, { scale: 0, rotation: -40, svgOrigin: `${x} ${yy}`, opacity: 1 }, { scale: 1, rotation: 0, duration: .28, ease: "back.out(2)" }, t + d * (k + .5) / n);
    tl.to(c, { opacity: 0, scale: .4, duration: .3, ease: "power2.in" }, t + d * (k + .5) / n + .45); }
  return ice;
}
// thaw: the icy copy shrinks away to the right, uncovering the warm word underneath
function thaw(sel, t, d = .6) {
  const src = document.querySelector(sel), ice = src.cloneNode(true);
  ice.id = src.id + "_ice"; ice.classList.add("iced"); ice.style.transform = "none"; ice.style.translate = "none"; ice.style.scale = "none"; ice.style.rotate = "none"; src.parentNode.appendChild(ice);
  tl.fromTo(ice, { clipPath: "inset(-30% -4% -30% -4%)" }, { clipPath: "inset(-30% -4% -30% 104%)", duration: d, ease: "power2.inOut" }, t);
  return ice;
}
// six-armed snowflake (line art)
function flake(cx, cy, r, c = "#cdeeff", w = 5, drawn = true, g = G()) {
  let d = "";
  for (let a = 0; a < 3; a++) { const an = a * Math.PI / 3, dx = Math.cos(an) * r, dy = Math.sin(an) * r; d += `M${cx - dx} ${cy - dy} L${cx + dx} ${cy + dy} `; }
  for (let a = 0; a < 6; a++) { const an = a * Math.PI / 3, bx = cx + Math.cos(an) * r * .62, by = cy + Math.sin(an) * r * .62;
    for (const s of [-1, 1]) { const b = an + s * .7; d += `M${bx} ${by} L${bx + Math.cos(b) * r * .32} ${by + Math.sin(b) * r * .32} `; } }
  if (!drawn) return el("path", { d, fill: "none", stroke: c, "stroke-width": w, "stroke-linecap": "round" }, g);
  const grp = el("g", {}, g); line(d, c, w, grp); return grp;
}
// sun: disc + 8 rays that draw on; returned so it can be turned
function sun(cx, cy, r, t, g = G()) {
  const grp = el("g", {}, g);
  draw(line(`M${cx - r} ${cy} A${r} ${r} 0 1 1 ${cx + r} ${cy} A${r} ${r} 0 1 1 ${cx - r} ${cy}`, "#ffd21f", 7, grp), t, .45);
  for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4, x1 = cx + Math.cos(a) * (r + 16), y1 = cy + Math.sin(a) * (r + 16), x2 = cx + Math.cos(a) * (r + 40), y2 = cy + Math.sin(a) * (r + 40);
    draw(line(`M${x1} ${y1} L${x2} ${y2}`, "#ffd21f", 7, grp), t + .25 + k * .035, .22, "power2.out"); }
  return grp;
}
// knit stitch: a row of V loops that sews itself from left to right
function stitch(x0, x1, y, t, d = .6, c = "#ffd21f") {
  let p = `M${x0} ${y}`; for (let x = x0; x < x1; x += 34) p += ` L${x + 17} ${y + 20} L${x + 34} ${y}`;
  draw(line(p, c, 6), t, d, "power1.inOut");
}
"""
CSS2 = """.iced { color: var(--ice) !important; -webkit-text-stroke-color: #0b2a44 !important; text-shadow: 0 0 22px rgba(205,238,255,.85), 0 6px 22px rgba(0,0,0,.5) !important; }
.c { left: 0; width: 1080px; text-align: center; } .abs { white-space: nowrap; }"""


def page2(body, script, dur):
    return page(body, FX + script, dur).replace("</style>", CSS2 + "</style>", 1)


from PIL import ImageFont
_FN = {"big": "LeagueSpartan-Black.ttf", "caps": "LeagueSpartan-ExtraBold.ttf", "en": "LucidaFax-DemiboldItalic.ttf"}


def tw(text, kind, size):
    """Visible width (px) of a line in the pop-up classes: .big -0.02em, .caps uppercase +0.14em (minus the trailing gap)."""
    f = ImageFont.truetype(F + _FN[kind], size)
    if kind == "caps":
        return f.getlength(text.upper()) + .14 * size * (len(text) - 1)
    if kind == "big":
        return f.getlength(text) - .02 * size * (len(text) - 1)
    return f.getlength(text)


cx = lambda w: round((1080 - w) / 2)   # left edge that centres a block of width w


def p0():
    gid = "P0_Hyd"; d, B, T = span(gid)
    # text-behind was tried and dropped (the matte broke up in his grey hair against the wood), so the hook word sits in front
    w1 = tw("WINTER?", "big", 196); l1 = cx(w1)
    wh = tw("in Hyderabad", "caps", 54); gx = cx(60 + 22 + wh); fxc = gx + 30
    body = f"""<div class="abs big" id="wq" style="left:{l1}px;top:968px;font-size:196px;color:#fff4d6">WINTER?</div>
<div class="abs caps" id="h" style="left:{gx + 82}px;top:1182px;font-size:54px">in Hyderabad</div>"""
    s = f"""rise("#wq", {T(0.10)}, .4);
frost("#wq", {T(0.30)}, {l1 + 20}, {l1 + round(w1) - 20}, 1060, .5, 7);
const f = flake({fxc}, 1212, 30, "#cdeeff", 5);
draw(f.querySelectorAll("path"), {T(0.45)}, .45, "power2.out");
tl.fromTo(f, {{ rotation: -120, svgOrigin: "{fxc} 1212" }}, {{ rotation: 0, duration: .8, ease: "expo.out" }}, {T(0.45)});
wipe("#h", {T(0.55)});
tl.fromTo(["#wq", "#wq_ice"], {{ x: 0 }}, {{ keyframes: [{{ x: -7, duration: .04 }}, {{ x: 7, duration: .05 }}, {{ x: -4, duration: .05 }}, {{ x: 0, duration: .05 }}] }}, {T(0.85)});
out(["#wq", "#wq_ice", "#h", "#g"], {d - .16:.2f});"""
    return gid, page2(body, s, d), d


def p1():
    gid = "P1_Degrees"; d, B, T = span(gid)
    # row: thermometer (84 px) · 30 · 16° · 24 · or · 24 · 18°, centred as one block; DEGREES centred under the numbers
    wa, wo = tw("16°", "big", 172), tw("or", "caps", 44)
    gx = cx(84 + 30 + wa + 24 + wo + 24 + wa); TX = gx + 38
    la = gx + 114; lo = round(la + wa + 24); lb = round(lo + wo + 24); wd = tw("Degrees", "caps", 50)
    ld = round((la + lb + wa - wd) / 2)
    body = f"""<div class="abs big" id="a" style="left:{la}px;top:980px;font-size:172px;color:#fff4d6"><span id="n1"></span>°</div>
<div class="abs caps" id="or" style="left:{lo}px;top:1050px;font-size:44px">or</div>
<div class="abs big" id="b" style="left:{lb}px;top:980px;font-size:172px;color:#fff4d6"><span id="n2"></span>°</div>
<div class="abs caps" id="dg" style="left:{ld}px;top:1190px;font-size:50px;color:#ffd21f">Degrees</div>"""
    s = f"""gsap.set(["#a", "#b"], {{ opacity: 0 }});
// line-art thermometer, mercury rises with each number
const tx = {TX}, ty0 = 985, bot = 1250;
draw(line(`M${{tx - 18}} ${{bot - 26}} V${{ty0 + 18}} A18 18 0 0 1 ${{tx + 18}} ${{ty0 + 18}} V${{bot - 26}} A38 38 0 1 1 ${{tx - 18}} ${{bot - 26}} Z`, "#fff4d6", 6), 0, .5);
for (let k = 0; k < 5; k++) draw(line(`M${{tx + 30}} ${{ty0 + 40 + k * 40}} H${{tx + 46}}`, "#fff4d6", 4), .15 + k * .04, .15);
const bulb = el("circle", {{ cx: tx, cy: bot + 6, r: 26, fill: "#ff3b47" }}, G());
tl.fromTo(bulb, {{ scale: 0, svgOrigin: `${{tx}} ${{bot + 6}}` }}, {{ scale: 1, duration: .3, ease: "back.out(2)" }}, .3);
const merc = el("rect", {{ x: tx - 9, y: ty0 + 20, width: 18, height: bot - ty0 - 20, rx: 9, fill: "#ff3b47" }}, G());
tl.fromTo(merc, {{ scaleY: 0, svgOrigin: `${{tx}} ${{bot}}` }}, {{ scaleY: .5, duration: .5, ease: "power3.out" }}, {T(1.30)});
tl.to(merc, {{ scaleY: .62, duration: .4, ease: "power3.out" }}, {T(1.98)});
odo("#n1", "16", {T(1.60)}); tl.set("#a", {{ opacity: 1 }}, {T(1.60)} - .62); rise("#a", {T(1.60)} - .62, .45); pop("#a", {T(1.60)});
wipe("#or", {T(1.80)}, .3);
odo("#n2", "18", {T(2.08)}); tl.set("#b", {{ opacity: 1 }}, {T(2.08)} - .55); rise("#b", {T(2.08)} - .55, .4); pop("#b", {T(2.08)});
wipe("#dg", {T(2.22)});
// cool, not cold: frost creeps over the numbers on "weather"
[["#a", {T(2.70)}, {la + 10}, {round(la + wa - 10)}], ["#b", {T(2.85)}, {lb + 10}, {round(lb + wa - 10)}]].forEach(([sel, t, x0, x1]) => {{
  tl.to(sel, {{ color: "#cdeeff", textShadow: "0 0 22px rgba(205,238,255,.85), 0 6px 22px rgba(0,0,0,.5)", duration: .45, ease: "power2.inOut" }}, t);
  for (let k = 0; k < 4; k++) {{ const x = x0 + (x1 - x0) * (k + .5) / 4, yy = 1070 + ((k * 37) % 5 - 2) * 18, c = flake(x, yy, 12 + k % 3 * 3, "#ffffff", 3, false);
    tl.fromTo(c, {{ scale: 0, rotation: -40, svgOrigin: `${{x}} ${{yy}}`, opacity: 1 }}, {{ scale: 1, rotation: 0, duration: .28, ease: "back.out(2)" }}, t + .1 * k);
    tl.to(c, {{ opacity: 0, scale: .4, duration: .3, ease: "power2.in" }}, t + .1 * k + .45); }} }});
out(["#a", "#or", "#b", "#dg", "#g"], {d - .2:.2f});"""
    return gid, page2(body, s, d), d


def p2():
    gid = "P2_Sweater"; d, B, T = span(gid)
    # user 2026-11-03: no B-roll here, a sweater motion graphic instead. Line-art sweater on a hanger beside Abid's head:
    # it draws itself, knits up from the hem, gets a snowflake on the chest, swings, and bounces on "Wear one."
    wq, ww = tw("Want a sweater?", "en", 94), tw("Wear one.", "en", 116)
    body = f"""<div class="abs en" id="q" style="left:{cx(wq)}px;top:1060px;font-size:94px;color:#fff4d6">Want a sweater?</div>
<div class="abs en" id="w" style="left:{cx(ww)}px;top:1238px;font-size:116px">Wear one.</div>"""
    s = f"""const g = G();
const X0 = 70, Y0 = 600;   // sweater box (330 x 300) top-left in the frame
const sw = el("g", {{ transform: `translate(${{X0}} ${{Y0}})` }}, g);   // swings around the hanger hook
const OUT = "M115 20 Q165 54 215 20 L272 36 L326 188 L286 206 L250 112 L250 290 L80 290 L80 112 L44 206 L4 188 L58 36 Z";
// hanger
line("M165 -62 C 165 -84, 190 -84, 190 -66 C 190 -54, 175 -50, 165 -40 L165 -26 M165 -26 L70 22 M165 -26 L260 22", "#fff4d6", 6, sw)
  .forEach(p => draw(p, 0, .4, "power2.out"));
// knit fill, clipped to the sweater, rising from the hem
const cp = el("clipPath", {{ id: "swc" }}, g); el("path", {{ d: OUT }}, cp);
const knit = el("g", {{ "clip-path": "url(#swc)" }}, sw);
const fillr = el("rect", {{ x: 0, y: 0, width: 330, height: 300, fill: "#f2b632" }}, knit);
tl.fromTo(fillr, {{ scaleY: 0, svgOrigin: "165 300" }}, {{ scaleY: 1, duration: .55, ease: "power3.out" }}, {T(4.05)});
for (let r = 0; r < 9; r++) {{ const y = 270 - r * 30; let zp = `M0 ${{y}}`; for (let x = 0; x < 330; x += 22) zp += ` L${{x + 11}} ${{y + 12}} L${{x + 22}} ${{y}}`;
  const z = el("path", {{ d: zp, fill: "none", stroke: "#b5791a", "stroke-width": 4, "stroke-linejoin": "round", pathLength: 1, "stroke-dasharray": 1, "stroke-dashoffset": 1 }}, knit);
  draw(z, {T(4.12)} + r * .045, .35, "power1.out"); }}
// ribbing: hem band, cuffs, collar
const rib = el("g", {{ "clip-path": "url(#swc)" }}, sw);
[[80, 262, 170, 28], [4, 176, 46, 34], [284, 176, 46, 34]].forEach(([x, y, w, h]) => {{
  const rr = el("rect", {{ x, y, width: w, height: h, fill: "#d9961f" }}, rib);
  tl.fromTo(rr, {{ opacity: 0 }}, {{ opacity: 1, duration: .2 }}, {T(4.45)}); }});
for (let x = 86; x < 250; x += 12) {{ const l = el("path", {{ d: `M${{x}} 266 V286`, stroke: "#b5791a", "stroke-width": 3 }}, rib); tl.fromTo(l, {{ opacity: 0 }}, {{ opacity: 1, duration: .2 }}, {T(4.45)}); }}
// outline on top (black underlay + cream line), draws first
line(OUT, "#fff4d6", 6, sw).forEach(p => draw(p, .05, .6, "power2.inOut"));
const collar = line("M115 20 Q165 70 215 20", "#fff4d6", 5, sw); draw(collar, .4, .3);
// snowflake motif on the chest
const sf = flake(165, 165, 34, "#ffffff", 6, false, sw);
tl.fromTo(sf, {{ scale: 0, rotation: -90, svgOrigin: "165 165" }}, {{ scale: 1, rotation: 0, duration: .45, ease: "back.out(2.2)" }}, {T(4.41)});
// gentle swing on the hanger hook, then a happy bounce on "Wear one."
tl.fromTo(sw, {{ rotation: -6, svgOrigin: `${{X0 + 165}} ${{Y0 - 62}}` }}, {{ rotation: 5, duration: .9, ease: "sine.inOut", repeat: 3, yoyo: true }}, 0);
tl.fromTo(sw, {{ scale: 1 }}, {{ keyframes: [{{ scale: 1.12, duration: .09, ease: "power2.out" }}, {{ scale: .97, duration: .12 }}, {{ scale: 1, duration: .18, ease: "power2.inOut" }}], svgOrigin: `${{X0 + 165}} ${{Y0 + 150}}` }}, {T(5.38)});
for (let k = 0; k < 6; k++) {{ const a = k * Math.PI / 3, x = X0 + 165 + Math.cos(a) * 200, y = Y0 + 150 + Math.sin(a) * 175, c = flake(x, y, 14, "#ffd21f", 4, false);
  tl.fromTo(c, {{ scale: 0, svgOrigin: `${{x}} ${{y}}`, opacity: 1 }}, {{ scale: 1, duration: .25, ease: "back.out(2)" }}, {T(5.40)} + k * .03);
  tl.to(c, {{ opacity: 0, duration: .25 }}, {T(5.40)} + .4 + k * .03); }}
wipe("#q", {T(4.05)}, .55);
stitch({cx(wq)}, {cx(wq) + round(wq)}, 1196, {T(4.40)}, .7);
wipe("#w", {T(5.38)}, .45); pop("#w", {T(5.38)} + .4);
out(["#q", "#w", "#g"], {d - .18:.2f});"""
    return gid, page2(body, s, d), d


def p3():
    gid = "P3_NotWinter"; d, B, T = span(gid)
    wc, ww = tw("You can't call it", "caps", 50), tw("WINTER", "big", 196); lw = cx(ww)
    body = f"""<div class="abs caps" id="c" style="left:{cx(wc)}px;top:1000px;font-size:50px">You can't call it</div>
<div class="abs big" id="wi" style="left:{lw}px;top:1066px;font-size:196px;color:#fff4d6">WINTER</div>"""
    s = f"""wipe("#c", {T(6.00)}, .4);
rise("#wi", {T(6.10)}, .4);
frost("#wi", {T(6.18)}, {lw + 18}, {round(lw + ww - 18)}, 1170, .35, 6);
draw(line("M{lw - 16} 1172 L{round(lw + ww + 16)} 1148", "#ff3b47", 14), {T(6.56)}, .22, "power3.out");
tl.fromTo(["#wi", "#wi_ice"], {{ x: 0 }}, {{ keyframes: [{{ x: -10, duration: .04 }}, {{ x: 9, duration: .05 }}, {{ x: -5, duration: .05 }}, {{ x: 0, duration: .06 }}] }}, {T(6.60)});
out(["#c", "#wi", "#wi_ice", "#g"], {d - .17:.2f});"""
    return gid, page2(body, s, d), d


def p4():
    gid = "P4_TwoMonths"; d, B, T = span(gid)
    # row 1: sun (164 px incl. rays) · 14 · Pleasant weather; row 2: Just · 18 · 2 · 20 · MONTHS
    wp = tw("Pleasant weather", "en", 80); g1 = cx(164 + 14 + wp); SX = g1 + 82
    wj, w2, wm = tw("Just", "caps", 50), tw("2", "big", 220), tw("MONTHS", "big", 128)
    g2 = cx(wj + 18 + w2 + 20 + wm); l2 = round(g2 + wj + 18); lm = round(l2 + w2 + 20)
    body = f"""<div class="abs en" id="pl" style="left:{g1 + 178}px;top:712px;font-size:80px;color:#fff4d6">Pleasant weather</div>
<div class="abs caps" id="ju" style="left:{g2}px;top:874px;font-size:50px">Just</div>
<div class="abs big" id="two" style="left:{l2}px;top:812px;font-size:220px"><span id="n"></span></div>
<div class="abs big" id="mo" style="left:{lm}px;top:858px;font-size:128px;color:#fff4d6">MONTHS</div>"""
    s = f"""gsap.set(["#two", "#mo"], {{ opacity: 0 }});
const sg = sun({SX}, 760, 42, {T(7.30)});
tl.fromTo(sg, {{ rotation: 0 }}, {{ rotation: 60, svgOrigin: "{SX} 760", duration: {d:.2f}, ease: "none" }}, 0);
wipe("#pl", {T(7.66)}, .6);
wipe("#ju", {T(8.30)}, .35);
odo("#n", "2", {B(8.72)}); tl.set("#two", {{ opacity: 1 }}, {B(8.72)} - .6); rise("#two", {B(8.72)} - .6, .45); pop("#two", {B(8.72)});
tl.set("#mo", {{ opacity: 1 }}, {T(8.90)}); wipe("#mo", {T(8.90)}, .45);
out(["#pl", "#ju", "#two", "#mo", "#g"], {d - .2:.2f});"""
    return gid, page2(body, s, d), d


def p5():
    gid = "P5_Early"; d, B, T = span(gid)
    # row 1: horizon icon (240 px) · 12 · EARLY RISERS; then two centred lines
    we = tw("Early risers", "caps", 56); g1 = cx(240 + 12 + we)
    wf, wch = tw("will feel a little", "en", 84), tw("CHILL", "big", 170); lc = cx(wch)
    body = f"""<div class="abs caps" id="er" style="left:{g1 + 252}px;top:1040px;font-size:56px">Early risers</div>
<div class="abs en" id="wf" style="left:{cx(wf)}px;top:1136px;font-size:84px;color:#fff4d6">will feel a little</div>
<div class="abs big" id="ch" style="left:{lc}px;top:1236px;font-size:170px;color:#fff4d6">CHILL</div>"""
    s = f"""// a sun rising over a horizon line
const g = G();
const cp = el("clipPath", {{ id: "hz" }}, g); el("rect", {{ x: {g1 - 10}, y: 960, width: 260, height: 140 }}, cp);
const sg = el("g", {{ "clip-path": "url(#hz)" }}, g);
const s2 = sun({g1 + 120}, 1100, 34, {T(10.30)}, sg);
tl.fromTo(s2, {{ y: 70 }}, {{ y: 0, duration: 1.1, ease: "power2.out" }}, {T(10.30)});
draw(line("M{g1} 1100 H{g1 + 240}", "#fff4d6", 6), {T(10.20)}, .4);
wipe("#er", {T(10.40)});
wipe("#wf", {T(12.46)}, .5);
rise("#ch", {T(12.85)}, .4);
frost("#ch", {T(13.10)}, {lc + 14}, {round(lc + wch - 14)}, 1320, .5, 6);
tl.fromTo(["#ch", "#ch_ice"], {{ x: 0 }}, {{ keyframes: [{{ x: -6, duration: .04 }}, {{ x: 6, duration: .05 }}, {{ x: -4, duration: .05 }}, {{ x: 3, duration: .05 }}, {{ x: 0, duration: .05 }}] }}, {T(13.55)});
out(["#er", "#wf", "#ch", "#ch_ice", "#g"], {d - .2:.2f});"""
    return gid, page2(body, s, d), d


def p6():
    gid = "P6_Same"; d, B, T = span(gid)
    body = """<div class="abs caps c" id="hy" style="top:600px;font-size:50px">Hyderabad</div>
<div class="abs big c" id="sa" style="top:662px;font-size:230px">SAME</div>
<div class="abs en c" id="we" style="top:896px;font-size:100px;color:#fff4d6">weather</div>"""
    s = f"""wipe("#hy", {T(15.45)}, .4);
thaw("#sa", {T(16.05)}, .5);
rise(["#sa", "#sa_ice"], {B(15.62)} - .2, .4); pop(["#sa", "#sa_ice"], {B(15.62)} + .2);
wipe("#we", {T(15.92)}, .45);
out(["#hy", "#sa", "#sa_ice", "#we"], {d - .18:.2f});"""
    return gid, page2(body, s, d), d


if __name__ == "__main__":
    rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
    txt = lambda r: r["content"][0]["text"]
    want = sys.argv[1:] or list(G)
    done = json.load(open(W + 'popups.json')) if os.path.exists(W + 'popups.json') else {}
    os.makedirs('videos/img0336/popups', exist_ok=True)
    for fn in (p0, p1, p2, p3, p4, p5, p6):
        gid, html, dur = fn()
        if gid not in want:
            continue
        open(f'videos/img0336/popups/{gid}.html', 'w', encoding='utf-8').write(html)
        r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": gid, "duration_seconds": round(dur, 3), "place": False, "wait_seconds": 15})))
        t0 = time.time()
        while str(r.get("status")) not in ("done", "completed", "error", "failed") and time.time() - t0 < 400:
            j = r.get("id") or r.get("job_id") or r.get("job", {}).get("id")
            r = json.loads(txt(call("get_job", {"job_id": j, "wait_seconds": 15})))
        print(gid, str(r)[:240], flush=True)
        if r.get("asset_ids"):
            done[gid] = r["asset_ids"][0]
            json.dump(done, open(W + 'popups.json', 'w'), indent=1)
