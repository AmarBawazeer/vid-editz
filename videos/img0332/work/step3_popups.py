"""Step 3: render the pop-ups inside Lumen (HyperFrames). Motion language: a site plan in line art that draws itself
(plots, road, dimension arrows, calendar, rising chart) + odometer digits that roll and land on the music's beats.
HTML sources are saved in videos/img0332/popups/. Usage: step3_popups.py [id ...] (default: all). Writes work/popups.json."""
import base64, json, os, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0332/work/'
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
:root {{ --y: #ffd21f; --c: #fff4d6; --r: #ff3b47; --k: #0b0b0b; }}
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


def p0():
    gid = "P0_Felicity"; d, B, T = span(gid)
    # pin drops onto the label as "Shadnagar" is said; the FELICITY word behind Abid is a separate editable title
    body = """<div class="abs caps" id="loc" style="left:0;width:1080px;text-align:center;top:300px;font-size:46px">Shadnagar · Hyderabad</div>
<div class="abs big" id="fe" style="left:0;width:1080px;text-align:center;top:372px;font-size:172px;color:#fff4d6;letter-spacing:.01em"><span class="l">F</span><span class="l">E</span><span class="l">L</span><span class="l">I</span><span class="l">C</span><span class="l">I</span><span class="l">T</span><span class="l">Y</span></div>"""
    s = f"""// FELICITY: letters rise out of a mask one by one, in time with the word
gsap.utils.toArray("#fe .l").forEach((l, i) => {{ l.style.display = "inline-block";
  tl.fromTo(l, {{ clipPath: "inset(100% -10% -20% -10%)", y: 60 }}, {{ clipPath: "inset(-20% -10% -20% -10%)", y: 0, duration: .42, ease: "expo.out" }}, {T(0.08)} + i * .045); }});
draw(line("M150 560 H930", "#ffd21f", 7), {T(0.40)}, .45);
const g = G(), pin = el("g", {{}}, g);
line("M540 296 C 516 262, 510 246, 510 232 A 30 30 0 1 1 570 232 C 570 246, 564 262, 540 296 Z", "#ffd21f", 6, pin);
el("circle", {{ cx: 540, cy: 232, r: 9, fill: "#ffd21f", stroke: "#0b0b0b", "stroke-width": 4 }}, pin);
tl.fromTo(pin, {{ y: -90, opacity: 0 }}, {{ y: 0, opacity: 1, duration: .32, ease: "power4.in" }}, {T(0.42)});
draw(pin.querySelectorAll("path"), {T(0.42)}, .3, "power2.out");
const ring = el("ellipse", {{ cx: 540, cy: 298, rx: 10, ry: 4, fill: "none", stroke: "#ffd21f", "stroke-width": 4 }}, g);
tl.fromTo(ring, {{ attr: {{ rx: 6, ry: 2 }}, opacity: 1 }}, {{ attr: {{ rx: 70, ry: 14 }}, opacity: 0, duration: .5, ease: "power2.out" }}, {T(0.74)});
wipe("#loc", {B(0.67)});
out(["#loc", "#fe", "#g"], {d - .18:.2f});"""
    return gid, page(body, s, d), d


def plan_grid(x0, y0, cols, pw, ph, road):
    """Site plan: two rows of plots either side of a road, plus a side road on the left. Returns JS that draws it from time t."""
    w = cols * pw
    return f"""function plan(t) {{
  const x0 = {x0}, y0 = {y0}, pw = {pw}, ph = {ph}, rd = {road}, n = {cols};
  draw(line(`M${{x0 - 46}} ${{y0 - 10}} V${{y0 + 2 * ph + rd + 10}}`, "#fff4d6", 5), t, .4);
  draw(line(`M${{x0 - 10}} ${{y0 + ph + rd / 2}} H${{x0 + {w} + 10}}`, "#fff4d6", 3), t + .1, .45);
  draw(line(`${{"M"}}${{x0}} ${{y0}} H${{x0 + {w}}} V${{y0 + ph}} H${{x0}} Z`), t, .5);
  draw(line(`M${{x0}} ${{y0 + ph + rd}} H${{x0 + {w}}} V${{y0 + 2 * ph + rd}} H${{x0}} Z`), t + .08, .5);
  for (let i = 1; i < n; i++) {{ draw(line(`M${{x0 + i * pw}} ${{y0}} V${{y0 + ph}}`, "#fff4d6", 4), t + .22 + i * .04, .22);
    draw(line(`M${{x0 + i * pw}} ${{y0 + ph + rd}} V${{y0 + 2 * ph + rd}}`, "#fff4d6", 4), t + .26 + i * .04, .22); }}
}}"""


def p1():
    gid = "P1_Corner"; d, B, T = span(gid)
    x0, y0, pw, ph, rd = 150, 300, 74, 92, 46
    body = """<div class="abs caps" id="lab" style="left:520px;top:300px;font-size:44px">Corner plot</div>
<div class="abs big" id="pr" style="left:512px;top:362px;font-size:150px"><span style="font-size:.62em;vertical-align:.28em">₹</span><span id="n"></span></div>
<div class="abs caps" id="lk" style="left:524px;top:520px;font-size:44px;color:#ffd21f">Lakh</div>"""
    s = plan_grid(x0, y0, 4, pw, ph, rd) + f"""
gsap.set(["#pr", "#lk"], {{ opacity: 0 }});
plan({T(1.50)});
const c = fill({x0 + 5}, {y0 + 5}, {pw - 10}, {ph - 10}, {B(2.57)});
tl.fromTo(c, {{ opacity: 1 }}, {{ opacity: .55, duration: .18, repeat: 3, yoyo: true, ease: "sine.inOut" }}, {B(2.57) + .35});
wipe("#lab", {T(1.52)});
odo("#n", "19.5", {B(4.03)});
tl.set("#pr", {{ opacity: 1 }}, {B(4.03) - .62}); rise("#pr", {B(4.03) - .62}, .45);
pop("#pr", {B(4.03)});
wipe("#lk", {T(4.20)});
out(["#lab", "#pr", "#lk", "#g"], {d - .2:.2f});"""
    return gid, page(body, s, d), d


def p2():
    gid = "P2_Inside"; d, B, T = span(gid)
    # same small plan as P1, above Abid's head (this stretch is on his own footage, no B-roll)
    x0, y0, pw, ph, rd = 150, 300, 74, 92, 46
    body = """<div class="abs caps" id="lab" style="left:520px;top:300px;font-size:44px">Inside plots</div>
<div class="abs big" id="pr" style="left:512px;top:362px;font-size:150px"><span style="font-size:.62em;vertical-align:.28em">₹</span><span id="n"></span></div>
<div class="abs caps" id="lk" style="left:524px;top:520px;font-size:44px;color:#ffd21f">Lakh</div>"""
    s = plan_grid(x0, y0, 4, pw, ph, rd) + f"""
gsap.set(["#pr", "#lk"], {{ opacity: 0 }});
plan(0);
fill({x0 + 5}, {y0 + 5}, {pw - 10}, {ph - 10}, .25, "#ffd21f", 1, .25);
wipe("#lab", {T(5.27)});
wipe("#lk", {B(6.63)} + .05);
const order = [[1,0],[2,0],[3,0],[1,1],[2,1],[3,1],[0,1]];
order.forEach(([i, r], k) => fill({x0} + i * {pw} + 5, {y0} + r * ({ph} + {rd}) + 5, {pw} - 10, {ph} - 10, {T(5.80)} + k * .07, "#ffd21f", .45, .26));
odo("#n", "18", {B(6.63)});
tl.set("#pr", {{ opacity: 1 }}, {B(6.63) - .62}); rise("#pr", {B(6.63) - .62}, .45);
pop("#pr", {B(6.63)});
out(["#lab", "#pr", "#lk", "#g"], {d - .2:.2f});"""
    return gid, page(body, s, d), d


def p3():
    gid = "P3_Size"; d, B, T = span(gid)
    body = """<div class="abs big" id="pr" style="left:470px;top:318px;font-size:176px"><span id="n"></span></div>
<div class="abs caps" id="u" style="left:478px;top:500px;font-size:44px;color:#ffd21f">Gaj · sq yd</div>"""
    s = f"""gsap.set("#pr", {{ opacity: 0 }});
draw(line("M150 330 H370 V530 H150 Z", "#fff4d6", 6), 0, .5);
fill(156, 336, 208, 188, {T(8.20)}, "#ffd21f", .5, .35);
draw(line("M150 292 H370", "#ffd21f", 4), {T(8.20)}, .35, "power2.out");
draw(line("M150 280 V304 M370 280 V304", "#ffd21f", 4), {T(8.20)}, .2);
draw(line("M408 330 V530", "#ffd21f", 4), {T(8.30)}, .35, "power2.out");
draw(line("M396 330 H420 M396 530 H420", "#ffd21f", 4), {T(8.30)}, .2);
odo("#n", "150", {B(8.70)});
tl.set("#pr", {{ opacity: 1 }}, {B(8.70) - .62}); rise("#pr", {B(8.70) - .62}, .45);
pop("#pr", {B(8.70)});
wipe("#u", {T(8.90)});
out(["#pr", "#u", "#g"], {d - .2:.2f});"""
    return gid, page(body, s, d), d


def p4():
    gid = "P4_Fast"; d, B, T = span(gid)
    body = """<div class="abs caps" id="a" style="left:130px;top:610px;font-size:48px">Development</div>
<div id="bar" class="abs" style="left:130px;top:690px;width:820px;height:58px;border:7px solid #0b0b0b;background:rgba(11,11,11,.35);overflow:hidden">
<div id="fillb" style="width:100%;height:100%;background:#ffd21f;transform-origin:0 50%"></div></div>
<div class="abs en" id="f" style="left:130px;top:780px;font-size:96px">moving fast</div>
<div class="abs caps" id="pc" style="left:770px;top:610px;font-size:48px;color:#ffd21f"></div>"""
    s = f"""wipe("#a", {T(11.30)});
tl.fromTo("#bar", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: .3, ease: "expo.out" }}, {T(11.34)});
tl.fromTo("#fillb", {{ scaleX: 0 }}, {{ scaleX: .86, duration: .55, ease: "expo.inOut" }}, {T(11.45)});
for (let k = 0; k < 4; k++) {{ const sl = el("path", {{ d: `M${{90 - k * 6}} ${{700 + k * 13}} H${{20 + k * 10}}`, stroke: "#ffd21f", "stroke-width": 6, "stroke-linecap": "round", fill: "none" }}, G());
  tl.fromTo(sl, {{ opacity: 0, x: 30 }}, {{ opacity: 1, x: 0, duration: .12, ease: "power2.out", yoyo: true, repeat: 1 }}, {T(11.55)} + k * .04); }}
wipe("#f", {B(11.87)});
tl.fromTo("#f", {{ x: -40, skewX: -10 }}, {{ x: 0, skewX: 0, duration: .45, ease: "expo.out" }}, {B(11.87)});
out(["#a", "#bar", "#f"], {d - .18:.2f});"""
    return gid, page(body, s, d), d


def p5():
    gid = "P5_Deadline"; d, B, T = span(gid)
    body = """<div class="abs caps" id="m" style="left:130px;top:318px;width:220px;text-align:center;font-size:40px;color:#fff4d6">Dec</div>
<div class="abs big" id="day" style="left:130px;top:384px;width:220px;text-align:center;font-size:140px;color:#fff4d6">31</div>
<div class="abs big" id="dl" style="left:410px;top:340px;font-size:112px;color:#ff3b47">DEADLINE</div>
<div class="abs en" id="fd" style="left:414px;top:470px;font-size:58px">for development</div>"""
    s = f"""const g = G();
const pg = el("rect", {{ x: 120, y: 300, width: 240, height: 250, rx: 18, fill: "rgba(11,11,11,.55)" }}, g);
tl.fromTo(pg, {{ opacity: 0 }}, {{ opacity: 1, duration: .2 }}, 0);
const hd = el("rect", {{ x: 120, y: 300, width: 240, height: 70, rx: 18, fill: "#ff3b47" }}, g);
tl.fromTo(hd, {{ scaleY: 0, transformOrigin: "50% 0%" }}, {{ scaleY: 1, duration: .3, ease: "power4.out" }}, .1);
draw(line("M138 300 H342 A18 18 0 0 1 360 318 V532 A18 18 0 0 1 342 550 H138 A18 18 0 0 1 120 532 V318 A18 18 0 0 1 138 300 Z"), 0, .45);
draw(line("M180 284 V316 M300 284 V316", "#fff4d6", 7), .2, .2);
wipe("#m", {T(12.93)}, .35);
// the page above flips away to reveal 31
tl.fromTo("#day", {{ opacity: 0, rotationX: -90, transformOrigin: "50% 0%" }}, {{ opacity: 1, rotationX: 0, duration: .4, ease: "back.out(1.4)" }}, {T(13.30)});
const ring = line("M240 390 C 318 386, 344 438, 336 470 C 326 520, 262 538, 214 528 C 152 514, 138 456, 168 418 C 186 396, 214 388, 252 392", "#ff3b47", 7);
draw(ring, {T(13.50)}, .4, "power2.out");
wipe("#dl", {T(13.50)}, .45);
pop("#dl", {T(13.50)} + .45);
wipe("#fd", {T(14.00)});
out(["#m", "#day", "#dl", "#fd", "#g"], {d - .2:.2f});"""
    return gid, page(body, s, d), d


def p6():
    gid = "P6_RatesUp"; d, B, T = span(gid)
    body = """<div class="abs caps" id="a" style="left:520px;top:310px;font-size:44px">After that</div>
<div class="abs big" id="r" style="left:512px;top:372px;font-size:132px">RATES</div>
<div class="abs en" id="u" style="left:520px;top:500px;font-size:74px">go up</div>"""
    s = f"""const g = G();
draw(line("M130 300 V550 H460", "#fff4d6", 5), 0, .4);
for (let k = 1; k < 4; k++) draw(line(`M130 ${{550 - k * 62}} H460`, "rgba(255,244,214,.35)", 2), .1 + k * .05, .3);
const pts = "M140 520 L210 500 L270 508 L330 470 L380 440 L420 370 L450 300";
draw(line(pts, "#ffd21f", 8), {T(14.95)}, .9, "power2.in");
const ah = arrow(450, 300, -66, "#ffd21f");
tl.fromTo(ah, {{ opacity: 0, scale: .4, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: .2, ease: "back.out(2)" }}, {T(15.80)});
const dot = el("circle", {{ cx: 330, cy: 470, r: 10, fill: "#ff3b47", stroke: "#0b0b0b", "stroke-width": 4 }}, g);
tl.fromTo(dot, {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: .25, ease: "back.out(2)" }}, {T(15.20)});
wipe("#a", {T(14.92)});
wipe("#r", {B(15.77)});
pop("#r", {B(15.77)} + .4);
rise("#u", {B(16.37)});
out(["#a", "#r", "#u", "#g"], {d - .2:.2f});"""
    return gid, page(body, s, d), d


if __name__ == "__main__":
    rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
    txt = lambda r: r["content"][0]["text"]
    want = sys.argv[1:] or list(G)
    done = json.load(open(W + 'popups.json')) if os.path.exists(W + 'popups.json') else {}
    os.makedirs('videos/img0332/popups', exist_ok=True)
    for fn in (p0, p1, p2, p3, p4, p5, p6):
        gid, html, dur = fn()
        if gid not in want:
            continue
        open(f'videos/img0332/popups/{gid}.html', 'w', encoding='utf-8').write(html)
        r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": gid, "duration_seconds": round(dur, 3), "place": False, "wait_seconds": 15})))
        t0 = time.time()
        while str(r.get("status")) not in ("done", "completed", "error", "failed") and time.time() - t0 < 400:
            j = r.get("id") or r.get("job_id") or r.get("job", {}).get("id")
            r = json.loads(txt(call("get_job", {"job_id": j, "wait_seconds": 15})))
        print(gid, str(r)[:240], flush=True)
        if r.get("asset_ids"):
            done[gid] = r["asset_ids"][0]
            json.dump(done, open(W + 'popups.json', 'w'), indent=1)
