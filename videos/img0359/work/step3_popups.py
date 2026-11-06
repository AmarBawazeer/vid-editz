"""Step 3: render the pop-ups inside Lumen (HyperFrames), from videos/img0336/work/step3_popups.py. Motion language: PAPER COLLAGE.
Cream paper cut-outs with a white scissor edge, halftone dots and a hard offset shadow (hourglass, arrow, speech bubbles, medal,
location pin, numbered discs, mountain + flag), masking-tape strips, red marker scribbles that boil, Permanent Marker for the two
quoted "points". Everything is slapped on at full size on stepped time (12 fps) with a 2-frame squash, never eased in; the whole
graphic shifts by hand every 4 frames; exits are a stepped tear. House type stays (Lucida Fax DI yellow, League Spartan caps/black).
HTML sources are saved in videos/img0359/popups/. Usage: step3_popups.py [id ...] (default: all). Writes work/popups.json."""
import base64, json, os, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc
from PIL import ImageFont

W = 'videos/img0359/work/'
F = 'videos/dilse-popups/assets/fonts/'
MK = 'assets/fonts/permanent-marker/PermanentMarker-Regular.ttf'
b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
BEATS = json.load(open(W + 'beats.json'))['beat_seconds']
G = {g["id"]: g for g in json.load(open(W + 'plan.json', encoding='utf-8'))["gfx"]}


def snap(t, win=0.12):
    """Timeline second -> the nearest beat (1 frame early) when one is within win, else t."""
    b = min(BEATS, key=lambda x: abs(x - t))
    return b - 1 / 30 if abs(b - t) <= win else t


CSS = f"""
@font-face {{ font-family: LucidaFaxDI; src: url(data:font/ttf;base64,{b64(F + 'LucidaFax-DemiboldItalic.ttf')}); }}
@font-face {{ font-family: Spartan; src: url(data:font/ttf;base64,{b64(F + 'LeagueSpartan-ExtraBold.ttf')}); }}
@font-face {{ font-family: SpartanBlack; src: url(data:font/ttf;base64,{b64(F + 'LeagueSpartan-Black.ttf')}); }}
@font-face {{ font-family: Marker; src: url(data:font/ttf;base64,{b64(MK)}); }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.clip {{ position: absolute; inset: 0; visibility: hidden; }}
#root {{ position: absolute; inset: 0; }}
:root {{ --y: #ffd21f; --c: #fff4d6; --r: #e8442e; --k: #0b0b0b; }}
.en {{ font-family: LucidaFaxDI, serif; color: var(--y); -webkit-text-stroke: 8px var(--k); paint-order: stroke fill; text-shadow: 5px 6px 0 rgba(0,0,0,.35); line-height: 1.1; }}
.caps {{ font-family: Spartan, sans-serif; color: var(--c); letter-spacing: .14em; text-transform: uppercase; -webkit-text-stroke: 6px var(--k); paint-order: stroke fill; text-shadow: 4px 5px 0 rgba(0,0,0,.35); }}
.big {{ font-family: SpartanBlack, sans-serif; color: var(--y); -webkit-text-stroke: 11px var(--k); paint-order: stroke fill; text-shadow: 7px 8px 0 rgba(0,0,0,.35); line-height: 1; letter-spacing: -.02em; }}
.mk {{ font-family: Marker, cursive; color: var(--c); -webkit-text-stroke: 7px var(--k); paint-order: stroke fill; text-shadow: 5px 6px 0 rgba(0,0,0,.35); line-height: 1.05; }}
.abs {{ position: absolute; white-space: nowrap; }}
.w {{ display: inline-block; }}
svg.full {{ position: absolute; left: 0; top: 0; overflow: visible; }}
"""

JS = r"""
const NS = "http://www.w3.org/2000/svg", tl = gsap.timeline({ paused: true });
const el = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; };
const G = () => document.querySelector("#g"), SC = () => document.querySelector("#sc");
let seed = SEED; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, jit = (a) => (rnd() * 2 - 1) * a;
const F = 1 / 30;
// stepped wipe, like writing on in chunks at 12 fps
const wr = (s, t, d = .4) => tl.fromTo(s, { opacity: 1, clipPath: "inset(-40% 104% -40% -4%)" }, { clipPath: "inset(-40% -4% -40% -4%)", duration: d, ease: `steps(${Math.max(2, Math.round(d * 12))})` }, t);
// slapped on: full size at once, then a 2-frame squash; a hand-placed tilt
function slap(s, t, rot = null, big = 1.14) {
  const r = rot === null ? jit(3) : rot;
  tl.set(s, { opacity: 1, scale: big, rotation: r, transformOrigin: "50% 50%" }, t);
  tl.set(s, { scaleX: 1.06, scaleY: .9 }, t + F);
  tl.set(s, { scale: 1 }, t + 3 * F);
}
const hide = (s) => gsap.set(s, { opacity: 0 });
// paper cut-out: hard shadow, white scissor edge, paper fill, halftone; returns the group (ink goes on top via ink())
function paper(d, fill = "#f4ead5", p = G()) {
  const g = el("g", {}, p);
  el("path", { d, fill: "rgba(0,0,0,.35)", transform: "translate(7 8)", stroke: "rgba(0,0,0,.35)", "stroke-width": 12, "stroke-linejoin": "round" }, g);
  el("path", { d, fill: "#ffffff", stroke: "#ffffff", "stroke-width": 12, "stroke-linejoin": "round" }, g);
  el("path", { d, fill }, g);
  el("path", { d, fill: "url(#ht)" }, g);
  return g;
}
const ink = (d, g, w = 6, c = "#0b0b0b", fill = "none") => el("path", { d, fill, stroke: c, "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round" }, g);
// masking tape strip centred at x,y
function tape(x, y, w = 130, rot = -14, p = G()) {
  const h = 38;
  const g = el("g", { transform: `translate(${x} ${y}) rotate(${rot})` }, p);
  const i = el("g", {}, g);
  el("path", { d: `M${-w / 2} ${-h / 2} H${w / 2} L${w / 2 + 6} ${-h / 4} L${w / 2} 0 L${w / 2 + 6} ${h / 4} L${w / 2} ${h / 2} H${-w / 2} L${-w / 2 - 6} ${h / 4} L${-w / 2} 0 L${-w / 2 - 6} ${-h / 4} Z`,
    fill: "#efe4c4", "fill-opacity": .9, stroke: "rgba(0,0,0,.18)", "stroke-width": 2 }, i);
  el("path", { d: `M${-w / 2 + 8} ${-h / 2 + 9} H${w / 2 - 8}`, stroke: "rgba(255,255,255,.55)", "stroke-width": 4 }, i);
  return i;
}
// red marker scribble that draws on (stepped) and boils
function scrib(d, t, dur = .3, c = "#e8442e", w = 10) {
  const p = el("path", { d, fill: "none", stroke: c, "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round", pathLength: 1, "stroke-dasharray": 1, "stroke-dashoffset": 1 }, SC());
  tl.to(p, { attr: { "stroke-dashoffset": 0 }, duration: dur, ease: `steps(${Math.max(2, Math.round(dur * 15))})` }, t);
  return p;
}
// hand-drawn ellipse around a box (two loops, slightly off)
const loop = (x, y, w, h) => `M${x + w * .55} ${y - 6} C${x + w * 1.08} ${y - 4}, ${x + w * 1.06} ${y + h + 8}, ${x + w * .5} ${y + h + 6} C${x - w * .08} ${y + h + 4}, ${x - w * .06} ${y - 10}, ${x + w * .5} ${y - 2} C${x + w * .8} ${y}, ${x + w * .92} ${y + 6}, ${x + w * .96} ${y + 14}`;
const under = (x0, x1, y) => { let q = `M${x0} ${y}`; const n = 4, s = (x1 - x0) / n; for (let k = 1; k <= n; k++) q += ` Q${x0 + s * (k - .5)} ${y + (k % 2 ? 9 : -7)} ${x0 + s * k} ${y + (k % 2 ? -2 : 3)}`; return q; };
const tick = (x, y, s = 1) => `M${x} ${y} L${x + 26 * s} ${y + 30 * s} L${x + 80 * s} ${y - 44 * s}`;
const burst = (cx, cy, r0, r1, n = 8) => { let q = ""; for (let k = 0; k < n; k++) { const a = k / n * Math.PI * 2 + .2; q += `M${cx + Math.cos(a) * r0} ${cy + Math.sin(a) * r0} L${cx + Math.cos(a) * r1} ${cy + Math.sin(a) * r1} `; } return q; };
// numbered red paper disc
function disc(x, y, n, r = 46) {
  const g = paper(`M${x - r} ${y} A${r} ${r} 0 1 1 ${x + r} ${y} A${r} ${r} 0 1 1 ${x - r} ${y} Z`, "#e8442e");
  const t = el("text", { x, y: y + r * .38, "text-anchor": "middle", "font-family": "Marker", "font-size": r * 1.25, fill: "#fff4d6" }, g); t.textContent = n;
  return g;
}
// red push pin seen from the front
function pin(x, y, p = G()) {
  const g = el("g", {}, p);
  el("ellipse", { cx: x + 5, cy: y + 6, rx: 22, ry: 22, fill: "rgba(0,0,0,.35)" }, g);
  el("circle", { cx: x, cy: y, r: 22, fill: "#e8442e", stroke: "#0b0b0b", "stroke-width": 5 }, g);
  el("circle", { cx: x - 7, cy: y - 7, r: 6, fill: "rgba(255,255,255,.7)" }, g);
  return g;
}
// 12 fps life: the scribbles boil (stepped turbulence seed), the whole graphic shifts by hand every 4 frames
function life(dur) {
  for (let f = 0, k = 0; f < dur * 30; f += 2, k++) tl.set("#turb", { attr: { seed: k % 4 + 1 } }, f * F);
  if (typeof NOJIT === "undefined") for (let f = 0; f < dur * 30; f += 4) tl.set("#root", { x: jit(1.6), y: jit(1.6), rotation: jit(.25) }, f * F);
}
// stepped tear-off exit of the whole graphic
const tear = (t) => tl.to("#root", { opacity: 0, clipPath: "inset(0% 0% 0% 100%)", duration: .16, ease: "steps(3)" }, t);
"""


def page(body, script, dur, seed):
    return f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>{CSS}</style></head><body>
<div class="clip" data-start="0" data-duration="{dur:.3f}" data-track-index="0"><div id="root">
<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>
<pattern id="ht" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="5" cy="5" r="1.7" fill="#000" opacity=".16"/></pattern>
<filter id="boil" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence id="turb" type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed="1"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
</defs><g id="g"></g><g id="sc" filter="url(#boil)"></g></svg>{body}</div></div>
<script>const SEED = {seed};
{JS}
{script}
life({dur:.3f});
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;</script></body></html>"""


_FN = {"big": F + "LeagueSpartan-Black.ttf", "caps": F + "LeagueSpartan-ExtraBold.ttf", "en": F + "LucidaFax-DemiboldItalic.ttf", "mk": MK}


def tw(text, kind, size):
    """Visible width (px) of a line: .big -0.02em, .caps uppercase +0.14em (minus the trailing gap)."""
    f = ImageFont.truetype(_FN[kind], size)
    if kind == "caps":
        return f.getlength(text.upper()) + .14 * size * (len(text) - 1)
    if kind == "big":
        return f.getlength(text) - .02 * size * (len(text) - 1)
    return f.getlength(text)


cx = lambda w: round((1080 - w) / 2)


def span(gid):
    g = G[gid]; s0 = g["start"] / 30; d = (g["end"] - g["start"]) / 30
    return d, (lambda t, w=0.12: round(snap(t, w) - s0, 3)), (lambda t: round(max(0, t - s0), 3))


def words(parts, top):
    """parts: [(id, text, kind, size, extra_css)] on one centred line; returns html + list of (id, left, width)."""
    gap = 26
    ws = [tw(t, k, s) for _, t, k, s, _ in parts]
    x = cx(sum(ws) + gap * (len(parts) - 1)); html, pos = "", []
    for (i, t, k, s, css), w in zip(parts, ws):
        html += f'<div class="abs {k}" id="{i}" style="left:{round(x)}px;top:{top}px;font-size:{s}px;{css}">{t}</div>\n'
        pos.append((i, round(x), round(w))); x += w + gap
    return html, pos


def p0():
    gid = "P0_Time"; d, B, T = span(gid)
    # TIME slaps on with the first word; a paper hourglass flips and drains beside his head (he stands at the FELIX wall)
    wt = tw("TIME", "big", 240); l = "is short for everyone"; wl = tw(l, "en", 76); xl = cx(wl); xs = xl + tw("is ", "en", 76); ws = tw("short", "en", 76)
    body = f"""<div class="abs big" id="ti" style="left:{cx(wt)}px;top:1010px;font-size:240px;color:#fff4d6">TIME</div>
<div class="abs en" id="l" style="left:{xl}px;top:1262px;font-size:76px">{l}</div>"""
    s = f"""hide(["#ti", "#l"]);
const hgo = el("g", {{ transform: "translate(96 600)" }}, G()), hg = el("g", {{}}, hgo);
const hgb = paper("M0 0 H170 V24 H150 C150 92, 100 104, 98 126 C100 148, 150 160, 150 228 H170 V252 H0 V228 H20 C20 160, 70 148, 72 126 C70 104, 20 92, 20 24 H0 Z", "#f4ead5", hg);
const cp = el("clipPath", {{ id: "glass" }}, hg); el("path", {{ d: "M28 26 C28 92, 76 104, 78 126 C76 148, 28 160, 28 226 H142 C142 160, 94 148, 92 126 C94 104, 142 92, 142 26 Z" }}, cp);
const sand = el("g", {{ "clip-path": "url(#glass)" }}, hg);
const sandT = el("rect", {{ x: 0, y: 40, width: 170, height: 86, fill: "#e8b04b" }}, sand);
const bot = el("rect", {{ x: 0, y: 150, width: 170, height: 80, fill: "#e8b04b" }}, sand);
const stream = el("rect", {{ x: 82, y: 120, width: 6, height: 106, fill: "#e8b04b" }}, sand);
ink("M28 26 C28 92, 76 104, 78 126 C76 148, 28 160, 28 226 M142 26 C142 92, 94 104, 92 126 C94 148, 142 160, 142 226", hg, 5);
ink("M0 0 H170 V24 H0 Z M0 228 H170 V252 H0 Z", hg, 5);
hide(hg); slap(hg, {T(0.07)}, -8);
tl.fromTo(hg, {{ rotation: 172, transformOrigin: "50% 50%" }}, {{ rotation: -8, transformOrigin: "50% 50%", duration: .25, ease: "steps(3)" }}, {T(0.07)});
tl.fromTo(sandT, {{ attr: {{ y: 40 }} }}, {{ attr: {{ y: 126 }}, duration: {d - .3:.2f}, ease: "steps({round((d - .3) * 12)})" }}, {T(0.30)});
tl.fromTo(bot, {{ attr: {{ y: 228 }} }}, {{ attr: {{ y: 160 }}, duration: {d - .3:.2f}, ease: "steps({round((d - .3) * 12)})" }}, {T(0.30)});
tl.fromTo(stream, {{ opacity: 0 }}, {{ opacity: 1, duration: .01 }}, {T(0.32)});
const tp = tape(85, -8, 120, 10, hg); hide(tp); slap(tp, {T(0.20)}, 10);
slap("#ti", {T(0.10)}, -3, 1.25);
const t1 = tape({cx(wt) - 10}, 1040, 120, -28); hide(t1); slap(t1, {T(0.22)}, -28);
const t2 = tape({cx(wt) + round(wt) + 10}, 1210, 120, -28); hide(t2); slap(t2, {T(0.26)}, -28);
wr("#l", {T(0.43)}, .5);
scrib(under({xs}, {xs + round(ws)}, 1362), {T(1.00)}, .2);
tear({d - .17:.2f});"""
    return gid, page(body, s, d, 11), d


def p1():
    gid = "P1_JustDo"; d, B, T = span(gid)
    h1, pos = words([("n1", "No", "caps", 62, ""), ("n2", "matter", "caps", 62, ""), ("n3", "what", "caps", 62, "")], 1010)
    wj, wd = tw("JUST", "big", 196), tw("DO IT.", "big", 196)
    _, lw, ww = pos[2]
    body = h1 + f"""<div class="abs big" id="ju" style="left:{cx(wj)}px;top:1094px;font-size:196px">JUST</div>
<div class="abs big" id="di" style="left:{cx(wd)}px;top:1278px;font-size:196px;color:#fff4d6"><span class="w" id="do">DO</span> <span class="w" id="it">IT.</span></div>"""
    s = f"""hide(["#n1", "#n2", "#n3", "#ju", "#do", "#it"]);
slap("#n1", {T(2.03)}, -2); slap("#n2", {T(2.20)}, 2); slap("#n3", {T(2.47)}, -3);
scrib(loop({lw - 18}, 1002, {ww + 36}, 88), {T(2.55)}, .28);
slap("#ju", {B(2.80)}, -4, 1.3);
// speed lines + tape on JUST
const sl = el("g", {{}}, SC()); [[0, 1124], [24, 1190], [6, 1256]].forEach(([dx, y]) => ink(`M${{{cx(wj) - 40} - dx}} ${{y}} H${{{cx(wj) - 150} - dx}}`, sl, 9, "#fff4d6"));
hide(sl); slap(sl, {B(2.80)} + .03, 0, 1);
const ta = tape({cx(wj) + 20}, 1106, 130, -24); hide(ta); slap(ta, {B(2.80)} + .1, -24);
const tb = tape({cx(wj) + round(wj) - 10}, 1280, 130, -24); hide(tb); slap(tb, {B(2.80)} + .13, -24);
slap("#do", {T(3.27)}, 3, 1.3); slap("#it", {T(3.42)}, -3, 1.3);
tear({d - .17:.2f});"""
    return gid, page(body, s, d, 12), d


def p2():
    gid = "P2_Something"; d, B, T = span(gid)
    w1 = tw("Do something,", "en", 88); w2 = tw("something", "en", 70); w3 = tw("HAPPENS.", "big", 150)
    body = f"""<div class="abs en" id="a" style="left:{cx(w1)}px;top:1000px;font-size:88px">Do something,</div>
<div class="abs en" id="b" style="left:{cx(w2)}px;top:1196px;font-size:70px;color:#fff4d6">something</div>
<div class="abs big" id="c" style="left:{cx(w3)}px;top:1282px;font-size:150px">HAPPENS.</div>"""
    s = f"""hide(["#b", "#c"]);
wr("#a", {T(3.82)}, .35);
const ar = paper("M516 1108 H558 V1150 H584 L537 1196 L490 1150 H516 Z", "#e8442e"); hide(ar); slap(ar, {T(4.30)}, 6);
wr("#b", {T(4.47)}, .25);
slap("#c", {B(4.67)}, -3, 1.3);
scrib(burst({cx(w3) + round(w3) + 30}, 1300, 30, 70, 7), {B(4.67)} + .05, .2);
scrib(burst({cx(w3) - 30}, 1420, 30, 66, 7), {B(4.67)} + .1, .2);
tear({d - .17:.2f});"""
    return gid, page(body, s, d, 13), d


def p3():
    gid = "P3_Talk"; d, B, T = span(gid)
    wp = tw("People will", "caps", 66); wt = tw("TALK", "big", 250)
    body = f"""<div class="abs caps" id="pw" style="left:{cx(wp)}px;top:1000px;font-size:66px">People will</div>
<div class="abs big" id="tk" style="left:{cx(wt)}px;top:1076px;font-size:250px">TALK</div>"""
    s = f"""hide(["#pw", "#tk"]);
slap("#pw", {T(5.23)}, -2); slap("#tk", {B(5.53)}, 3, 1.3);
// paper speech bubbles slapped on one after another, marker inside
function bubble(x, y, w, h, tailx, txt, t, rot) {{
  const g = paper(`M${{x}} ${{y + 30}} Q${{x}} ${{y}} ${{x + 30}} ${{y}} H${{x + w - 30}} Q${{x + w}} ${{y}} ${{x + w}} ${{y + 30}} V${{y + h - 30}} Q${{x + w}} ${{y + h}} ${{x + w - 30}} ${{y + h}} H${{tailx + 30}} L${{tailx}} ${{y + h + 46}} L${{tailx + 4}} ${{y + h}} H${{x + 30}} Q${{x}} ${{y + h}} ${{x}} ${{y + h - 30}} Z`);
  ink(`M${{x}} ${{y + 30}} Q${{x}} ${{y}} ${{x + 30}} ${{y}} H${{x + w - 30}} Q${{x + w}} ${{y}} ${{x + w}} ${{y + 30}} V${{y + h - 30}} Q${{x + w}} ${{y + h}} ${{x + w - 30}} ${{y + h}} H${{tailx + 30}} L${{tailx}} ${{y + h + 46}} L${{tailx + 4}} ${{y + h}} H${{x + 30}} Q${{x}} ${{y + h}} ${{x}} ${{y + h - 30}} Z`, g, 5);
  const tx = el("text", {{ x: x + w / 2, y: y + h / 2 + 22, "text-anchor": "middle", "font-family": "Marker", "font-size": 58, fill: "#0b0b0b" }}, g); tx.textContent = txt;
  hide(g); slap(g, t, rot);
}}
bubble(50, 800, 280, 112, 250, "bla bla", {T(5.62)}, -6);
bubble(790, 560, 210, 110, 830, "!!", {T(5.82)}, 7);
bubble(690, 1370, 260, 112, 730, "psst...", {T(5.98)}, 4);
tear({d - .17:.2f});"""
    return gid, page(body, s, d, 14), d


def p4():
    gid = "P4_Nothing"; d, B, T = span(gid)
    wo = tw("Otherwise...", "caps", 56); w1 = tw("those who do", "en", 84); wn = tw("NOTHING", "big", 190); wq = tw("Who talks about them?", "en", 80)
    body = f"""<div class="abs caps" id="o" style="left:{cx(wo)}px;top:1040px;font-size:56px">Otherwise...</div>
<div class="abs en" id="a" style="left:{cx(w1)}px;top:1112px;font-size:84px">those who do</div>
<div class="abs big" id="n" style="left:{cx(wn)}px;top:1210px;font-size:190px;color:#fff4d6">NOTHING</div>
<div class="abs en" id="q" style="left:{cx(wq)}px;top:1080px;font-size:80px">Who talks about them?</div>"""
    s = f"""hide(["#o", "#n", "#q"]);
slap("#o", {T(6.37)}, -2);
wr("#a", {T(6.83)}, .3);
slap("#n", {T(7.05)}, 2, 1.25);
scrib(loop({cx(wn) - 16}, 1206, {round(wn) + 32}, 190), {T(7.35)}, .3);
tl.to(["#o", "#a", "#n", "#sc"], {{ opacity: 0, y: -30, duration: .16, ease: "steps(2)" }}, {T(8.62)});
wr("#q", {T(8.83)}, .4);
// an empty paper speech bubble: nobody is talking
const bx = 380, by = 1200, bw = 320, bh = 150;
const bd = `M${{bx}} ${{by + 34}} Q${{bx}} ${{by}} ${{bx + 34}} ${{by}} H${{bx + bw - 34}} Q${{bx + bw}} ${{by}} ${{bx + bw}} ${{by + 34}} V${{by + bh - 34}} Q${{bx + bw}} ${{by + bh}} ${{bx + bw - 34}} ${{by + bh}} H${{bx + 110}} L${{bx + 70}} ${{by + bh + 54}} L${{bx + 78}} ${{by + bh}} H${{bx + 34}} Q${{bx}} ${{by + bh}} ${{bx}} ${{by + bh - 34}} Z`;
const eb = paper(bd); ink(bd, eb, 5); hide(eb); slap(eb, {T(9.03)}, -4);
const dots = [0, 1, 2].map(k => el("circle", {{ cx: bx + 110 + k * 50, cy: by + bh / 2, r: 11, fill: "#0b0b0b" }}, eb));
dots.forEach((c, k) => {{ hide(c); for (let r = 0; r < 4; r++) {{ tl.set(c, {{ opacity: 1 }}, {T(9.13)} + k * .1 + r * .45); tl.set(c, {{ opacity: .15 }}, {T(9.13)} + .3 + k * .1 + r * .45); }} }});
tear({d - .17:.2f});"""
    return gid, page(body, s, d, 15), d


def p5():
    gid = "P5_Winner"; d, B, T = span(gid)
    # ATTITUDE itself sits behind Abid (step 5); this is the line in front of him
    h1, pos = words([("of", "of a", "en", 84, "color:#fff4d6"), ("wi", "WINNER", "big", 170, "")], 1060)
    wm = tw("matters more.", "en", 92); xm = cx(wm); xmo = xm + tw("matters ", "en", 92); wmo = tw("more.", "en", 92)
    # user 2026-11-04: the text-behind ATTITUDE was removed, so the word sits in front, above his head (hair top ~y 610 at zoom 1.22)
    wa = tw("ATTITUDE", "big", 176)
    body = h1.replace('top:1060px;font-size:84px', 'top:1110px;font-size:84px') + f"""<div class="abs en" id="m" style="left:{xm}px;top:1258px;font-size:92px">matters more.</div>
<div class="abs big" id="at" style="left:{cx(wa)}px;top:388px;font-size:176px;color:#fff4d6">ATTITUDE</div>"""
    s = f"""hide(["#wi", "#at"]);
slap("#at", {T(9.66)}, -2, 1.3);
const ta = tape({cx(wa) + 6}, 404, 130, -26); hide(ta); slap(ta, {T(9.76)}, -26);
const tb = tape({cx(wa) + round(wa) - 6}, 560, 130, -26); hide(tb); slap(tb, {T(9.80)}, -26);
wr("#of", {T(10.00)}, .15);
slap("#wi", {T(10.12)}, -3, 1.3);
// paper medal slapped on his shoulder: ribbon + gold disc with a star
const md = el("g", {{}}, G());
paper("M850 880 L900 880 L930 980 L890 980 Z", "#e8442e", md); paper("M960 880 L1010 880 L970 980 L930 980 Z", "#2f6fd1", md);
paper("M930 985 m-62 0 a62 62 0 1 0 124 0 a62 62 0 1 0 -124 0 Z", "#ffd21f", md);
ink("M930 985 m-62 0 a62 62 0 1 0 124 0 a62 62 0 1 0 -124 0 Z", md, 5);
let st = ""; for (let k = 0; k < 10; k++) {{ const a = -Math.PI / 2 + k * Math.PI / 5, r = k % 2 ? 16 : 36; st += (k ? "L" : "M") + (930 + Math.cos(a) * r).toFixed(1) + " " + (985 + Math.sin(a) * r).toFixed(1) + " "; }}
ink(st + "Z", md, 5, "#0b0b0b", "#fff4d6");
hide(md); slap(md, {T(10.22)}, 8);
const tp = tape(930, 878, 140, -6); hide(tp); slap(tp, {T(10.30)}, -6);
wr("#m", {T(10.73)}, .35);
scrib(loop({round(xmo) - 14}, 1262, {round(wmo) + 20}, 100), {T(11.10)}, .25);
tear({d - .17:.2f});"""
    return gid, page(body, s, d, 16), d


def p6():
    gid = "P6_Dubai"; d, B, T = span(gid)
    # over the Dubai-office photo B-roll (B_DubaiOffice); the prints fill y 600-1300 and the face circle sits bottom-left, so the type lives up top
    wi, wd, wo = tw("In my", "caps", 58), tw("DUBAI", "big", 230), tw("office", "caps", 58)
    wp = tw("I pinned up a few points", "en", 70)
    body = f"""<div class="abs caps" id="im" style="left:{cx(wi)}px;top:250px;font-size:58px">In my</div>
<div class="abs big" id="du" style="left:{cx(wd)}px;top:316px;font-size:230px">DUBAI</div>
<div class="abs caps" id="of" style="left:{cx(wo)}px;top:546px;font-size:58px">office</div>
<div class="abs en" id="pp" style="left:{cx(wp)}px;top:532px;font-size:70px;color:#fff4d6">I pinned up a few points</div>"""
    xd = cx(wd)
    s = f"""hide(["#im", "#du", "#of"]);
slap("#im", {T(12.00)}, -2);
slap("#du", {B(12.27)}, -3, 1.3);
slap("#of", {T(12.67)}, 2);
const lp = paper("M{xd + round(wd) + 50} 416 c0 -38 -28 -62 -56 -62 c-28 0 -56 24 -56 62 c0 42 56 98 56 98 c0 0 56 -56 56 -98 Z", "#e8442e");
el("circle", {{ cx: {xd + round(wd) - 6}, cy: 412, r: 18, fill: "#fff4d6", stroke: "#0b0b0b", "stroke-width": 4 }}, lp);
hide(lp); slap(lp, {T(12.42)}, 10);
const t1 = tape({xd + 10}, 336, 120, -30); hide(t1); slap(t1, {T(12.36)}, -30);
tl.to("#of", {{ opacity: 0, y: -20, duration: .12, ease: "steps(2)" }}, {T(13.42)});
wr("#pp", {T(13.55)}, .6);
tear({d - .17:.2f});"""
    return gid, page(body, s, d, 17), d


def b_dubai():
    """B-roll: the client's own Dubai-office photos as taped paper prints over the blurred office, pins slam in on 'pinned up'."""
    gid = "B_DubaiOffice"
    br = next(b for b in json.load(open(W + 'plan.json', encoding='utf-8'))["broll"] if b["id"] == "DUBAI")
    s0 = br["start"] / 30; d = (br["end"] - br["start"]) / 30
    T = lambda t: round(max(0, t - s0), 3)
    P = 'videos/img0359/work/dubai_photos/'
    img = lambda n: "data:image/jpeg;base64," + b64(P + n + ".jpg")
    s = f"""const NOJIT = true;
const g = G();
// blurred office room, slowly pushed in, darkened so the type reads
const bf = el("filter", {{ id: "bb", x: "-5%", y: "-5%", width: "110%", height: "110%" }}, g); el("feGaussianBlur", {{ stdDeviation: 16 }}, bf);
const bg = el("g", {{}}, g);
el("image", {{ href: "{img('dubai_office_room')}", x: -740, y: 0, width: 2560, height: 1920, preserveAspectRatio: "none", filter: "url(#bb)" }}, bg);
el("rect", {{ x: 0, y: 0, width: 1080, height: 1920, fill: "rgba(14,10,4,.24)" }}, bg);
el("rect", {{ x: 0, y: 0, width: 1080, height: 1920, fill: "url(#ht)" }}, bg);
tl.fromTo(bg, {{ scale: 1.0, svgOrigin: "540 960" }}, {{ scale: 1.07, svgOrigin: "540 960", duration: {d:.3f}, ease: "none" }}, 0);
// a paper print: hard shadow, white scissor border, the photo, light halftone; tape on top
function photo(href, cx, cy, w, h, rot) {{
  const o = el("g", {{ transform: `translate(${{cx}} ${{cy}}) rotate(${{rot}})` }}, g), gi = el("g", {{}}, o), b = 16;
  el("rect", {{ x: -w / 2 - b + 9, y: -h / 2 - b + 10, width: w + 2 * b, height: h + 2 * b, fill: "rgba(0,0,0,.4)" }}, gi);
  el("rect", {{ x: -w / 2 - b, y: -h / 2 - b, width: w + 2 * b, height: h + 2 * b, fill: "#fbf7ee" }}, gi);
  el("image", {{ href, x: -w / 2, y: -h / 2, width: w, height: h, preserveAspectRatio: "xMidYMid slice" }}, gi);
  el("rect", {{ x: -w / 2, y: -h / 2, width: w, height: h, fill: "url(#ht)", opacity: .5 }}, gi);
  return [o, gi];
}}
const [ao, a] = photo("{img('dubai_office_room')}", 330, 830, 540, 405, -6);
const [bo, b] = photo("{img('dubai_office_desk')}", 770, 950, 520, 390, 5);
const [co, c] = photo("{img('abid_dubai_office_desk_portrait')}", 700, 1100, 540, 405, -3);
[a, b, c].forEach(hide);
slap(a, {T(12.27)}, 0, 1.18); slap(b, {T(12.62)}, 0, 1.18); slap(c, {T(13.47)}, 0, 1.18);
[[ao, -250, -205, -32, {T(12.36)}], [ao, 250, -205, 28, {T(12.40)}], [bo, 240, -190, 30, {T(12.70)}], [co, 238, -186, 26, {T(13.56)}]].forEach(([o, x, y, r, t]) => {{
  const tp = tape(x, y, 120, r, o); hide(tp); slap(tp, t, r); }});
const p1 = pin(330, 640), p2 = pin(770, 770), p3 = pin(492, 924); hide([p1, p2, p3]);
slap(p1, {T(14.45)}, 0, 1.5); slap(p2, {T(14.62)}, 0, 1.5); slap(p3, {T(14.78)}, 0, 1.5);"""
    return gid, page("", s, d, 23), d


def p7():
    gid = "P7_Efforts"; d, B, T = span(gid)
    # point 1, in marker, taped up like the note on his office wall
    we, wn = tw("Efforts", "mk", 132), tw("never fail.", "mk", 132)
    xe, xn = cx(we) + 40, cx(wn) + 40
    body = f"""<div class="abs mk" id="ef" style="left:{xe}px;top:1030px;font-size:132px">Efforts</div>
<div class="abs mk" id="nf" style="left:{xn}px;top:1180px;font-size:132px;color:#ffd21f"><span class="w" id="ne">never</span> <span class="w" id="fa">fail.</span></div>"""
    s = f"""hide(["#ne", "#fa"]);
const d1 = disc({min(xe, xn) - 60}, 1110, "1"); hide(d1); slap(d1, {T(15.33)}, -8);
wr("#ef", {T(15.77)}, .35);
const ta = tape({xe + 30}, 1050, 130, -22); hide(ta); slap(ta, {T(15.90)}, -22);
slap("#ne", {T(16.20)}, -2); slap("#fa", {B(16.47)}, 3, 1.25);
scrib(under({xn}, {xn + round(wn)}, 1352), {B(16.47)} + .08, .2);
const tb = tape({xn + round(wn) - 10}, 1230, 130, 20); hide(tb); slap(tb, {B(16.47)} + .05, 20);
tear({d - .17:.2f});"""
    return gid, page(body, s, d, 18), d


def p8():
    gid = "P8_Altitude"; d, B, T = span(gid)
    # point 2 over the mountain B-roll (face circle bottom-left): ATTITUDE -> a paper mountain, a flag planted -> ALTITUDE
    h1, pos = words([("yo", "Your", "mk", 84, ""), ("at", "ATTITUDE", "big", 132, "color:#fff4d6")], 470)
    ws = tw("shows your", "mk", 90); wa = tw("ALTITUDE", "big", 196)
    body = h1.replace("top:470px;font-size:84px", "top:494px;font-size:84px") + f"""<div class="abs mk" id="sh" style="left:{cx(ws) - 120}px;top:650px;font-size:90px">shows your</div>
<div class="abs big" id="al" style="left:{cx(wa)}px;top:780px;font-size:196px">ALTITUDE</div>"""
    mx = cx(ws) - 120 + round(ws) + 50
    s = f"""hide(["#yo", "#at", "#sh", "#al"]);
const d2 = disc({max(70, pos[0][1] - 70)}, 545, "2", 40); hide(d2); slap(d2, {T(16.82)}, 8);
slap("#yo", {T(16.85)}, -3); slap("#at", {T(17.10)}, 2, 1.25);
slap("#sh", {T(17.60)}, -2);
// paper mountain with a snow cap; a flag is planted on the summit
const mt = el("g", {{}}, G());
paper("M{mx} 760 L{mx + 120} 600 L{mx + 160} 650 L{mx + 200} 610 L{mx + 290} 760 Z", "#8a9bb0", mt);
paper("M{mx + 92} 637 L{mx + 120} 600 L{mx + 148} 636 L{mx + 132} 630 L{mx + 120} 642 L{mx + 106} 630 Z", "#fff4d6", mt);
ink("M{mx} 760 L{mx + 120} 600 L{mx + 160} 650 L{mx + 200} 610 L{mx + 290} 760 Z", mt, 5);
hide(mt); slap(mt, {T(17.75)}, 0);
const fl = el("g", {{}}, G()); ink("M{mx + 120} 600 V520", fl, 6); paper("M{mx + 123} 522 L{mx + 180} 538 L{mx + 123} 556 Z", "#e8442e", fl);
hide(fl); tl.set(fl, {{ opacity: 1, y: -60 }}, {T(18.17)}); tl.set(fl, {{ y: -20 }}, {T(18.17)} + 1 / 30); tl.set(fl, {{ y: 0 }}, {T(18.17)} + 2 / 30);
slap("#al", {B(18.17)}, -3, 1.35);
scrib("M{cx(wa) + round(wa) + 40} 990 V820 M{cx(wa) + round(wa) + 14} 850 L{cx(wa) + round(wa) + 40} 816 L{cx(wa) + round(wa) + 66} 850", {B(18.17)} + .1, .2);
tear({d - .17:.2f});"""
    return gid, page(body, s, d, 19), d


def p9():
    gid = "P9_Ponder"; d, B, T = span(gid)
    l1, l2 = "Efforts never fail", "Attitude = Altitude"
    w1, w2 = tw(l1, "mk", 62), tw(l2, "mk", 62); x0 = cx(max(w1, w2) + 90) + 90
    wp, wl = tw("Ponder them.", "en", 84), tw("LIVE them.", "big", 140)
    body = f"""<div class="abs mk" id="l1" style="left:{x0}px;top:1040px;font-size:62px">{l1}</div>
<div class="abs mk" id="l2" style="left:{x0}px;top:1128px;font-size:62px">{l2}</div>
<div class="abs en" id="po" style="left:{cx(wp)}px;top:1228px;font-size:84px">Ponder them.</div>
<div class="abs big" id="li" style="left:{cx(wl)}px;top:1330px;font-size:140px;color:#fff4d6">LIVE them.</div>"""
    s = f"""hide(["#l1", "#l2", "#li"]);
const a = disc({x0 - 50}, 1078, "1", 30), b = disc({x0 - 50}, 1166, "2", 30); hide([a, b]);
slap(a, {T(18.88)}, -6); slap("#l1", {T(18.92)}, -1); slap(b, {T(19.25)}, 5); slap("#l2", {T(19.30)}, 1);
const ta = tape({x0 + round(max(w1, w2)) + 10}, 1060, 110, 24); hide(ta); slap(ta, {T(19.40)}, 24);
scrib(loop({x0 - 90}, 1030, {round(max(w1, w2)) + 110}, 176), {T(20.17)}, .3);
wr("#po", {T(20.55)}, .3);
slap("#li", {B(21.63)}, -3, 1.3);
scrib(tick({cx(wl) + round(wl) + 20}, 1395, 1.1), {B(21.63)} + .12, .2);
const tb = tape({cx(wl) - 10}, 1342, 120, -26); hide(tb); slap(tb, {B(21.63)} + .06, -26);
tear({d - .17:.2f});"""
    return gid, page(body, s, d, 20), d


def p10():
    gid = "P10_GoodBig"; d, B, T = span(gid)
    w1, w2 = tw("Everyone should do", "en", 80), tw("something", "en", 92)
    wg, wb = tw("GOOD", "big", 170), tw("& BIG", "big", 220)
    body = f"""<div class="abs en" id="a" style="left:{cx(w1)}px;top:420px;font-size:80px;color:#fff4d6">Everyone should do</div>
<div class="abs en" id="b" style="left:{cx(w2)}px;top:510px;font-size:92px">something</div>
<div class="abs big" id="go" style="left:{cx(wg)}px;top:1090px;font-size:170px;color:#fff4d6">GOOD</div>
<div class="abs big" id="bi" style="left:{cx(wb)}px;top:1258px;font-size:220px">&amp; BIG</div>"""
    s = f"""hide(["#go", "#bi"]);
wr("#a", {T(22.45)}, .6);
wr("#b", {T(24.37)}, .3);
slap("#go", {B(24.73)}, -3, 1.25);
const t1 = tape({cx(wg) - 4}, 1106, 120, -26); hide(t1); slap(t1, {B(24.73)} + .06, -26);
slap("#bi", {B(25.37)}, 2, 1.4);
tl.to("#bi", {{ scale: 1.12, duration: .8, ease: "steps(8)" }}, {B(25.37)} + .15);
scrib(burst({cx(wb) - 40}, 1310, 30, 76, 7), {B(25.37)} + .05, .2);
scrib(burst({cx(wb) + round(wb) + 40}, 1430, 30, 76, 7), {B(25.37)} + .1, .2);
tear({d - .17:.2f});"""
    return gid, page(body, s, d, 21), d


ALL = (p0, p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, b_dubai)

if __name__ == "__main__":
    rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
    txt = lambda r: r["content"][0]["text"]
    want = sys.argv[1:] or list(G) + ["B_DubaiOffice"]
    done = json.load(open(W + 'popups.json')) if os.path.exists(W + 'popups.json') else {}
    os.makedirs('videos/img0359/popups', exist_ok=True)
    for fn in ALL:
        gid, html, dur = fn()
        if gid not in want:
            continue
        open(f'videos/img0359/popups/{gid}.html', 'w', encoding='utf-8').write(html)
        r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": gid, "duration_seconds": round(dur, 3), "place": False, "wait_seconds": 15})))
        t0 = time.time()
        while str(r.get("status")) not in ("done", "completed", "error", "failed") and time.time() - t0 < 400:
            j = r.get("id") or r.get("job_id") or r.get("job", {}).get("id")
            r = json.loads(txt(call("get_job", {"job_id": j, "wait_seconds": 15})))
        print(gid, str(r)[:240], flush=True)
        if r.get("asset_ids"):
            done[gid] = r["asset_ids"][0]
            json.dump(done, open(W + 'popups.json', 'w'), indent=1)
