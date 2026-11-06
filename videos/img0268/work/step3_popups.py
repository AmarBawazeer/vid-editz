"""Step 3: render the pop-ups inside Lumen (HyperFrames) and place them. Motion language: clock + a gap that opens and is filled.
HTML sources are saved in videos/img0268/popups/. Usage: step3_popups.py [id ...] (default: all)."""
import base64, json, os, sys, time
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'videos/img0268/work')
from lumen_call import call, rpc
import plan as P

F = 'videos/dilse-popups/assets/fonts/'
b64 = lambda n: base64.b64encode(open(F + n, 'rb').read()).decode()
CSS = f"""
@font-face {{ font-family: LucidaFaxDI; src: url(data:font/ttf;base64,{b64('LucidaFax-DemiboldItalic.ttf')}); }}
@font-face {{ font-family: Spartan; src: url(data:font/ttf;base64,{b64('LeagueSpartan-ExtraBold.ttf')}); }}
@font-face {{ font-family: SpartanBlack; src: url(data:font/ttf;base64,{b64('LeagueSpartan-Black.ttf')}); }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.clip {{ position: absolute; inset: 0; visibility: hidden; }}
:root {{ --y: #ffd21f; --c: #fff4d6; --r: #ff3b47; --k: #0b0b0b; }}
.en {{ font-family: LucidaFaxDI, serif; color: var(--y); -webkit-text-stroke: 8px var(--k); paint-order: stroke fill; text-shadow: 0 6px 22px rgba(0,0,0,.55); text-align: center; line-height: 1.12; }}
.caps {{ font-family: Spartan, sans-serif; color: var(--c); letter-spacing: .14em; text-transform: uppercase; -webkit-text-stroke: 6px var(--k); paint-order: stroke fill; text-shadow: 0 4px 16px rgba(0,0,0,.6); text-align: center; }}
.big {{ font-family: SpartanBlack, sans-serif; color: var(--y); -webkit-text-stroke: 11px var(--k); paint-order: stroke fill; text-shadow: 0 8px 26px rgba(0,0,0,.6); line-height: 1; text-align: center; }}
.w {{ display: inline-block; }}
.abs {{ position: absolute; left: 70px; width: 940px; }}
svg {{ overflow: visible; position: absolute; }}
"""
JS = """
const NS = "http://www.w3.org/2000/svg", tl = gsap.timeline({ paused: true }), ease = "power3.out";
const el = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; };
const line = (g, d, c, w) => [["#0b0b0b", w + 9], [c, w]].map(([s, sw]) => el("path", { d, fill: "none", stroke: s, "stroke-width": sw, "stroke-linecap": "round", "stroke-linejoin": "round", pathLength: 1, "stroke-dasharray": 1, "stroke-dashoffset": 1 }, g));
const draw = (p, t, d, e = "power2.inOut") => tl.to(p, { attr: { "stroke-dashoffset": 0 }, duration: d, ease: e }, t);
const wipe = (s, t, d = .55) => tl.fromTo(s, { opacity: 1, clipPath: "inset(-25% 106% -25% -6%)" }, { clipPath: "inset(-25% -6% -25% -6%)", duration: d, ease: "expo.out" }, t);
const words = (s, t, step) => gsap.utils.toArray(s).forEach((w, i) => wipe(w, t + i * step, .45));
// clock: ring draws, 12 ticks appear, hands sweep and land
function clock(g, cx, cy, R, t, stroke = "#fff4d6") {
  tl.fromTo(el("circle", { cx, cy, r: R, fill: "rgba(11,11,11,.82)" }, g), { opacity: 0 }, { opacity: 1, duration: .2 }, t);
  draw(line(g, `M${cx} ${cy - R} A ${R} ${R} 0 1 1 ${cx - .01} ${cy - R}`, stroke, 8), t, .4);
  for (let k = 0; k < 12; k++) { const a = k * Math.PI / 6, r1 = R - 12, r2 = R - (k % 3 ? 22 : 32); const p = el("line", { x1: cx + r1 * Math.sin(a), y1: cy - r1 * Math.cos(a), x2: cx + r2 * Math.sin(a), y2: cy - r2 * Math.cos(a), stroke: "#fff4d6", "stroke-width": k % 3 ? 3 : 6 }, g); tl.fromTo(p, { opacity: 0 }, { opacity: 1, duration: .05 }, t + .12 + k * .02); }
  const mk = (len, w, c) => el("line", { x1: cx, y1: cy, x2: cx, y2: cy - len, stroke: c, "stroke-width": w, "stroke-linecap": "round" }, g);
  const mh = mk(R * .78, 9, "#ffd21f"), hh = mk(R * .5, 12, "#fff4d6");
  el("circle", { cx, cy, r: 10, fill: "#ff3b47" }, g);
  return { mh, hh };
}
const spin = (h, t, d, deg, cx, cy, e = "power2.out") => tl.fromTo(h, { rotation: 0, svgOrigin: `${cx} ${cy}` }, { rotation: deg, svgOrigin: `${cx} ${cy}`, duration: d, ease: e }, t);
const out = (s, t) => tl.to(s, { opacity: 0, y: -18, duration: .2, ease: "power3.in", stagger: { each: .02, from: "end" } }, t);
"""


def page(body, script, dur):
    return f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>{CSS}</style></head><body>
<div class="clip" data-start="0" data-duration="{dur:.3f}" data-track-index="0">{body}</div>
<script>{JS}
{script}
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;</script></body></html>"""


G = {g["id"]: g for g in json.load(open('videos/img0268/work/plan.json', encoding='utf-8'))["gfx"]}
rel = lambda gid, src: round((P.tl(src) - G[gid]["start"]) / 30, 3)
GRP = '<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="left:0;top:0"><g id="g"></g></svg>'


def p0():
    g = "P0_Hook"; d = (G[g]["end"] - G[g]["start"]) / 30; T = lambda s: rel(g, s)
    body = GRP + f"""<div class="abs caps" id="a" style="top:318px;font-size:52px"><span class="w s">Do</span> <span class="w s">just</span></div>
<div class="abs big" id="two" style="top:400px;font-size:178px">2 THINGS</div>
<div class="abs en" id="c" style="top:590px;font-size:66px"><span class="w s">and you'll make it</span> <span class="w s">in Hyderabad</span></div>"""
    s = f"""words("#a .s", {T(1.83)}, .18, {{ opacity: 0, y: -24 }});
wipe("#two", {T(2.15)});
tl.to("#two", {{ keyframes: [{{ scale: 1.07, duration: .08 }}, {{ scale: 1, duration: .2 }}] }}, {T(2.43)});
words("#c .s", {T(3.15)}, {T(4.19) - T(3.15)}, {{ opacity: 0, y: 34 }});
out(["#a", "#two", "#c"], {d - .2:.2f});"""
    return g, page(body, s, d), d


def p1():
    g = "P1_TwoThings"; d = (G[g]["end"] - G[g]["start"]) / 30; T = lambda s: rel(g, s)
    body = GRP + f"""<div class="abs en" id="l1" style="top:358px;left:250px;width:790px;text-align:left;font-size:64px">Be on time</div>
<div class="abs en" id="l2" style="top:522px;left:250px;width:790px;text-align:left;font-size:64px;white-space:nowrap">Keep your commitment</div>"""
    s = f"""const g = document.querySelector("#g"), c = clock(g, 155, 395, 72, {T(5.38)});
spin(c.mh, {T(5.42)}, .55, 720, 155, 395); spin(c.hh, {T(5.42)}, .55, 150, 155, 395);
wipe("#l1", {T(5.41)});
const ck = line(g, "M100 562 L142 604 L214 516", "#ffd21f", 15); draw(ck, {T(6.79)}, .28, "power2.out");
wipe("#l2", {T(6.79)});
const u = line(g, "M255 606 C 450 616, 760 598, 1000 606", "#ff3b47", 8); draw(u, {T(7.67)}, .32);
out(["#l1", "#l2", "#g"], {d - .2:.2f});"""
    return g, page(body, s, d), d


def bars():
    return '<div id="bl" style="position:absolute;left:0;top:905px;width:540px;height:112px;background:#ffd21f;border:9px solid #0b0b0b"></div><div id="br" style="position:absolute;left:540px;top:905px;width:540px;height:112px;background:#ffd21f;border:9px solid #0b0b0b"></div>'


def p2():
    g = "P2_Gap"; d = (G[g]["end"] - G[g]["start"]) / 30; T = lambda s: rel(g, s)
    body = bars() + f"""<div class="abs caps" id="k" style="top:640px;font-size:58px">Hyderabad</div>
<div class="abs en" id="e" style="top:730px;font-size:74px">still has this big a</div>
<div class="abs big" id="gap" style="top:890px;font-size:170px;color:#ff3b47">GAP</div>"""
    s = f"""wipe("#k", 0);
wipe("#e", {T(20.89)});
tl.fromTo("#bl", {{ x: -540 }}, {{ x: 0, duration: .28, ease: "power3.out" }}, 0);
tl.fromTo("#br", {{ x: 540 }}, {{ x: 0, duration: .28, ease: "power3.out" }}, 0);
gsap.set("#gap", {{ opacity: 0 }});
tl.to("#bl", {{ x: -330, duration: .32, ease: "back.out(1.6)" }}, {T(21.23)});
tl.to("#br", {{ x: 330, duration: .32, ease: "back.out(1.6)" }}, {T(21.23)});
wipe("#gap", {T(21.3)});
tl.to(["#k", "#e", "#gap", "#bl", "#br"], {{ opacity: 0, duration: .15, ease: "power2.in" }}, {d - .15:.2f});"""
    return g, page(body, s, d), d


def p3():
    g = "P3_MoreWork"; d = (G[g]["end"] - G[g]["start"]) / 30
    body = '<div class="abs en" id="a" style="top:420px;font-size:70px">and you get</div><div class="abs big" id="b" style="top:510px;font-size:112px">MORE WORK</div>'
    s = f"""wipe("#a", 0);
wipe("#b", .24);
out(["#a", "#b"], {d - .16:.2f});"""
    return g, page(body, s, d), d


def p4():
    g = "P4_Shortage"; d = (G[g]["end"] - G[g]["start"]) / 30; T = lambda s: rel(g, s)
    body = GRP + f"""<div class="abs en" id="a" style="top:300px;font-size:68px"><span class="w s">Good work.</span> <span class="w s">On time.</span></div>
<div class="abs caps" id="b" style="top:390px;font-size:46px">the people who deliver it</div>
<div class="abs big" id="c" style="top:610px;font-size:92px;color:#ff3b47">VERY FEW</div>"""
    s = f"""words("#a .s", 0, {T(35.30)}, {{ opacity: 0, y: 30 }});
wipe("#b", {T(35.96)});
const g = document.querySelector("#g");
const man = [];
for (let i = 0; i < 10; i++) {{ const x = 135 + i * 90, m = el("g", {{}}, g);
  el("circle", {{ cx: x, cy: 490, r: 19, fill: "#ffd21f", stroke: "#0b0b0b", "stroke-width": 6 }}, m);
  el("path", {{ d: `M${{x - 28}} 590 C ${{x - 28}} 525, ${{x + 28}} 525, ${{x + 28}} 590 Z`, fill: "#ffd21f", stroke: "#0b0b0b", "stroke-width": 6, "stroke-linejoin": "round" }}, m);
  man.push(m); tl.fromTo(m, {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: .2, ease }}, {T(36.05)} + i * .05); }}
man.forEach((m, i) => {{ if (i !== 3 && i !== 7) tl.to(m, {{ opacity: .16, duration: .16 }}, {T(37.26)} + i * .025); }});
wipe("#c", {T(37.26)});
out(["#a", "#b", "#c", "#g"], {d - .2:.2f});"""
    return g, page(body, s, d), d


def p5():
    g = "P5_FillGap"; d = (G[g]["end"] - G[g]["start"]) / 30; T = lambda s: rel(g, s)
    bar = '<div id="bl" style="position:absolute;left:-210px;top:612px;width:540px;height:112px;background:#ffd21f;border:9px solid #0b0b0b"></div><div id="br" style="position:absolute;left:750px;top:612px;width:540px;height:112px;background:#ffd21f;border:9px solid #0b0b0b"></div><div id="pc" style="position:absolute;left:330px;top:612px;width:420px;height:112px;background:#ff3b47;border:9px solid #0b0b0b"></div>'
    body = GRP + bar + f"""<div class="abs en" id="a" style="top:352px;left:220px;width:820px;text-align:left;font-size:62px;white-space:nowrap">Just keep your timings</div>
<div class="abs big" id="c" style="top:490px;font-size:100px">FILL THE GAP</div>"""
    s = f"""const g = document.querySelector("#g"), c = clock(g, 135, 390, 62, 0);
spin(c.mh, .04, 1.1, 1080, 135, 390); spin(c.hh, .04, 1.1, 90, 135, 390);
wipe("#a", {T(42.55)});
gsap.set("#c", {{ opacity: 0 }});
tl.fromTo(["#bl"], {{ x: -340 }}, {{ x: 0, duration: .3, ease }}, {T(44.09)});
tl.fromTo(["#br"], {{ x: 340 }}, {{ x: 0, duration: .3, ease }}, {T(44.09)});
tl.fromTo("#pc", {{ y: -560, opacity: 0 }}, {{ y: 0, opacity: 1, duration: .3, ease: "power3.in" }}, {T(44.27)});
tl.to("#pc", {{ backgroundColor: "#ffd21f", duration: .18 }}, {T(44.57)});
wipe("#c", {T(44.44)});
tl.to(["#a", "#c", "#g", "#bl", "#br", "#pc"], {{ opacity: 0, duration: .15, ease: "power2.in" }}, {d - .15:.2f});"""
    return g, page(body, s, d), d


def p6():
    g = "P6_End"; d = (G[g]["end"] - G[g]["start"]) / 30; T = lambda s: rel(g, s)
    body = f"""<div class="abs caps" id="a" style="top:320px;font-size:50px">and even today</div>
<div class="abs en" id="b" style="top:410px;font-size:72px">people who do it right</div>
<div class="abs big" id="c" style="top:530px;font-size:92px">ARE HARD TO FIND</div>"""
    s = f"""wipe("#a", 0.05);
wipe("#b", {T(49.14)});
wipe("#c", {T(50.24)});
out(["#a", "#b", "#c"], {d - .15:.2f});"""
    return g, page(body, s, d), d


rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
want = sys.argv[1:] or list(G)
pop = next(t["id"] for t in json.loads(txt(call("get_project", {})))["tracks"] if t["name"] == "Pop-ups")
for fn in (p0, p1, p2, p3, p4, p5, p6):
    gid, html, dur = fn()
    if gid not in want:
        continue
    open(f'videos/img0268/popups/{gid}.html', 'w', encoding='utf-8').write(html)
    r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": gid, "duration_seconds": round(dur, 3), "place": False, "wait_seconds": 15})))
    t0 = time.time()
    while str(r.get("status")) not in ("done", "completed", "error", "failed") and time.time() - t0 < 300:
        j = r.get("id") or r.get("job_id") or r.get("job", {}).get("id")
        r = json.loads(txt(call("get_job", {"job_id": j, "wait_seconds": 15})))
    print(gid, str(r)[:300], flush=True)
