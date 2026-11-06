"""Step 3: IMG_0357 pop-ups (HyperFrames). Motion language: ROAD + TRAFFIC ENFORCEMENT.
A traffic signal cycles red -> amber -> green as the lines land, a CCTV viewfinder locks on and fires a shutter flash, the e-challan
arrives on a line-art phone, a helmet draws itself and gets the red no-slash, challan slips pile up, a feather is crushed by a
falling weight, a price chart shoots up, rupee coins fill a jar that turns into a house with the family. Key words get a
moving lane-dash underline (the road). Times in the JS are written as @S(source seconds) and mapped to clip-relative
timeline seconds. Writes videos/img0357/popups/<id>/index.html. Usage: step3_popups.py [--render] [id ...]"""
import json, os, re, sys, time
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'videos/img0357/work')
import popbase as pb
from popbase import tw, cx

W = pb.W
_plan = __import__('plan')
tl = _plan.tl
GX = {g["id"]: g for g in json.load(open(W + 'plan.json', encoding='utf-8'))["gfx"]}
OUTRO = json.load(open(W + 'plan.json', encoding='utf-8'))["outro_at"]

FX = r"""
// ---- road + traffic language ----
const shake = (s, t, a = 10) => tl.fromTo(s, { x: 0 }, { keyframes: [{ x: -a, duration: .04 }, { x: a * .9, duration: .05 }, { x: -a * .5, duration: .05 }, { x: a * .3, duration: .05 }, { x: 0, duration: .05 }] }, t);
const popIn = (e, ox, oy, t, d = .4, from = 0) => tl.fromTo(e, { scale: from, svgOrigin: `${ox} ${oy}`, opacity: 1 }, { scale: 1, duration: d, ease: "back.out(2)" }, t);
const fadeOut = (e, t, d = .2) => tl.to(e, { opacity: 0, duration: d, ease: "power2.in" }, t);
// traffic signal (horizontal): housing draws on, lamps light one after another
function signal(cx, cy, t, g = G()) {
  const grp = el("g", {}, g);
  draw(line(`M${cx - 130} ${cy - 46} H${cx + 130} Q${cx + 156} ${cy - 46} ${cx + 156} ${cy - 20} V${cy + 20} Q${cx + 156} ${cy + 46} ${cx + 130} ${cy + 46} H${cx - 130} Q${cx - 156} ${cy + 46} ${cx - 156} ${cy + 20} V${cy - 20} Q${cx - 156} ${cy - 46} ${cx - 130} ${cy - 46} Z`, "#fff4d6", 6, grp), t, .5);
  draw(line(`M${cx} ${cy + 46} V${cy + 90}`, "#fff4d6", 6, grp), t + .3, .2);
  const L = [-90, 0, 90].map(dx => { const c = el("circle", { cx: cx + dx, cy, r: 30, fill: "#3a3a3a", stroke: "#0b0b0b", "stroke-width": 5 }, grp);
    tl.fromTo(c, { scale: 0, svgOrigin: `${cx + dx} ${cy}` }, { scale: 1, duration: .3, ease: "back.out(2)" }, t + .2 + (dx + 90) / 900); return c; });
  return { grp, L };
}
const COL = ["#ff3b47", "#ffb21f", "#2ee66b"];
function lamp(sig, i, t) {      // light lamp i, dim the others
  sig.L.forEach((c, k) => { if (k !== i) tl.to(c, { attr: { fill: "#3a3a3a" }, filter: "none", duration: .1 }, t); });
  tl.to(sig.L[i], { attr: { fill: COL[i] }, filter: `drop-shadow(0 0 16px ${COL[i]})`, duration: .12 }, t);
  tl.fromTo(sig.L[i], { scale: 1.25, svgOrigin: `${sig.L[i].getAttribute("cx")} ${sig.L[i].getAttribute("cy")}` }, { scale: 1, duration: .3, ease: "power2.out" }, t);
}
// lane dashes: a dashed road line that wipes in and keeps rolling (the "road" underline)
let laneN = 0;
function lane(x0, x1, y, t, dur, c = "#ffd21f", g = G()) {
  const id = "ln" + (laneN++), cp = el("clipPath", { id }, g), r = el("rect", { x: x0 - 10, y: y - 20, width: 0, height: 40 }, cp);
  const grp = el("g", { "clip-path": `url(#${id})` }, g);
  el("path", { d: `M${x0} ${y} H${x1}`, stroke: "#0b0b0b", "stroke-width": 16, "stroke-linecap": "round", "stroke-dasharray": "44 30" }, grp);
  const p = el("path", { d: `M${x0} ${y} H${x1}`, stroke: c, "stroke-width": 9, "stroke-linecap": "round", "stroke-dasharray": "44 30" }, grp);
  const q = grp.firstChild;
  tl.to(r, { attr: { width: x1 - x0 + 20 }, duration: .45, ease: "power3.out" }, t);
  tl.fromTo([p, q], { attr: { "stroke-dashoffset": 0 } }, { attr: { "stroke-dashoffset": -74 * Math.max(1, Math.round(dur * 2.5)) }, duration: dur, ease: "none" }, t);
  return grp;
}
// full-frame shutter flash
function flash(t) { const f = el("rect", { x: 0, y: 0, width: 1080, height: 1920, fill: "#ffffff", opacity: 0 }, G());
  tl.fromTo(f, { opacity: 0 }, { keyframes: [{ opacity: .85, duration: .04 }, { opacity: 0, duration: .28, ease: "power2.out" }] }, t); return f; }
// helmet, side view facing right, centred on (x, y), scale s
function helmet(x, y, s, t, g = G()) {
  const outer = el("g", {}, g), grp = el("g", { transform: `translate(${x} ${y}) scale(${s})` }, outer);
  const sh = el("path", { d: "M-100 48 C-112 -40 -52 -96 14 -96 C82 -96 116 -46 112 14 L106 56 Q60 66 10 60 L-100 48 Z", fill: "#ffd21f", "fill-opacity": 0 }, grp);
  line("M-100 48 C-112 -40 -52 -96 14 -96 C82 -96 116 -46 112 14 L106 56 Q60 66 10 60 L-100 48 Z", "#fff4d6", 7 / s, grp).forEach(p => draw(p, t, .6));
  line("M12 -22 L110 -22 L108 26 L34 26 Q12 26 12 4 Z", "#fff4d6", 6 / s, grp).forEach(p => draw(p, t + .35, .4));
  line("M-84 -6 C-64 -66 -6 -80 40 -78", "#ffd21f", 7 / s, grp).forEach(p => draw(p, t + .5, .35));
  tl.to(sh, { attr: { "fill-opacity": .22 }, duration: .3 }, t + .55);
  return outer;
}
// red "no" sign: circle + slash
function noSign(x, y, r, t, g = G()) {
  const grp = el("g", {}, g);
  draw(line(`M${x} ${y - r} A${r} ${r} 0 1 1 ${x - .01} ${y - r}`, "#ff3b47", 14, grp), t, .3, "power3.out");
  draw(line(`M${x - r * .7} ${y - r * .7} L${x + r * .7} ${y + r * .7}`, "#ff3b47", 14, grp), t + .22, .15, "power3.out");
  return grp;
}
// challan slip (receipt with a zigzag tear): cream paper, red header, grey lines
function slip(x, y, rot, g = G()) {
  const outer = el("g", {}, g), grp = el("g", { transform: `translate(${x} ${y}) rotate(${rot})` }, outer);
  let z = "M-115 -70 H115 V60"; for (let k = 0; k < 10; k++) z += ` L${115 - k * 23 - 11.5} 72 L${115 - (k + 1) * 23} 60`; z += " Z";
  el("path", { d: z, fill: "#fff4d6", stroke: "#0b0b0b", "stroke-width": 6, "stroke-linejoin": "round" }, grp);
  el("rect", { x: -115, y: -70, width: 230, height: 38, fill: "#ff3b47", stroke: "#0b0b0b", "stroke-width": 6 }, grp);
  const tx = el("text", { x: 0, y: -42, "text-anchor": "middle", "font-family": "Spartan", "font-size": 24, fill: "#fff", "letter-spacing": 3 }, grp); tx.textContent = "E-CHALLAN";
  [[-16, 150], [10, 110], [36, 170]].forEach(([yy, w]) => el("path", { d: `M-95 ${yy} H${-95 + w}`, stroke: "#9a8f78", "stroke-width": 7, "stroke-linecap": "round" }, grp));
  return outer;
}
// feather
function feather(g = G()) {
  const grp = el("g", {}, g);
  const vane = "M8 118 C-40 60 -46 -40 52 -118 C64 -40 46 50 8 118 Z";
  el("path", { d: vane, fill: "#fff4d6", "fill-opacity": .9, stroke: "#0b0b0b", "stroke-width": 9 }, grp);
  el("path", { d: vane, fill: "none", stroke: "#fff4d6", "stroke-width": 3 }, grp);
  el("path", { d: "M2 150 C14 60 30 -30 52 -118", fill: "none", stroke: "#0b0b0b", "stroke-width": 6, "stroke-linecap": "round" }, grp);
  for (let k = 0; k < 6; k++) { const yy = 80 - k * 34; el("path", { d: `M${10 + k * 6} ${yy} l${-30 + k * 2} -22 M${12 + k * 6} ${yy} l${26 - k * 2} -26`, stroke: "#9a8f78", "stroke-width": 3, "stroke-linecap": "round" }, grp); }
  return grp;
}
// heavy weight with a handle
function weight(g = G()) {
  const grp = el("g", {}, g);
  el("path", { d: "M-40 -46 C-40 -112 40 -112 40 -46", fill: "none", stroke: "#0b0b0b", "stroke-width": 28, "stroke-linecap": "round" }, grp);
  el("path", { d: "M-40 -46 C-40 -112 40 -112 40 -46", fill: "none", stroke: "#4a4a4a", "stroke-width": 16, "stroke-linecap": "round" }, grp);
  el("path", { d: "M-110 80 L-70 -46 H70 L110 80 Z", fill: "#3a3a3a", stroke: "#0b0b0b", "stroke-width": 8, "stroke-linejoin": "round" }, grp);
  const tx = el("text", { x: 0, y: 46, "text-anchor": "middle", "font-family": "SpartanBlack", "font-size": 64, fill: "#ffd21f" }, grp); tx.textContent = "TON";
  return grp;
}
// gold rupee coin
function coin(x, y, r, g = G()) {
  const grp = el("g", {}, g);
  el("circle", { cx: x, cy: y, r, fill: "#ffd21f", stroke: "#0b0b0b", "stroke-width": 6 }, grp);
  el("circle", { cx: x, cy: y, r: r * .74, fill: "none", stroke: "#b5791a", "stroke-width": 4 }, grp);
  const tx = el("text", { x, y: y + r * .36, "text-anchor": "middle", "font-family": "Nirmala UI, Segoe UI, sans-serif", "font-weight": 800, "font-size": r * 1.05, fill: "#8a5a10" }, grp); tx.textContent = "₹";
  return grp;
}
// shield with tick
function shield(x, y, s, t, g = G()) {
  const grp = el("g", { transform: `translate(${x} ${y}) scale(${s})` }, g);
  const d = "M0 -80 L70 -55 V0 C70 50 35 80 0 95 C-35 80 -70 50 -70 0 V-55 Z";
  const f = el("path", { d, fill: "#2ee66b", "fill-opacity": 0 }, grp);
  line(d, "#fff4d6", 7 / s, grp).forEach(p => draw(p, t, .45));
  tl.to(f, { attr: { "fill-opacity": .35 }, duration: .25 }, t + .35);
  line("M-30 5 L-8 30 L36 -22", "#2ee66b", 12 / s, grp).forEach(p => draw(p, t + .4, .25, "power3.out"));
  return grp;
}
"""
CSS2 = """.c { left: 0; width: 1080px; text-align: center; } .abs { white-space: nowrap; }
.red { color: #ff3b47 !important; } .cream { color: #fff4d6 !important; } .grn { color: #2ee66b !important; }"""


def page(body, script, dur):
    return pb.page(body, FX + script, dur).replace("</style>", CSS2 + "</style>", 1)


def fit(text, kind, size, maxw=940):
    while tw(text, kind, size) > maxw and size > 20:
        size -= 2
    return size


def mk(gid, body, script):
    """Map @S(src) to clip-relative timeline seconds, @D to the duration."""
    g = GX[gid]; s0 = g["start"] / 30; d = (g["end"] - g["start"]) / 30
    end = min(d, (OUTRO - 2 - g["start"]) / 30)
    sc = re.sub(r"@S\(([\d.]+)\)", lambda m: f"{max(0.0, tl(float(m.group(1))) / 30 - s0):.3f}", script)
    sc = sc.replace("@OUT", f"{end - .2:.2f}")
    return gid, page(body, sc, d), d


def line_div(i, kind, text, top, size, cls="", left=None):
    w = tw(text, kind, size)
    return f'<div class="abs {kind} {cls}" id="{i}" style="left:{cx(w) if left is None else left}px;top:{top}px;font-size:{size}px">{text}</div>', w


def p1():
    # "These days traffic police mostly aren't stopping people on the road for challans" -- signal goes red, amber, green
    a, _ = line_div("a", "caps", "These days, traffic police", 412, fit("These days, traffic police", "caps", 44))
    sb = fit("DON'T STOP YOU", "big", 116); b, wb = line_div("b", "big", "DON'T STOP YOU", 470, sb, "cream")
    c, _ = line_div("c", "en", "on the road for a challan", 606, 66)
    s = """const sig = signal(540, 296, @S(6.70));
lamp(sig, 0, @S(7.25)); wipe("#a", @S(7.25), .45);
lamp(sig, 1, @S(8.75)); rise("#b", @S(8.75), .45); pop("#b", @S(9.30));
wipe("#c", @S(10.10), .5); lane(%d, %d, 712, @S(10.20), 1.2);
lamp(sig, 2, @S(10.85)); pop("#b", @S(10.85));
out(["#a", "#b", "#c", "#g"], @OUT);""" % (cx(wb), cx(wb) + round(wb))
    return mk("P1_Roadside", a + b + c, s)


def p2():
    # CCTV viewfinder over the city-road B-roll: REC, reticle locks on, flash on "photo", e-challan lands on a phone
    body = """<div class="abs caps red" id="rec" style="left:150px;top:318px;font-size:40px">REC</div>
<div class="abs caps" id="cam" style="left:640px;top:318px;font-size:34px">HYD CAM 07</div>
<div class="abs big" id="clk" style="left:0;width:1080px;text-align:center;top:540px;font-size:150px">CLICK.</div>
<div class="abs en" id="jp" style="left:0;width:1080px;text-align:center;top:700px;font-size:62px;color:#fff4d6">just one camera photo</div>
<div class="abs" id="ph" style="left:640px;top:1180px;width:260px;height:440px">
 <svg width="260" height="440" style="position:absolute;left:0;top:0;overflow:visible"><rect x="6" y="6" width="248" height="428" rx="38" fill="#101418" stroke="#0b0b0b" stroke-width="12"/>
 <rect x="6" y="6" width="248" height="428" rx="38" fill="none" stroke="#fff4d6" stroke-width="5"/><rect x="100" y="22" width="60" height="10" rx="5" fill="#fff4d6"/>
 <rect id="nt" x="22" y="70" width="216" height="150" rx="18" fill="#fff4d6"/><rect x="22" y="70" width="216" height="40" rx="18" fill="#ff3b47"/><rect x="22" y="92" width="216" height="18" fill="#ff3b47"/></svg>
 <div class="abs" style="left:22px;top:76px;width:216px;text-align:center;font:800 24px Spartan;letter-spacing:.12em;color:#fff">E-CHALLAN</div>
 <div class="abs" style="left:22px;top:124px;width:216px;text-align:center;font:800 26px Spartan;color:#0b0b0b">No helmet</div>
 <div class="abs" style="left:22px;top:160px;width:216px;text-align:center;font:italic 700 19px LucidaFaxDI;color:#8a1a22">sent to your phone</div>
</div>"""
    s = """// viewfinder corners
const B = [[110, 300, 1, 1], [970, 300, -1, 1], [110, 1180, 1, -1], [970, 1180, -1, -1]];
B.forEach(([x, y, sx, sy], k) => draw(line(`M${x} ${y + 70 * sy} V${y} H${x + 70 * sx}`, "#fff4d6", 7), @S(11.25) + k * .05, .35));
const dot = el("circle", { cx: 126, cy: 342, r: 14, fill: "#ff3b47" }, G());
popIn(dot, 126, 342, @S(11.30)); wipe("#rec", @S(11.32), .3); wipe("#cam", @S(11.40), .35);
tl.to(dot, { opacity: .15, duration: .35, repeat: 7, yoyo: true, ease: "steps(1)" }, @S(11.8));
// reticle sweeps and locks
const ret = el("g", {}, G());
[[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(([sx, sy]) => line(`M${sx * 95} ${sy * 55} V${sy * 95} H${sx * 55}`, "#ffd21f", 7, ret).forEach(p => p.setAttribute("stroke-dashoffset", 0)));
line("M-20 0 H20 M0 -20 V20", "#ffd21f", 4, ret).forEach(p => p.setAttribute("stroke-dashoffset", 0));
tl.fromTo(ret, { opacity: 0, x: 300, y: 980, scale: 1.6, svgOrigin: "0 0" }, { opacity: 1, x: 430, y: 1060, scale: 1.3, duration: .35, ease: "power2.out" }, @S(12.10));
tl.to(ret, { x: 650, y: 1120, duration: .7, ease: "sine.inOut" }, @S(12.45));
tl.to(ret, { x: 560, y: 1100, scale: 1, duration: .35, ease: "back.out(2.5)" }, @S(13.15));
tl.to(ret.querySelectorAll("path"), { attr: { stroke: "#ff3b47" }, duration: .08 }, @S(13.50));
pop(ret, @S(13.50));
flash(@S(13.85));
rise("#clk", @S(13.87), .3); shake("#clk", @S(14.05), 8);
wipe("#jp", @S(14.05), .45);
gsap.set("#ph", { opacity: 0 }); tl.fromTo("#ph", { y: 520, opacity: 1 }, { y: 0, duration: .55, ease: "expo.out", immediateRender: false }, @S(14.55));
tl.fromTo("#ph", { rotation: 0 }, { keyframes: [{ rotation: -4, duration: .06 }, { rotation: 4, duration: .06 }, { rotation: -3, duration: .06 }, { rotation: 0, duration: .06 }] }, @S(15.05));
out(["#rec", "#cam", "#clk", "#jp", "#ph", "#g"], @OUT);"""
    return mk("P2_Camera", body, s)


def p3():
    # "Despite this, people still don't wear helmets" -- helmet draws itself, then the red no-sign
    a, _ = line_div("a", "caps", "And still, people skip the", 1170, fit("And still, people skip the", "caps", 44))
    sb = fit("HELMET", "big", 170); b, wb = line_div("b", "big", "HELMET", 1222, sb, "cream")
    s = """wipe("#a", @S(17.60), .45); rise("#b", @S(17.95), .4);
tl.to("#b", { color: "#ff3b47", duration: .1 }, @S(18.45));
draw(line("M%d 1300 L%d 1276", "#ff3b47", 14), @S(18.45), .2, "power3.out");
shake(["#b", "#g"], @S(18.62), 10);
out(["#a", "#b", "#g"], @OUT);""" % (cx(wb) - 16, cx(wb) + round(wb) + 16)
    return mk("P3_NoHelmet", a + b, s)


def p4():
    # "and when the challans pile up, they panic later"
    sb = fit("CHALLANS PILE UP", "big", 112); b, wb = line_div("b", "big", "CHALLANS PILE UP", 536, sb, "cream")
    c, _ = line_div("c", "en", "...then the panic starts", 648, 62, "red")
    s = """const P = [[540, 432, -6], [520, 402, 5], [560, 372, -3], [530, 342, 7], [548, 312, -5]];
P.forEach(([x, y, r], k) => { const sl = slip(x, y, r); const t = @S(20.25) + k * .2;
  tl.fromTo(sl, { y: -700, opacity: 1 }, { y: 0, duration: .32, ease: "power3.in" }, t);
  tl.fromTo(sl, { scaleY: 1 }, { keyframes: [{ scaleY: .9, duration: .05 }, { scaleY: 1, duration: .12 }], svgOrigin: `${x} ${y + 70}` }, t + .32); });
rise("#b", @S(20.55), .4);
wipe("#c", @S(21.55), .45);
shake(["#b", "#c", "#g"], @S(21.95), 12); shake(["#b", "#c", "#g"], @S(22.25), 8);
out(["#b", "#c", "#g"], @OUT);"""
    return mk("P4_PileUp", b + c, s)


def p5():
    # "What's the stubbornness about not wearing a helmet?"
    body = """<div class="abs big" id="w" style="left:0;width:1080px;text-align:center;top:300px;font-size:250px">WHY<span id="q" style="display:inline-block">?</span></div>"""
    e, _ = line_div("e", "en", "so stubborn", 580, 84, "cream")
    sc = fit("about the helmet?", "caps", 50); c, wc = line_div("c", "caps", "about the helmet?", 696, sc)
    s = """rise("#w", @S(26.10), .45);
tl.fromTo("#q", { rotation: -24, transformOrigin: "50%% 90%%" }, { rotation: 14, duration: .5, ease: "sine.inOut", repeat: 3, yoyo: true }, @S(26.35));
wipe("#e", @S(26.70), .45);
wipe("#c", @S(27.12), .45); lane(%d, %d, 772, @S(27.30), 1.0);
pop("#w", @S(27.40));
out(["#w", "#e", "#c", "#g"], @OUT);""" % (cx(wc), cx(wc) + round(wc))
    return mk("P5_Why", body + e + c, s)


def p6():
    # "One, it's your safety, and you save money too" -- two rows land on "safety" and "paise"
    a, _ = line_div("a", "caps", "One helmet. Two wins.", 262, 44)
    s1 = fit("YOUR SAFETY", "big", 104, 700); s2 = fit("YOUR MONEY", "big", 104, 700)
    w1, w2 = tw("YOUR SAFETY", "big", s1), tw("YOUR MONEY", "big", s2)
    g = cx(150 + 30 + max(w1, w2))
    body = f"""<div class="abs big cream" id="r1" style="left:{g + 180}px;top:376px;font-size:{s1}px">YOUR SAFETY</div>
<div class="abs big" id="r2" style="left:{g + 180}px;top:556px;font-size:{s2}px">YOUR MONEY</div>"""
    s = """wipe("#a", @S(28.40), .4);
shield(%d, 430, 1, @S(29.00)); rise("#r1", @S(29.16), .4); pop("#r1", @S(29.55));
const cn = coin(%d, 612, 62);
tl.fromTo(cn, { scaleX: 0, svgOrigin: "%d 612" }, { scaleX: 1, duration: .5, ease: "back.out(2)" }, @S(30.30));
tl.to(cn, { scaleX: -1, duration: .25, ease: "power2.inOut", yoyo: true, repeat: 1, svgOrigin: "%d 612" }, @S(30.90));
rise("#r2", @S(30.42), .4); pop("#r2", @S(30.95));
out(["#a", "#r1", "#r2", "#g"], @OUT);""" % (g + 75, g + 75, g + 75, g + 75)
    return mk("P6_SafetyMoney", a + body, s)


def p7():
    # "Taking everything lightly, and worrying later" -- a feather floats down, a weight drops on it
    e, _ = line_div("e", "en", "Taking everything lightly...", 640, fit("Taking everything lightly...", "en", 74))
    sb = fit("REGRET LATER", "big", 130); b, wb = line_div("b", "big", "REGRET LATER", 610, sb, "red")
    s = """const f = feather(); const fw = el("g", {}, G()); fw.appendChild(f);
tl.fromTo(fw, { x: 330, y: 240, rotation: -25, svgOrigin: "0 0", opacity: 1 }, { x: 600, y: 470, rotation: 20, duration: 1.6, ease: "sine.inOut" }, @S(33.96));
tl.fromTo(f, { x: -30 }, { x: 30, duration: .4, ease: "sine.inOut", repeat: 3, yoyo: true }, @S(33.96));
wipe("#e", @S(34.20), .55);
const wg = el("g", {}, G()); wg.appendChild(weight());
tl.fromTo(wg, { x: 600, y: -260, opacity: 1 }, { x: 600, y: 470, duration: .34, ease: "power4.in" }, @S(35.45));
tl.to(fw, { scaleY: .12, svgOrigin: "600 560", duration: .08 }, @S(35.79));
tl.to("#e", { opacity: 0, duration: .08 }, @S(35.79));
shake(["#g"], @S(35.80), 16);
rise("#b", @S(35.84), .3); shake("#b", @S(36.10), 9);
out(["#b", "#g"], @OUT);"""
    return mk("P7_Light", e + b, s)


def p8():
    # "Prices are already so high" -- a price chart shoots up over the city at sunset
    body = """<div class="abs big" id="b" style="left:0;width:1080px;text-align:center;top:760px;font-size:170px">PRICES</div>"""
    c, _ = line_div("c", "caps", "are already sky-high", 948, 50, "cream")
    s = """draw(line("M200 300 V720 H900", "#fff4d6", 6), @S(38.72), .4);
const up = line("M220 680 L360 610 L470 640 L610 500 L720 525 L860 340", "#ff3b47", 11);
draw(up, @S(38.90), .75, "power2.in");
const ah = arrow(860, 340, -55, "#ff3b47"); ah.setAttribute("stroke-width", 11);
popIn(ah, 860, 340, @S(39.62), .25);
rise("#b", @S(39.10), .4); pop("#b", @S(39.70));
wipe("#c", @S(39.40), .45);
out(["#b", "#c", "#g"], @OUT);"""
    return mk("P8_Expensive", body + c, s)


def p9():
    # "Save whatever money you can -- it helps your family" -- coins fill a jar, the jar becomes a home
    sb = fit("SAVE EVERY RUPEE", "big", 108); b, wb = line_div("b", "big", "SAVE EVERY RUPEE", 640, sb, "cream")
    e, _ = line_div("e", "en", "for your family", 640, 96)
    s = """const J = el("g", {}, G());
const JAR = "M-80 -120 H80 M-70 -120 V-100 C-112 -84 -116 -50 -116 -10 V110 Q-116 140 -86 140 H86 Q116 140 116 110 V-10 C116 -50 112 -84 70 -100 V-120";
const jcp = el("clipPath", { id: "jc" }, G()); el("path", { d: "M-70 -100 C-112 -84 -116 -50 -116 -10 V110 Q-116 140 -86 140 H86 Q116 140 116 110 V-10 C116 -50 112 -84 70 -100 Z", transform: "translate(540 440)" }, jcp);
const lvl = el("rect", { x: 420, y: 330, width: 240, height: 260, fill: "#ffd21f", "fill-opacity": .55, "clip-path": "url(#jc)" }, J);
tl.set(lvl, { scaleY: 0, svgOrigin: "540 580" }, 0);
const jl = el("g", { transform: "translate(540 440)" }, J); line(JAR, "#fff4d6", 7, jl).forEach(p => draw(p, @S(40.32), .55));
[40.85, 41.30, 41.90, 42.35].forEach((t, k) => { const c = coin(540 + (k % 2 ? 22 : -22), 300, 38, J);
  tl.fromTo(c, { y: -420, opacity: 1 }, { y: 200 - k * 34, duration: .34, ease: "power3.in" }, (t - 40.30));
  tl.to(lvl, { scaleY: (k + 1) * .22, duration: .25, ease: "power2.out" }, (t - 40.30) + .34); });
rise("#b", @S(41.00), .45);
pop("#b", @S(42.40));
// the savings become a home
tl.to(J, { scale: .2, opacity: 0, svgOrigin: "540 470", duration: .3, ease: "power3.in" }, @S(43.10));
tl.to("#b", { opacity: 0, y: -16, duration: .2 }, @S(43.10));
const H = el("g", { transform: "translate(540 470)" }, G());
line("M-150 0 L0 -140 L150 0 M-118 -26 V140 H118 V-26", "#fff4d6", 8, H).forEach(p => draw(p, @S(43.25), .5));
[[-48, 26, 22], [48, 26, 22], [0, 66, 16]].forEach(([x, y, r], k) => {
  const hd = el("circle", { cx: x, cy: y, r, fill: "#ffd21f", stroke: "#0b0b0b", "stroke-width": 5 }, H);
  const bd = el("path", { d: `M${x - r * 1.6} 140 Q${x - r * 1.6} ${y + r * 1.6} ${x} ${y + r * 1.6} Q${x + r * 1.6} ${y + r * 1.6} ${x + r * 1.6} 140`, fill: "#ffd21f", stroke: "#0b0b0b", "stroke-width": 5 }, H);
  popIn([hd, bd], 540 + x, 470 + y, @S(43.55) + k * .1, .35); });
const ht = el("path", { d: "M0 -150 C-12 -172 -44 -168 -44 -142 C-44 -118 -14 -104 0 -88 C14 -104 44 -118 44 -142 C44 -168 12 -172 0 -150 Z", fill: "#ff3b47", stroke: "#0b0b0b", "stroke-width": 5 }, H);
popIn(ht, 540, 350, @S(43.95), .45);
tl.fromTo(ht, { scale: 1 }, { scale: 1.15, duration: .25, repeat: 3, yoyo: true, ease: "sine.inOut", svgOrigin: "540 350", immediateRender: false }, @S(44.40));
wipe("#e", @S(43.60), .5);
out(["#e", "#g"], @OUT);"""
    return mk("P9_Family", b + e, s)


ALL = (p1, p2, p3, p4, p5, p6, p7, p8, p9)

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    render = "--render" in sys.argv
    out = {}
    for fn in ALL:
        gid, html, dur = fn()
        if args and gid not in args:
            continue
        os.makedirs(f'videos/img0357/popups/{gid}', exist_ok=True)
        open(f'videos/img0357/popups/{gid}/index.html', 'w', encoding='utf-8').write(html)
        print(gid, round(dur, 2), "s", len(html) // 1024, "KB")
        if render:
            from lumen_call import call, rpc
            rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
            txt = lambda r: r["content"][0]["text"]
            done = json.load(open(W + 'popups.json')) if os.path.exists(W + 'popups.json') else {}
            r = json.loads(txt(call("render_hyperframes_html", {"html": html, "name": gid, "duration_seconds": round(dur, 3), "place": False, "wait_seconds": 15})))
            t0 = time.time()
            while str(r.get("status")) not in ("done", "completed", "error", "failed") and time.time() - t0 < 400:
                j = r.get("id") or r.get("job_id") or r.get("job", {}).get("id")
                r = json.loads(txt(call("get_job", {"job_id": j, "wait_seconds": 15})))
            print(gid, str(r)[:200], flush=True)
            if r.get("asset_ids"):
                done[gid] = r["asset_ids"][0]
                json.dump(done, open(W + 'popups.json', 'w'), indent=1)
