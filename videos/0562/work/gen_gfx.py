"""Reel 0562 "thakna mana hai" graphics -> HyperFrames projects (timeline seconds, 1384 f @30 = footage; the outro covers after):
  gfx/popups  FRONT layer. House look (white Fraunces, black outline, gold italic key words, layered letter shadow, NO plate/scrim).
              Colour (user 2026-11-15: "you only use white and yellow, use different colors like red"): gold = the hero / the goal,
              RED = the excuse or the warning, GREEN = the action. White stays the base.
              Motion (user 2026-11-15: "dynamic while staying professional"): focus pulls, SLAMS on the hero line, side-ins on the desk,
              a strike-through, gold rules that draw, growing bars (8 h vs 12-15 h), real-photo stills (dumbbell, wall clock).
              Two bands (user: "add motion graphics above abid and below him too"): TOP y 262-560 above his head, DESK y 1340-1600.
  gfx/behind  BEHIND layer (under the presenter cutout): AAM? / KHAAS in the hook, GOALS. Three only.
Seated desk shot at NATIVE framing (no punch-ins): hair starts y ~600, face y 650-900, desk from y 1300; logo top right.
No captions track: every spoken line is carried by a pop-up.
Rules: nothing animates within 6 f of a VISIBLE footage cut or inside a crash-zoom window.
Usage (repo root): python -X utf8 videos/0562/work/gen_gfx.py"""
import base64, io, json, os, sys
sys.path.insert(0, 'scripts')
import editorial_mg as E
from editorial_mg import label, fit, tw
from PIL import Image

R = 'videos/0562'; END = 1384; DUR = END / 30
CUTS = [21, 57, 169, 296, 400, 413, 497, 692, 851, 957, 1023, 1094, 1147, 1212, 1279]
HIDDEN = [400, 413, 957, 1023, 1212, 1279]          # these sit inside an opaque B-roll: type may move there
ZT = [(c - 5, c + 6) for c in CUTS if c not in HIDDEN]   # crash-zoom windows

SH = "0 3px 4px rgba(0,0,0,.7), 0 8px 20px rgba(0,0,0,.55), 0 18px 46px rgba(0,0,0,.45)"
CSS = f"""
.grp {{ position: absolute; inset: 0; transform-origin: 540px 440px; }}
.cl {{ position: absolute; white-space: nowrap; line-height: 1.38; }}
.cl .w {{ display: inline-block; opacity: 0; will-change: transform, filter, opacity; }}
.cl .gi {{ display: inline-block; }}
.cl.h, .cl.hi {{ color: #FFFFFF; font-weight: 760; -webkit-text-stroke: 10px #000; paint-order: stroke fill;
  stroke-linejoin: round; text-shadow: {SH}; letter-spacing: -0.005em; opacity: 1; }}
.cl.hi, .cl .g {{ color: #F4C430; }}
.cl.rd, .cl .r {{ color: #FF4438; }}
.cl.gn, .cl .e {{ color: #4BE08A; }}
.rul.rd, .strk.rd {{ background: #FF4438; }} .rul.gn {{ background: #4BE08A; }}
.cl.hi {{ font-family: EdSerifI, serif; font-style: italic; font-weight: 720; }}
.cl.big {{ line-height: 1; -webkit-text-stroke: 14px #000; }}
.cl.l {{ text-align: left; }}
.lab {{ color: #FFFFFF; font-weight: 800; opacity: 1; letter-spacing: .16em; -webkit-text-stroke: 7px #000; paint-order: stroke fill;
  text-shadow: {SH}; }}
.lab .g {{ color: #F4C430; }} .lab .r {{ color: #FF4438; }} .lab .e {{ color: #4BE08A; }}
.st {{ position: absolute; opacity: 0; will-change: transform, filter, opacity; }}
.strk {{ position: absolute; height: 9px; border-radius: 5px; background: #fff; box-shadow: 0 0 0 4px #000, 0 6px 14px rgba(0,0,0,.5);
  transform-origin: left center; opacity: 0; }}
.rul {{ position: absolute; height: 5px; border-radius: 3px; background: #F4C430; box-shadow: 0 0 0 3px #000, 0 6px 16px rgba(0,0,0,.5); opacity: 0; }}
.bar {{ position: absolute; height: 24px; border-radius: 12px; background: #fff; box-shadow: 0 0 0 5px #000, 0 10px 24px rgba(0,0,0,.55);
  transform-origin: left center; opacity: 0; }}
.bar.gd {{ background: linear-gradient(90deg, #2FC873, #6BF0A4); }} .bar.rb {{ background: #FF4438; }}
.st img {{ display: block; width: 100%; filter: drop-shadow(0 10px 12px rgba(0,0,0,.55)) drop-shadow(0 26px 40px rgba(0,0,0,.4)); }}
"""
JS0 = """
const CIN = "expo.out";
// focus pull: each word racks from a soft, slightly large blur into place, one after the other
const focusIn = (s, t, d = .8, st = .09) => tl.fromTo(`${s} .w`, { opacity: 0, filter: "blur(22px)", scale: 1.18, y: 26 },
  { opacity: 1, filter: "blur(0px)", scale: 1, y: 0, duration: d, ease: CIN, stagger: st }, t);
// slam: the hero line lands from large, fast, and settles (no bounce)
const slamIn = (s, t, d = .42, st = .06) => tl.fromTo(`${s} .w`, { opacity: 0, filter: "blur(16px)", scale: 1.7, y: 0 },
  { opacity: 1, filter: "blur(0px)", scale: 1, duration: d, ease: "power4.out", stagger: st }, t);
// side-in: desk lines slide in from the left, word by word
const sideIn = (s, t, d = .5, st = .05) => tl.fromTo(`${s} .w`, { opacity: 0, filter: "blur(12px)", x: -70 },
  { opacity: 1, filter: "blur(0px)", x: 0, duration: d, ease: "expo.out", stagger: st }, t);
// gold rule: draws from its centre under a hero line
const rulIn = (s, t, d = .6) => tl.fromTo(s, { opacity: 1, scaleX: 0 }, { scaleX: 1, duration: d, ease: "power3.inOut" }, t);
// exit: the words breathe out of focus
const focusOut = (sels, t, d = .36) => tl.to(sels.map((s) => `${s} .w`).join(","), { opacity: 0, filter: "blur(18px)", scale: 1.06, duration: d, ease: EX }, t);
const lab = (s, t, d = .6) => tl.fromTo(s, { opacity: 0, y: 16, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: d, ease: SUP }, t);
const labOut = (s, t) => tl.to(s, { opacity: 0, filter: "blur(8px)", duration: .3, ease: EX }, t);
// slow camera push on the type for the whole hold
const drift = (s, t, d, k = 1.05) => tl.fromTo(s, { scale: 1 }, { scale: k, duration: d, ease: "none", immediateRender: false }, t);
// glint: the gold word catches the light once
const glint = (s, t, d = .9) => tl.fromTo(`${s} .gi`, { filter: "brightness(2.3)" }, { filter: "brightness(1)", duration: d, ease: SUP, immediateRender: false }, t);
// real-photo still: racks into focus and settles, then breathes out with the type
const stillIn = (s, t, d = .8) => tl.fromTo(s, { opacity: 0, filter: "blur(18px)", scale: 1.16, y: 22 }, { opacity: 1, filter: "blur(0px)", scale: 1, y: 0, duration: d, ease: CIN }, t);
const stillOut = (s, t, d = .36) => tl.to(s, { opacity: 0, filter: "blur(14px)", scale: 1.05, duration: d, ease: EX }, t);
// anamorphic streak: a thin horizontal gold flare that flashes across a line and stretches away
let _fl = 0;
const flare = (y, t, w = 560, c = "#F4C430", h = "#FFF6D8") => { const id = "fl" + (_fl++), gr = el("linearGradient", { id, x1: 0, x2: 1, y1: 0, y2: 0 }, DEFS());
  [[0, c, 0], [.32, c, .55], [.5, h, 1], [.68, c, .55], [1, c, 0]].forEach(([o, c, a]) =>
    el("stop", { offset: o, "stop-color": c, "stop-opacity": a }, gr));
  [[9, 7], [2.5, 0]].forEach(([ry, bl]) => { const e = el("ellipse", { cx: 540, cy: y, rx: w, ry, fill: `url(#${id})`, opacity: 0, style: `filter: blur(${bl}px)` }, G());
    tl.fromTo(e, { opacity: 0, scaleX: .08, svgOrigin: `540 ${y}` }, { opacity: .95, scaleX: 1, duration: .2, ease: "power3.out", immediateRender: false }, t);
    tl.to(e, { opacity: 0, scaleX: 1.3, duration: .6, ease: "power2.out" }, t + .2); }); };
"""

ANIMS = []          # (t, d, what) for the cut check
GRP = {}            # group id -> html


def cl(i, kind, text, top, size, extra="", left=None):
    """One line of words; *word* = gold. kind 'h' white serif / 'hi' gold italic. Every word is a focus-pull unit."""
    ws = []
    for w in text.split(" "):
        mk = w[0] if w[0] in "*!+" else (w[-1] if w[-1] in "*!+" else "")                # *gold*  !red!  +green+ (per word or across words)
        g = {"*": " g", "!": " r", "+": " e"}.get(mk, "")
        w = (w.strip("*!+") if g else w).replace("&", "&amp;")
        inner = f'<span class="gi{g}">{w}</span>' if (g or kind == "hi") else w
        ws.append(f'<span class="w">{inner}</span>')
    pos, st = ("c", "") if left is None else ("l", f";left:{left}px")
    return f'<div class="cl {pos} {kind} {extra}" id="{i}" style="top:{top}px;font-size:{size}px{st}">{" ".join(ws)}</div>'


def fz(text, kind, size, maxw=900):
    return fit(text.replace("*", "").replace("!", "").replace("+", ""), kind, size, maxw)


def still(i, name, box, x, y, w, fade_top=0):
    """A real-photo cut-out (gfx/stills/<name>.png, crop box in fractions), w px wide at (x, y). Returns (html, height px)."""
    im = Image.open(f'{R}/gfx/stills/{name}.png').convert("RGBA")
    W0, H0 = im.size; im = im.crop((int(box[0] * W0), int(box[1] * H0), int(box[2] * W0), int(box[3] * H0)))
    im = im.resize((w * 2, round(im.height * w * 2 / im.width)), Image.LANCZOS)
    if fade_top:                                    # a cropped ribbon/arm fades out instead of ending on a hard edge
        al = im.getchannel("A"); n = int(im.height * fade_top)
        ramp = Image.new("L", (1, im.height), 255); ramp.putdata([min(255, int(255 * (yy / n) ** 1.5)) if yy < n else 255 for yy in range(im.height)])
        from PIL import ImageChops
        im.putalpha(ImageChops.multiply(al, ramp.resize(im.size)))
    buf = io.BytesIO(); im.save(buf, "PNG")
    src = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
    return f'<div class="st" id="{i}" style="left:{x}px;top:{y}px;width:{w}px"><img src="{src}"></div>', im.height // 2


J = []
a = lambda t, d, what, js: (ANIMS.append((t, d, what)), J.append(js))[1]
fin = lambda s, t, n, d=.8, st=.09: a(t, d + st * (n - 1), s, f'focusIn("{s}", {t}, {d}, {st});')
fout = lambda sels, t: a(t, .36, sels[0] + " out", f'focusOut({json.dumps(sels)}, {t});')
labin = lambda s, t: a(t, .6, s, f'lab("{s}", {t});')
labout = lambda s, t: a(t, .3, s + " out", f'labOut("{s}", {t});')
slam = lambda s, t, n, d=.42, st=.06: a(t, d + st * (n - 1), s, f'slamIn("{s}", {t}, {d}, {st});')
side = lambda s, t, n, d=.5, st=.05: a(t, d + st * (n - 1), s, f'sideIn("{s}", {t}, {d}, {st});')
rul = lambda s, t: a(t, .6, s, f'rulIn("{s}", {t});')
rulout = lambda s, t: a(t, .3, s + " out", f'tl.to("{s}", {{ opacity: 0, duration: .3 }}, {t});')
sin = lambda s, t: a(t, .8, s, f'stillIn("{s}", {t});')
sout = lambda s, t: a(t, .36, s + " out", f'stillOut("{s}", {t});')
free = lambda js: J.append(js)     # drift / glint / flare never change what is readable: not cut-checked
F = lambda fr: round(fr / 30, 3)   # frame -> seconds


def group(g, html, t0, t1, k=1.05, origin=None):
    GRP[g] = f'<div class="grp" id="{g}"' + (f' style="transform-origin:{origin}"' if origin else "") + f'>{html}</div>'
    free(f'drift("#{g}", {t0}, {t1 - t0 + .4:.2f}, {k});')


T1, T2 = 262, 392                   # TOP band: two centred lines above his head (hair starts y ~600; the logo ends y 295)
D1, D2 = 1345, 1462                 # DESK band: the wood below him, y 1340-1600 (above the Reels UI)
DO = "540px 1470px"                 # drift origin for desk groups
# ---------------------------------------------------------------- FRONT
# P1 hook 0-57 (giant AAM? / KHAAS behind him, so the type sits on the desk): "Aam hain? Khaas banna chah rahe hain?"
group("p1", cl("p1b", "h", "!Ordinary?!", D1, 104) + cl("p1c", "hi", "Want to be special?", D2, fz("Want to be special?", "hi", 98, 840)), F(2), F(66), 1.04, DO)
slam("#p1b", F(2), 1, .3); side("#p1c", F(29), 4, .5, .05); free(f'glint("#p1c", {F(38)});'); fout(["#p1b", "#p1c"], F(64))
# P2 68-158: "Aaj bahut thak gaya, kal kar leta hoon. Yeh bahut chhoti baat dikhti, lekin"
s2 = fz("“I’ll do it tomorrow.”", "hi", 104)
x1 = 540 + 1.06 * tw("“I’ll do it tomorrow.”", "hi", s2) / 2; x0 = x1 - 1.06 * tw("tomorrow.”", "hi", s2)
group("p2", cl("p2b", "h", "“I’m tired today.", T1, fz("“I’m tired today.", "h", 100)) + cl("p2c", "hi", "I’ll do it tomorrow.”", T2, s2, "rd") +
      f'<div class="strk" id="p2s" style="left:{x0 - 8:.0f}px;top:{T2 + .74 * s2:.0f}px;width:{x1 - x0 + 4:.0f}px"></div>', F(68), F(160))
fin("#p2b", F(68), 3, .5, .06); fin("#p2c", F(92), 4, .5, .06)
a(F(126), .35, "#p2s", f'tl.fromTo("#p2s", {{ scaleX: 0, opacity: 1 }}, {{ scaleX: 1, duration: .35, ease: "power3.inOut" }}, {F(126)});')
group("p2d", label("p2l", 'It looks like a <span class="g">small thing</span>', D1 + 40, 44), F(126), F(160), 1.04, DO)
labin("#p2l", F(128)); fout(["#p2b", "#p2c"], F(148)); labout("#p2l", F(148)); a(F(148), .3, "#p2s out", f'tl.to("#p2s", {{ opacity: 0, duration: .3 }}, {F(148)});')
# P3 177-286 (giant GOALS behind him 177-222): "aap goals achieve nahi kar sakte, agar aap apne aap pe taras khate rahe to"
group("p3", cl("p3b", "h", "You won’t reach your *goals*", D1 + 30, fz("You won’t reach your goals", "h", 80, 840)), F(177), F(288), 1.04, DO)
side("#p3b", F(178), 5, .5, .05); fout(["#p3b"], F(276))
group("p3t", cl("p3c", "h", "if you keep feeling", T1, fz("if you keep feeling", "h", 96)) +
      cl("p3d", "hi", "sorry for yourself.", T2, fz("sorry for yourself.", "hi", 108), "rd") + f'<div class="rul rd" id="p3r" style="left:300px;top:{T2 + 150}px;width:480px"></div>', F(230), F(288))
fin("#p3c", F(230), 4, .5, .06); slam("#p3d", F(256), 3); rul("#p3r", F(262)); free(f'glint("#p3d", {F(266)});')
fout(["#p3c", "#p3d"], F(276)); rulout("#p3r", F(276))
# P4 303-404 (gym B-roll 310-428, face circle lower left): "Gym mein agar aap das ka set maarne ke baad jaan nahi hai"
group("p4", label("p4a", 'In the <span class="g">gym</span>', 222, 40) +
      cl("p4b", "h", "A set of *ten.*", T1 + 10, fz("A set of ten.", "h", 110)) + cl("p4c", "hi", "Nothing left?", T2 + 14, fz("Nothing left?", "hi", 112), "rd"), F(303), F(406))
labin("#p4a", F(304)); fin("#p4b", F(326), 4, .5, .07); slam("#p4c", F(372), 2); fout(["#p4b", "#p4c"], F(400)); labout("#p4a", F(400))
# P5 414-490: "to bhi, aur extra do-teen exercises karna, jo bhi karna hai" -> real photo: a dumbbell on the desk
img, ih = still("p5i", "dumbbell", (0, 0, 1, 1), 130, 1352, 250)
group("p5", cl("p5b", "h", "Do it anyway:", T1, fz("Do it anyway:", "h", 100)) + cl("p5c", "hi", "2–3 more.", T2 - 6, 132), F(414), F(492))
fin("#p5b", F(414), 3, .4, .05); slam("#p5c", F(424), 2); free(f'flare({T2 + 86}, {F(424)});'); free(f'glint("#p5c", {F(432)});')
group("p5d", img + label("p5l", 'Whatever <span class="g">it takes</span>', 1412, 44, left=420), F(438), F(492), 1.04, DO)
sin("#p5i", F(438)); labin("#p5l", F(446)); fout(["#p5b", "#p5c"], F(477)); sout("#p5i", F(477)); labout("#p5l", F(477))
# P6 505-592: "Waise hi life mein bhi, thak gaye baad bhi aur kaam karna"
group("p6", cl("p6b", "h", "Life is the same:", T1, fz("Life is the same:", "h", 100)) +
      cl("p6c", "hi", "!tired?! Work more.", T2, fz("tired? Work more.", "hi", 110), "gn"), F(505), F(594))
fin("#p6b", F(505), 4, .5, .06); slam("#p6c", F(548), 3); free(f'glint("#p6c", {F(558)});'); fout(["#p6b", "#p6c"], F(590))
# P7 604-674 (wake-up B-roll 606-680): "Neend nahi bhi hui to subah uthna aur kaam karna"
group("p7", cl("p7b", "h", "No !sleep?!", T1, 112) + cl("p7c", "hi", "Get up. Work.", T2 + 8, fz("Get up. Work.", "hi", 120), "gn") +
      f'<div class="rul gn" id="p7r" style="left:320px;top:{T2 + 172}px;width:440px"></div>', F(604), F(676))
fin("#p7b", F(604), 2, .5, .07); slam("#p7c", F(647), 3); rul("#p7r", F(652)); fout(["#p7b", "#p7c"], F(672)); rulout("#p7r", F(672))
# P8 699-838: "Average log agar daily 8 ghante kaam kar rahe hain, to aap daily 12-15 ghante kaam karna"
# top: a real wall clock + the two lines (they swap for "you"); desk: two bars that grow, 8 h against 15 h
img, ih = still("p8i", "wall-clock", (0, 0, 1, 1), 96, 276, 196)
group("p8", img + cl("p8b", "h", "Average people:", T1 + 4, fz("Average people:", "h", 84, 660), left=322) +
      cl("p8c", "hi", "8 hours a day.", T2 - 4, fz("8 hours a day.", "hi", 100, 660), "rd", left=322) +
      cl("p8d", "h", "You?", T1 + 4, 96, left=322) + cl("p8e", "hi", "12–15 hours.", T2 - 4, fz("12–15 hours.", "hi", 112, 660), "gn", left=322), F(699), F(842))
a(F(699), .8, "#p8i", f'tl.fromTo("#p8i", {{ opacity: 0, filter: "blur(16px)", scale: 1.2, rotation: -40 }}, {{ opacity: 1, filter: "blur(0px)", scale: 1, rotation: 0, duration: .8, ease: "expo.out" }}, {F(699)});')
fin("#p8b", F(702), 2, .5, .06); fin("#p8c", F(728), 4, .5, .06); fout(["#p8b", "#p8c"], F(772))
fin("#p8d", F(784), 1, .4); slam("#p8e", F(798), 2); free(f'flare({T2 + 76}, {F(798)}, 480, "#4BE08A", "#E2FFEE");'); free(f'glint("#p8e", {F(806)});')
group("p8g", label("p8la", 'Average · <span class="r">8 hrs</span>', D1 + 4, 38, left=112) + f'<div class="bar rb" id="p8ba" style="left:112px;top:{D1 + 62}px;width:420px"></div>' +
      label("p8lb", 'You · <span class="e">12–15 hrs</span>', D1 + 114, 38, left=112) + f'<div class="bar gd" id="p8bb" style="left:112px;top:{D1 + 172}px;width:790px"></div>', F(716), F(842), 1.03, DO)
labin("#p8la", F(716)); a(F(728), .9, "#p8ba", f'tl.fromTo("#p8ba", {{ scaleX: 0, opacity: 1 }}, {{ scaleX: 1, duration: .9, ease: "power3.out" }}, {F(728)});')
labin("#p8lb", F(786)); a(F(796), 1.1, "#p8bb", f'tl.fromTo("#p8bb", {{ scaleX: 0, opacity: 1 }}, {{ scaleX: 1, duration: 1.1, ease: "power3.out" }}, {F(796)});')
fout(["#p8d", "#p8e"], F(830)); sout("#p8i", F(830)); labout("#p8la", F(830)); labout("#p8lb", F(830))
a(F(830), .3, "bars out", f'tl.to("#p8ba, #p8bb", {{ opacity: 0, duration: .3 }}, {F(830)});')
# P9 859-934 (crowd B-roll 888-938): "to results waise aate hain, warna average hi reh jaate hain zindagi bhar"
group("p9", cl("p9b", "h", "That’s how *results* come.", T1, fz("That’s how results come.", "h", 86)) +
      cl("p9c", "hi", "Or stay average for life.", T2, fz("Or stay average for life.", "hi", 92), "rd"), F(859), F(938))
fin("#p9b", F(859), 4, .5, .06); free(f'glint("#p9b", {F(870)});'); fin("#p9c", F(896), 5, .5, .06); fout(["#p9b", "#p9c"], F(930))
# P10 960-1022 (study B-roll 942-1040): "Padhai bhi kare waqt yehi formula karna"
group("p10", cl("p10b", "h", "Studying?", T1, 112) + cl("p10c", "hi", "Same formula.", T2 + 8, fz("Same formula.", "hi", 118)), F(960), F(1024))
fin("#p10b", F(960), 1, .5); slam("#p10c", F(986), 2); free(f'glint("#p10c", {F(994)});'); fout(["#p10b", "#p10c"], F(1019))
# P11 1034-1077: "Jab tak life mein kuch ban nahi jaate"
group("p11", cl("p11b", "h", "Until you *become*", T1, fz("Until you become", "h", 104)) + cl("p11c", "h", "something,", T2, 104), F(1034), F(1080))
fin("#p11b", F(1034), 3, .5, .06); fin("#p11c", F(1046), 1, .5); free(f'glint("#p11b", {F(1050)});'); fout(["#p11b", "#p11c"], F(1072))
# P12 hero 1101-1156 (holds through the crash zoom at 1147): "tab tak thakna mana hai"
group("p12", cl("p12b", "h", "being tired is", T1, fz("being tired is", "h", 100)) + cl("p12c", "hi", "not allowed.", T2 - 4, fz("not allowed.", "hi", 136), "rd") +
      f'<div class="rul rd" id="p12r" style="left:270px;top:{T2 + 186}px;width:540px"></div>', F(1101), F(1162), 1.06)
fin("#p12b", F(1101), 3, .4, .05); slam("#p12c", F(1115), 2); free(f'flare({T2 + 90}, {F(1115)}, 560, "#FF4438", "#FFD9D4");'); rul("#p12r", F(1119)); free(f'glint("#p12c", {F(1124)});')
group("p12d", label("p12l", 'Thakna <span class="r">mana</span> hai', D1 + 40, 52), F(1118), F(1162), 1.04, DO)
labin("#p12l", F(1120)); fout(["#p12b", "#p12c"], F(1155)); rulout("#p12r", F(1155)); labout("#p12l", F(1155))
# P13 1168-1206: "Kamyabi ko mazaaq to nahi samjhiye"
group("p13", cl("p13b", "h", "Success is", T1, 108) + cl("p13c", "hi", "no joke.", T2, 130), F(1168), F(1210))
fin("#p13b", F(1168), 2, .4, .06); slam("#p13c", F(1178), 2); free(f'glint("#p13c", {F(1186)});'); fout(["#p13b", "#p13c"], F(1204))
# P14 1216-1278 (path B-roll 1196-1296): "Sahi raasta chunna aur us pe chalna"
group("p14", cl("p14b", "h", "Choose the *right path.*", T1, fz("Choose the right path.", "h", 92)) + cl("p14c", "hi", "Then walk it.", T2, fz("Then walk it.", "hi", 116), "gn"), F(1216), F(1282))
fin("#p14b", F(1216), 4, .5, .06); fin("#p14c", F(1250), 3, .5, .07); fout(["#p14b", "#p14c"], F(1278))
# P15 close 1300-end: "Bas yehi aapko apni manzil tak pahuncha deta, ek din" (the outro fades in from 1362)
group("p15", cl("p15b", "h", "This takes you to", T1, fz("This takes you to", "h", 96)) + cl("p15c", "hi", "your destination.", T2 - 2, fz("your destination.", "hi", 120)) +
      f'<div class="rul" id="p15r" style="left:290px;top:{T2 + 176}px;width:500px"></div>', F(1300), DUR, 1.06)
fin("#p15b", F(1300), 4, .5, .06); slam("#p15c", F(1322), 2); free(f'flare({T2 + 82}, {F(1322)});'); rul("#p15r", F(1328)); free(f'glint("#p15c", {F(1332)});')
group("p15d", label("p15l", 'One <span class="g">day</span>', D1 + 40, 56), F(1350), DUR, 1.05, DO)
labin("#p15l", F(1354))
free(f'tl.set({{}}, {{}}, {DUR:.3f});')


def write(dirname, html):
    d = f'{R}/gfx/{dirname}'; os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(html)
    for f in ('hyperframes.json', 'package.json'):
        s = open(f'videos/0424-popups/{f}', encoding='utf-8').read().replace('0424-popups', f'0562-{dirname}')
        open(f'{d}/{f}', 'w', encoding='utf-8').write(s)
    print('wrote', d, len(html) // 1024, 'KB')


write('popups', E.page("".join(GRP.values()), JS0 + "\n".join(J), DUR, CSS))
front = list(ANIMS)

# ---------------------------------------------------------------- BEHIND (under the presenter cutout): the 3D hook words
ANIMS.clear(); J.clear(); GRP.clear()
BCSS = CSS + """
.cl.bh { line-height: 1; -webkit-text-stroke: 16px #000; letter-spacing: .01em; text-align: center; left: 0; width: 1080px; }
"""
BEH = {"hook": (0, 57), "goals": (175, 232)}                     # record frames each cutout clip covers
letters = lambda word, gold: "".join(f'<span class="w"><span class="gi{" g" if gold else ""}">{c}</span></span>' for c in word)
# id, word, gold?, top px, font px, centre x (his head, x 400-610 from y ~600, hides the bottom of the middle letters)
BW = [("b1", "AAM?", False, 452, 270, 540), ("b2", "KHAAS", True, 470, 250, 540), ("b3", "GOALS", True, 470, 250, 540)]
body = "".join(f'<div class="grp" id="{i}g" style="transform-origin:{cx}px {top + size // 2}px"><div class="cl h bh" id="{i}" '
               f'style="top:{top}px;font-size:{size}px;left:{cx - 540}px">{letters(w, g)}</div></div>' for i, w, g, top, size, cx in BW)


def bword(i, t0, t1, hold, din=.55, st=.035, dout=.3):
    J.append(f"""
tl.fromTo("#{i} .w", {{ opacity: 0, filter: "blur(30px)", scale: 1.35 }}, {{ opacity: 1, filter: "blur(0px)", scale: 1, duration: {din}, ease: "expo.out", stagger: {st} }}, {t0});
tl.fromTo("#{i}g", {{ scale: 1 }}, {{ scale: 1.07, duration: {hold}, ease: "none", immediateRender: false }}, {t0});
tl.to("#{i} .w", {{ opacity: 0, filter: "blur(24px)", scale: 1.08, duration: {dout}, ease: "power2.in", stagger: .012 }}, {t1});""")


bword("b1", F(2), F(27), .9, .35, .03, .08); bword("b2", F(29), F(45), .6, .35, .03, .16); bword("b3", F(177), F(220), 1.5)
J.append(f'tl.set({{}}, {{}}, {DUR:.3f});')
write('behind', E.page(body, JS0 + "\n".join(J), DUR, BCSS))

json.dump({"behind": BEH}, open(f'{R}/work/gfx_plan.json', 'w', encoding='utf-8'), indent=1)
bad = 0
for t, d, what in front:
    f0, f1 = t * 30, (t + d) * 30
    if any(f0 < c + 6 and f1 > c - 6 for c in CUTS if c not in HIDDEN) or any(f0 <= b and f1 >= x - 3 for x, b in ZT):
        print(f"WARN {what} animates {t:.2f}-{t + d:.2f}s (frames {f0:.0f}-{f1:.0f}) near a cut"); bad += 1
print("cut check:", "OK" if not bad else f"{bad} warnings")
