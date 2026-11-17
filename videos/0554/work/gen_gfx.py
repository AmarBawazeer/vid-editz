"""Reel 0554 "himmat nahi haarna" graphics -> HyperFrames projects (timeline seconds, 1407 f @30 = footage; the outro covers after):
  gfx/popups  FRONT layer. House look (white Fraunces, black outline, gold italic key words, layered letter shadow, NO plate/scrim),
              cinematic motion set (per-word focus pull, slow push-in drift, anamorphic gold streak on hero beats, glint, blur-out exits)
              + REAL PHOTO stills (rembg cut-outs of Pexels photos, never icons/emoji): gold bangle, medals, trophy.
  gfx/behind  BEHIND layer (under the presenter cutout): the three 3D hook words PARESHAN? / HIMMAT / TARAQQI.
Seated sofa shot, camera layer (make_camera.py): face centre y ~960, hair starts y ~690 (wide) / ~650 (punch); logo top right.
Text band y 290-600. No captions track: every spoken line is carried by a pop-up.
Rules: nothing animates within 6 f of a VISIBLE footage cut or inside a crash-zoom window.
Usage (repo root): python -X utf8 videos/0554/work/gen_gfx.py"""
import base64, io, json, os, sys
sys.path.insert(0, 'scripts')
import editorial_mg as E
from editorial_mg import label, fit, tw
from PIL import Image

R = 'videos/0554'; END = 1407; DUR = END / 30
CUTS = [66, 203, 317, 376, 542, 645, 754, 786, 850, 939, 1058, 1114, 1222, 1304]
HIDDEN = [376, 645, 850, 1304]                       # these sit inside an opaque B-roll: type may move there
ZT = [(61, 72), (537, 548), (934, 945), (1109, 1120)]   # crash-zoom windows

SH = "0 3px 4px rgba(0,0,0,.7), 0 8px 20px rgba(0,0,0,.55), 0 18px 46px rgba(0,0,0,.45)"
CSS = f"""
.grp {{ position: absolute; inset: 0; transform-origin: 540px 440px; }}
.cl {{ position: absolute; white-space: nowrap; line-height: 1.38; }}
.cl .w {{ display: inline-block; opacity: 0; will-change: transform, filter, opacity; }}
.cl .gi {{ display: inline-block; }}
.cl.h, .cl.hi {{ color: #FFFFFF; font-weight: 760; -webkit-text-stroke: 10px #000; paint-order: stroke fill;
  stroke-linejoin: round; text-shadow: {SH}; letter-spacing: -0.005em; opacity: 1; }}
.cl.hi, .cl .g {{ color: #F4C430; }}
.cl.hi {{ font-family: EdSerifI, serif; font-style: italic; font-weight: 720; }}
.cl.big {{ line-height: 1; -webkit-text-stroke: 14px #000; }}
.cl.l {{ text-align: left; }}
.lab {{ color: #FFFFFF; font-weight: 800; opacity: 1; letter-spacing: .16em; -webkit-text-stroke: 7px #000; paint-order: stroke fill;
  text-shadow: {SH}; }}
.lab .g {{ color: #F4C430; }}
.st {{ position: absolute; opacity: 0; will-change: transform, filter, opacity; }}
.st img {{ display: block; width: 100%; filter: drop-shadow(0 10px 12px rgba(0,0,0,.55)) drop-shadow(0 26px 40px rgba(0,0,0,.4)); }}
"""
JS0 = """
const CIN = "expo.out";
// focus pull: each word racks from a soft, slightly large blur into place, one after the other
const focusIn = (s, t, d = .8, st = .09) => tl.fromTo(`${s} .w`, { opacity: 0, filter: "blur(22px)", scale: 1.18, y: 26 },
  { opacity: 1, filter: "blur(0px)", scale: 1, y: 0, duration: d, ease: CIN, stagger: st }, t);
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
const flare = (y, t, w = 560) => { const id = "fl" + (_fl++), gr = el("linearGradient", { id, x1: 0, x2: 1, y1: 0, y2: 0 }, DEFS());
  [[0, "#F4C430", 0], [.32, "#F4C430", .55], [.5, "#FFF6D8", 1], [.68, "#F4C430", .55], [1, "#F4C430", 0]].forEach(([o, c, a]) =>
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
        g = w.startswith("*"); w = w.strip("*").replace("&", "&amp;")
        inner = f'<span class="gi{" g" if g else ""}">{w}</span>' if (g or kind == "hi") else w
        ws.append(f'<span class="w">{inner}</span>')
    pos, st = ("c", "") if left is None else ("l", f";left:{left}px")
    return f'<div class="cl {pos} {kind} {extra}" id="{i}" style="top:{top}px;font-size:{size}px{st}">{" ".join(ws)}</div>'


def fz(text, kind, size, maxw=900):
    return fit(text.replace("*", ""), kind, size, maxw)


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
sin = lambda s, t: a(t, .8, s, f'stillIn("{s}", {t});')
sout = lambda s, t: a(t, .36, s + " out", f'stillOut("{s}", {t});')
free = lambda js: J.append(js)     # drift / glint / flare never change what is readable: not cut-checked
F = lambda fr: round(fr / 30, 3)   # frame -> seconds


def group(g, html, t0, t1, k=1.05):
    GRP[g] = f'<div class="grp" id="{g}">{html}</div>'
    free(f'drift("#{g}", {t0}, {t1 - t0 + .4:.2f}, {k});')


T1, T2 = 292, 436                   # two centred lines
# ---------------------------------------------------------------- FRONT
# P1 hook 0-66 (giant PARESHAN? / HIMMAT behind him): "Pareshan hain? Lekin himmat nahi haarna."
group("p1", cl("p1b", "h", "Going through a *hard* *time?*", 322, fz("Going through a hard time?", "h", 84)) +
      cl("p1c", "hi", "Don’t lose courage.", 310, fz("Don’t lose courage.", "hi", 104)), F(3), F(76))
fin("#p1b", F(3), 5, .5, .05); fout(["#p1b"], F(27)); fin("#p1c", F(39), 3, .5, .06); free(f'glint("#p1c", {F(46)});'); fout(["#p1c"], F(73))
# P2 74-148 (gold-melting B-roll 92-152): "Sab sune hi hain: sone ko aag mein jalna padta"
group("p2", label("p2a", 'You’ve heard <span class="g">this one</span>', 250, 40) +
      cl("p2b", "h", "Gold has to *burn*", T1, fz("Gold has to burn", "h", 112)) +
      cl("p2c", "hi", "in the fire,", T2, fz("in the fire,", "hi", 116)), F(74), F(148))
labin("#p2a", F(82)); fin("#p2b", F(94), 4, .7, .07); fin("#p2c", F(112), 3, .7, .07); free(f'flare(560, {F(112)});'); free(f'glint("#p2c", {F(120)});')
fout(["#p2b", "#p2c"], F(140)); labout("#p2a", F(140))
# P3 156-198: "tab jaake koi achha design banta" -> real photo: an ornate gold bangle
img, ih = still("p3i", "gold-bangle", (0, 0, 1, 1), 300, 250, 480)
group("p3", img + cl("p3b", "h", "before it becomes a *design.*", 250 + ih + 6, fz("before it becomes a design.", "h", 82)), F(156), F(198))
sin("#p3i", F(157)); fin("#p3b", F(166), 5, .6, .05); free(f'glint("#p3b", {F(186)});')
sout("#p3i", F(184)); fout(["#p3b"], F(183))
# P4 209-310 (punch; giant TARAQQI behind him from 252): "waise hi har insaan ko jitti taraqqi karna hai, uske hisaab se"
group("p4", cl("p4b", "h", "The more *success* you want,", 330, fz("The more success you want,", "h", 84)), F(209), F(310))
fin("#p4b", F(210), 5, .7, .06); free(f'glint("#p4b", {F(262)});'); fout(["#p4b"], F(298))
# P5 324-370 (hardship B-roll 326-392): "museebaton ka saamna bhi karna padta"
group("p5", cl("p5b", "h", "the more *hardship*", T1, fz("the more hardship", "h", 112)) +
      cl("p5c", "hi", "you must face.", T2, fz("you must face.", "hi", 116)), F(324), F(372))
fin("#p5b", F(324), 3, .6, .07); fin("#p5c", F(344), 3, .6, .07); free(f'glint("#p5c", {F(352)});')
fout(["#p5b", "#p5c"], F(366))
# P6 396-452: "chhote museebat aaye to koi chhota reward milta" -> real photo: medals. Image left, type right.
img, ih = still("p6i", "medal-hand", (.72, .50, 1, 1), 110, 250, 150, fade_top=.3)
group("p6", img + cl("p6b", "h", "Small trouble,", 300, fz("Small trouble,", "h", 100, 690), left=306) + cl("p6c", "hi", "small reward.", 430, fz("small reward.", "hi", 108, 690), left=306), F(396), F(452))
sin("#p6i", F(396)); fin("#p6b", F(398), 2, .6, .08); fin("#p6c", F(424), 2, .6, .08)
sout("#p6i", F(443)); fout(["#p6b", "#p6c"], F(443))
# P7 458-533: "bade museebat aaye to phir bade reward ke liye tayyar ho jana" -> real photo: a gold trophy
img, ih = still("p7i", "gold-trophy", (0, 0, 1, 1), 70, 236, 222)
group("p7", img + cl("p7b", "h", "Big trouble?", 292, fz("Big trouble?", "h", 112, 690), left=318) + cl("p7c", "hi", "Bigger reward.", 432, fz("Bigger reward.", "hi", 122, 690), left=318), F(458), F(533), 1.06)
sin("#p7i", F(459)); fin("#p7b", F(459), 2, .6, .08); fin("#p7c", F(492), 2, .7, .08); free(f'glint("#p7c", {F(500)});')
sout("#p7i", F(522)); fout(["#p7b", "#p7c"], F(522))
# P8 552-640 (after the crash zoom 542; work B-roll 585-665): "lekin museebat ke time pe sirf kaam karna, sar jhuka ke"
group("p8", cl("p8b", "h", "In hard times,", T1, 112) + cl("p8c", "hi", "head down. Just work.", T2, fz("head down. Just work.", "hi", 108)), F(552), F(642))
fin("#p8b", F(552), 3, .6, .07); fin("#p8c", F(594), 4, .7, .08); free(f'glint("#p8c", {F(606)});')
fout(["#p8b", "#p8c"], F(634))
# P9 668-748: "chahe bura time ek saal chale ya das saal, sirf kaam karte rehna"
group("p9", cl("p9b", "h", "One year or *ten,*", T1, fz("One year or ten,", "h", 116)) +
      cl("p9c", "hi", "keep working.", T2, 120), F(668), F(748))
fin("#p9b", F(668), 4, .6, .08); free(f'glint("#p9b", {F(700)});'); fin("#p9c", F(712), 2, .7, .09); free(f'flare(560, {F(712)});')
fout(["#p9b", "#p9c"], F(736))
# P10 760-842 (punch 754-786, then the dream B-roll 790-866): "aur yaqeen rakhna, aur dream karte rehna achhe time ke baare mein"
group("p10", cl("p10b", "h", "Keep the *faith.*", T1, fz("Keep the faith.", "h", 118)) +
      cl("p10c", "hi", "Keep dreaming.", T2, fz("Keep dreaming.", "hi", 122)), F(760), F(846))
fin("#p10b", F(761), 3, .5, .06); free(f'glint("#p10b", {F(768)});'); fin("#p10c", F(794), 2, .7, .09); free(f'flare(560, {F(794)});')
fout(["#p10b", "#p10c"], F(838))
# P11 868-960 (holds through the crash zoom 939): "kabhi aapke upar museebat bhi aayi to woh nemat hai"
group("p11", cl("p11b", "h", "When hardship comes,", T1, fz("When hardship comes,", "h", 104)) +
      cl("p11c", "hi", "it is a blessing.", T2, fz("it is a blessing.", "hi", 124)), F(868), F(960), 1.06)
fin("#p11b", F(868), 3, .7, .08); fin("#p11c", F(909), 4, .5, .05); free(f'flare(562, {F(909)});'); free(f'glint("#p11c", {F(918)});')
fout(["#p11b", "#p11c"], F(948))
# P12 964-1002 (dua B-roll 955-1012): "Allah aapko kuch achha banana chah raha hai"
group("p12", cl("p12b", "h", "Allah is making you", T1, fz("Allah is making you", "h", 108)) +
      cl("p12c", "hi", "something better,", T2, fz("something better,", "hi", 116)), F(964), F(1004))
fin("#p12b", F(964), 4, .6, .06); fin("#p12c", F(978), 2, .6, .08); free(f'glint("#p12c", {F(986)});')
fout(["#p12b", "#p12c"], F(1000))
# P13 1016-1100 (holds across the punch change 1058): "isliye aapki aazmaish le raha hai, ke aap us qabil hain ya nahi"
group("p13", cl("p13b", "h", "so He *tests* you first:", T1, fz("so He tests you first:", "h", 104)) +
      cl("p13c", "hi", "are you worthy of it?", T2, fz("are you worthy of it?", "hi", 110)), F(1016), F(1104))
fin("#p13b", F(1016), 5, .6, .06); fin("#p13c", F(1066), 5, .6, .06); free(f'glint("#p13c", {F(1080)});')
fout(["#p13b", "#p13c"], F(1092))
# P14 1126-1214 (after the crash zoom 1114): "jitte mere bhai behen pareshan hain, apne waqt ka intezaar kariye"
group("p14", label("p14a", 'To everyone <span class="g">struggling</span> today', 250, 40) +
      cl("p14b", "h", "Wait for", 300, 118) + cl("p14c", "hi", "your time.", 438, 132), F(1126), F(1216), 1.06)
labin("#p14a", F(1126)); fin("#p14b", F(1168), 2, .6, .08); fin("#p14c", F(1184), 2, .7, .09); free(f'flare(566, {F(1184)});'); free(f'glint("#p14c", {F(1192)});')
fout(["#p14b", "#p14c"], F(1203)); labout("#p14a", F(1203))
# P15 1228-1282 (punch): "sab ke saath achhe se rahiye aur kaam karte rahiye"
group("p15", cl("p15b", "h", "Be good to *everyone.*", T1, fz("Be good to everyone.", "h", 108)) +
      cl("p15c", "hi", "Keep working.", T2, 120), F(1228), F(1284))
fin("#p15b", F(1229), 4, .6, .06); fin("#p15c", F(1270), 2, .5, .08)
fout(["#p15b", "#p15c"], F(1286))
# P16 close 1309-end (city B-roll 1286-1350): "aap sabka future bahut bright hone wala hai, bahut jald"
group("p16", label("p16a", 'Your <span class="g">future</span> is about to be', 252, 44) +
      cl("p16b", "hi", "Bright.", 312, 190, "big") + label("p16c", 'Very, very <span class="g">soon</span>', 530, 44), F(1309), DUR, 1.07)
labin("#p16a", F(1309)); fin("#p16b", F(1340), 1, .8); free(f'flare(410, {F(1340)});'); free(f'glint("#p16b", {F(1350)});'); labin("#p16c", F(1378))
free(f'tl.set({{}}, {{}}, {DUR:.3f});')


def write(dirname, html):
    d = f'{R}/gfx/{dirname}'; os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(html)
    for f in ('hyperframes.json', 'package.json'):
        s = open(f'videos/0424-popups/{f}', encoding='utf-8').read().replace('0424-popups', f'0554-{dirname}')
        open(f'{d}/{f}', 'w', encoding='utf-8').write(s)
    print('wrote', d, len(html) // 1024, 'KB')


write('popups', E.page("".join(GRP.values()), JS0 + "\n".join(J), DUR, CSS))
front = list(ANIMS)

# ---------------------------------------------------------------- BEHIND (under the presenter cutout): the 3D hook words
ANIMS.clear(); J.clear(); GRP.clear()
BCSS = CSS + """
.cl.bh { line-height: 1; -webkit-text-stroke: 16px #000; letter-spacing: .01em; text-align: center; left: 0; width: 1080px; }
"""
BEH = {"hook": (0, 66), "taraqqi": (246, 317)}                    # frames each cutout clip covers (whole of P01; the tail of P03)
letters = lambda word, gold: "".join(f'<span class="w"><span class="gi{" g" if gold else ""}">{c}</span></span>' for c in word)
# id, word, gold?, top px, font px, centre x (his head hides part of the word: P01 head x 590-880 from y ~700; P03 head x 430-760 from y ~650)
BW = [("b1", "PARESHAN?", False, 606, 156, 540), ("b2", "HIMMAT", True, 600, 236, 540), ("b3", "TARAQQI", True, 560, 220, 540)]
body = "".join(f'<div class="grp" id="{i}g" style="transform-origin:{cx}px {top + size // 2}px"><div class="cl h bh" id="{i}" '
               f'style="top:{top}px;font-size:{size}px;left:{cx - 540}px">{letters(w, g)}</div></div>' for i, w, g, top, size, cx in BW)


def bword(i, t0, t1, hold, din=.55, st=.035, dout=.3):
    J.append(f"""
tl.fromTo("#{i} .w", {{ opacity: 0, filter: "blur(30px)", scale: 1.35 }}, {{ opacity: 1, filter: "blur(0px)", scale: 1, duration: {din}, ease: "expo.out", stagger: {st} }}, {t0});
tl.fromTo("#{i}g", {{ scale: 1 }}, {{ scale: 1.07, duration: {hold}, ease: "none", immediateRender: false }}, {t0});
tl.to("#{i} .w", {{ opacity: 0, filter: "blur(24px)", scale: 1.08, duration: {dout}, ease: "power2.in", stagger: .012 }}, {t1});""")


bword("b1", F(2), F(26), 1.2); bword("b2", F(35), F(54), .8, .4, .025, .18); bword("b3", F(252), F(298), 2.0)
J.append(f'tl.set({{}}, {{}}, {DUR:.3f});')
write('behind', E.page(body, JS0 + "\n".join(J), DUR, BCSS))

json.dump({"behind": BEH}, open(f'{R}/work/gfx_plan.json', 'w', encoding='utf-8'), indent=1)
bad = 0
for t, d, what in front:
    f0, f1 = t * 30, (t + d) * 30
    if any(f0 < c + 6 and f1 > c - 6 for c in CUTS if c not in HIDDEN) or any(f0 <= b and f1 >= x - 3 for x, b in ZT):
        print(f"WARN {what} animates {t:.2f}-{t + d:.2f}s (frames {f0:.0f}-{f1:.0f}) near a cut"); bad += 1
print("cut check:", "OK" if not bad else f"{bad} warnings")
