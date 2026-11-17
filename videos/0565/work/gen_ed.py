"""Reel 0565 "hero product, hero employee": the MAGAZINE EDITORIAL text look (user brief 2026-11-15), copied from the working
reference videos/0562/gfx/editorial-test. Writes two HyperFrames projects (timeline seconds, 1463 f @30):
  gfx/ed-text    the pop-ups. Tall tight Instrument Serif (letter-spacing -0.035em, scaleY 1.12) + a Pinyon Script capital (2x) opening
                 each pop-up, stepped zigzag lines, the number blown up (700 px), exactly ONE accent word per pop-up (yellow #FFD60A
                 italic, 9 px underline that draws in). White type, layered soft letter shadows, no stroke, no plate.
                 This layer sits UNDER the presenter cut-out (Cutout track), so the words pass behind him.
  gfx/ed-caps    captions in the same family (Instrument Serif, white, soft shadow, key word yellow italic), 2-3 words, static.
  --check        writes gfx/ed-check: the same pop-ups over the real backdrop frame with the real cut-out on top, for `hyperframes snapshot`.
Shot: sofa, WHITE wall, framed map top right (x 415-1045, y 0-860). Head x 225-480 / y 840-1160 at native framing, x 204-497 /
y 816-1184 in a close stretch (zoom 1.15 about his face). Logo top right x 612-1000 / y 50-295.
Rules: no word starts within 6 f of a visible cut or inside a zoom window; the accent word and most of the number stay clear of him.
Usage (repo root): python -X utf8 videos/0565/work/gen_ed.py [--check]"""
import json, os, shutil, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace(os.sep, '/'); END = 1463; DUR = END / 30
REF = R + '/../0562/gfx/editorial-test'
ZCUTS = [117, 248, 271, 308, 355, 435, 466, 508, 711, 787, 1176, 1276, 1315, 1353]
ZT = [(c - 5, c + 6) for c in ZCUTS]
F = lambda fr: round(fr / 30, 3)
# the stretches that carry behind-person text: record frames [a, b) -> one Backdrop clip + one Cutout clip each
STRETCH = {"hook": (0, 110), "ask": (254, 522), "double": (717, 802), "care": (1182, 1463)}

# pop-up: id, drift origin, exit frame (None = holds into the outro), lines
# line: (left, top, font px, [words]); word: (text, start frame, kind[, extra css]); kind: "" | "sc" script capital | "acc" accent | "num"
POPS = [
    ("a", "540px 640px", 101, [
        (44, 250, 150, [("Every", 5, "sc"), ("company", 20, "")]),
        (176, 462, 150, [("has", 56, "")]),
        (392, 496, 660, [("1", 73, "num")]),
        (640, 868, 190, [("hero", 82, "acc")]),
        (706, 1092, 130, [("product", 94, "")]),
    ]),
    ("b", "540px 760px", 362, [
        (60, 430, 150, [("Do", 256, "sc"), ("you", 257, "")]),
        (170, 632, 150, [("have", 279, ""), ("one?", 284, "")]),
        (610, 822, 116, [("If", 315, ""), ("not,", 318, "")]),
        (590, 950, 164, [("build", 333, "acc"), ("it.", 337, "")]),
    ]),
    ("c", "540px 760px", 452, [
        (44, 400, 150, [("Every", 371, "sc"), ("company", 374, "")]),
        (250, 606, 150, [("has", 380, ""), ("a", 382, "")]),
        (512, 872, 150, [("superstar", 388, "acc")]),
        (620, 1046, 116, [("performer", 405, "")]),
    ]),
    ("d", "540px 760px", 514, [
        (60, 400, 170, [("Never", 473, "sc")]),
        (506, 640, 190, [("lose", 478, "acc")]),
        (540, 900, 124, [("that", 483, ""), ("person.", 486, "")]),
    ]),
    ("e", "540px 680px", 794, [
        (44, 236, 150, [("Later", 720, "sc"), ("they", 723, ""), ("offer", 726, "")]),
        (590, 452, 520, [("2", 737, "num"), ("×", 739, "num", "font-size:.5em;vertical-align:.2em;margin-left:.02em")]),
        (610, 902, 116, [("to", 757, ""), ("call", 759, ""), ("them", 761, "")]),
        (680, 1012, 172, [("back.", 766, "acc")]),
    ]),
    ("f", "540px 760px", 1283, [
        (44, 470, 150, [("Take", 1184, "sc"), ("care", 1187, "acc"), ("of", 1190, "")]),
        (120, 676, 150, [("your", 1195, ""), ("hero", 1198, ""), ("product", 1201, "")]),
        (640, 870, 130, [("&", 1224, ""), ("hero", 1226, "")]),
        (600, 1000, 130, [("employee.", 1229, "")]),
    ]),
    ("g", "540px 760px", None, [
        (44, 430, 150, [("Or", 1293, "sc"), ("be", 1296, ""), ("so", 1299, ""), ("strong", 1322, "")]),
        (60, 676, 130, [("you", 1360, ""), ("stay", 1362, ""), ("the", 1364, "")]),
        (640, 636, 190, [("hero", 1367, "acc")]),
        (580, 900, 116, [("who", 1394, ""), ("makes", 1397, "")]),
        (566, 1018, 124, [("a", 1414, ""), ("new", 1416, ""), ("hero.", 1419, "")]),
    ]),
]
# script capitals need their own tuck per letter (the swash of each glyph differs)
TUCK = {"E": "-0.06em", "D": "-0.04em", "N": "-0.02em", "L": "-0.02em", "T": "-0.07em", "O": "-0.02em", "A": "-0.11em"}

CSS = """
@font-face { font-family: EdS; src: url(assets/fonts/InstrumentSerif-Regular.ttf); }
@font-face { font-family: EdSI; src: url(assets/fonts/InstrumentSerif-Italic.ttf); font-style: italic; }
@font-face { font-family: Scr; src: url(assets/fonts/PinyonScript-Regular.ttf); }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: transparent; }
.clip { position: absolute; inset: 0; visibility: hidden; }
.grp { position: absolute; inset: 0; z-index: 2; }
.ln { position: absolute; white-space: nowrap; line-height: 1; color: #fff; font-family: EdS, serif; letter-spacing: -0.035em;
  transform: scaleY(1.12); transform-origin: left bottom;
  text-shadow: 0 0 3px rgba(0,0,0,.3), 0 2px 3px rgba(0,0,0,.68), 0 6px 16px rgba(0,0,0,.62), 0 18px 48px rgba(0,0,0,.55); }   /* v3: a little darker (user: no backdrop) */
.w { display: inline-block; opacity: 0; will-change: transform, filter, opacity; }
.sc { font-family: Scr, cursive; letter-spacing: 0; display: inline-block; font-size: 2em; vertical-align: -0.05em; }
.num { font-variant-numeric: lining-nums; letter-spacing: -0.06em; }
.acc { color: #FFD60A; font-family: EdSI, serif; font-style: italic; position: relative; }
.ul { position: absolute; left: 2%; right: -2%; bottom: -0.02em; height: 9px; border-radius: 5px; background: #FFD60A;
  box-shadow: 0 4px 12px rgba(0,0,0,.5); transform-origin: left center; transform: scaleX(0); }
.chk { position: absolute; inset: 0; width: 1080px; height: 1920px; opacity: 0; }
"""
JS0 = """
const tl = gsap.timeline({ paused: true });
// a word arrives out of focus from below and settles (opacity rides with the rise, so nothing leaks from a mask)
const wordIn = (s, t, d = .5, dy = 46) => tl.fromTo(s, { opacity: 0, y: dy, filter: "blur(14px)" },
  { opacity: 1, y: 0, filter: "blur(0px)", duration: d, ease: "expo.out", immediateRender: false }, t);
// the number racks down from oversize
const numIn = (s, t) => tl.fromTo(s, { opacity: 0, scale: 1.32, filter: "blur(26px)", transformOrigin: "50% 60%" },
  { opacity: 1, scale: 1, filter: "blur(0px)", duration: .6, ease: "expo.out", immediateRender: false }, t);
const ulIn = (s, t) => tl.fromTo(s, { scaleX: 0 }, { scaleX: 1, duration: .4, ease: "power3.inOut", immediateRender: false }, t);
const popOut = (g, t) => tl.to(`${g} .w`, { opacity: 0, filter: "blur(12px)", y: -18, duration: .26, ease: "power2.in", stagger: .012 }, t);
tl.set(".w", { opacity: 0 }, 0);
"""


# lines that go on the FRONT text layer (above the Cutout): his hand rises over the closing line at ~1430, so it stays in front of him
FRONT = {("g", 4)}
FRONT_AT = 1380                   # the front layer's clip starts here (its page is short: frames FRONT_AT..END)


def build(layer="back", t0=0):
    """layer: back (under the Cutout) | front (above it) | all (the check page; front groups get z-index 4). t0 = frame offset of the page."""
    html, js, anims = [], [], []
    T = lambda fr: F(fr - t0)
    for pid, origin, out, lines in POPS:
        first = min(w[1] for ln in lines for w in ln[3])
        last = out if out is not None else END
        for side in ("back", "front"):
            if layer != "all" and side != layer: continue
            rows = []
            for li, (left, top, size, words) in enumerate(lines):
                if ((pid, li) in FRONT) != (side == "front"): continue
                spans = []
                for wi, w in enumerate(words):
                    text, fr, kind = w[0], w[1], w[2]; extra = w[3] if len(w) > 3 else ""
                    wid = f"{pid}{li}w{wi}"; st = f' style="{extra}"' if extra else ""
                    if kind == "sc":
                        inner = f'<span class="sc" style="margin-right:{TUCK.get(text[0], "-0.05em")}">{text[0]}</span>{text[1:]}'
                        spans.append(f'<span class="w" id="{wid}"{st}>{inner}</span>'); js.append(f'wordIn("#{wid}", {T(fr)});'); anims.append((fr, 15, wid))
                    elif kind == "acc":
                        spans.append(f'<span class="w acc" id="{wid}"{st}>{text}<i class="ul" id="{wid}u"></i></span>')
                        js.append(f'wordIn("#{wid}", {T(fr)}, .5, 40); ulIn("#{wid}u", {T(fr + 8)});'); anims.append((fr, 20, wid))
                    elif kind == "num":
                        spans.append(f'<span class="w" id="{wid}"{st}>{text}</span>'); js.append(f'numIn("#{wid}", {T(fr)});'); anims.append((fr, 18, wid))
                    else:
                        spans.append(f'<span class="w" id="{wid}"{st}>{text}</span>'); js.append(f'wordIn("#{wid}", {T(fr)}, .45, 36);'); anims.append((fr, 14, wid))
                cls = "ln num" if any(w[2] == "num" for w in words) else "ln"
                rows.append(f'<div class="{cls}" style="left:{left}px; top:{top}px; font-size:{size}px">{" ".join(spans)}</div>')
            if not rows: continue
            gid = f"p{pid}" + ("f" if side == "front" else ""); z = ";z-index:4" if side == "front" else ""
            html.append(f'<div class="grp" id="{gid}" style="transform-origin:{origin}{z}">{"".join(rows)}</div>')
            # the slow push: the front group runs the SAME tween (start, length) so both halves stay locked together
            L = last - first + 8; s0 = max(first, t0); k0 = 1 + .035 * (s0 - first) / L        # never place a tween before t=0 (it blanks the scene)
            js.append(f'tl.fromTo("#{gid}", {{ scale: {k0:.5f} }}, {{ scale: 1.035, duration: {F(first + L - s0)}, ease: "none", immediateRender: false }}, {T(s0)});')
            if out is not None:
                js.append(f'popOut("#{gid}", {T(out)});'); anims.append((out, 8, f"{gid} out"))
    return "".join(html), "\n".join(js), anims


def page(body, js, dur, extra_css=""):
    return f"""<!doctype html><html><head><meta charset="utf-8">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>{CSS}{extra_css}</style></head><body>
<div class="clip" data-composition-id="main" data-width="1080" data-height="1920" data-start="0" data-duration="{dur:.3f}" data-track-index="0">{body}</div>
<script>{js}
tl.set({{}}, {{}}, {dur:.3f});
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;
</script></body></html>"""


def write(name, html):
    d = f"{R}/gfx/{name}"; os.makedirs(f"{d}/assets", exist_ok=True)
    if not os.path.isdir(f"{d}/assets/fonts"): shutil.copytree(f"{REF}/assets/fonts", f"{d}/assets/fonts")
    for f in ("hyperframes.json", "package.json"):
        open(f"{d}/{f}", "w", encoding="utf-8").write(open(f"{REF}/{f}", encoding="utf-8").read().replace("0562-editorial-test", f"0565-{name}"))
    open(f"{d}/index.html", "w", encoding="utf-8").write(html); print("wrote", d, len(html) // 1024, "KB")


# ---------------------------------------------------------------- captions (own track, above the grade; never under a pop-up)
# (first frame, end frame, text): *word* = the key word, yellow italic. 2-3 words per cue, static.
CAPS = [
    (124, 171, "Its *sales*"), (171, 201, "run the company"), (201, 242, "bring big *profit*"),
    (523, 545, "Many companies,"), (545, 566, "in good times,"), (566, 595, "*fly* too high"), (595, 630, "and *lose*"),
    (630, 670, "their best performer"), (670, 705, "then *regret* it"),
    (803, 822, "Many of you"), (822, 868, "can *relate*"), (872, 888, "I myself"), (888, 924, "know many people"),
    (924, 946, "who in *Saudi*"), (946, 984, "were *best* performers"),
    (984, 1010, "The owner"), (1010, 1049, "listened to *others*"), (1049, 1072, "and *fired* them"), (1072, 1096, "Then, later,"),
    (1096, 1136, "with *big* offers"), (1136, 1170, "tried calling *back*"),
]
CAP_Y, CAP_SIZE = 1404, 112
CCSS = f"""
.cap {{ position: absolute; left: 0; width: 1080px; top: {CAP_Y}px; text-align: center; white-space: nowrap; line-height: 1; opacity: 0;
  color: #fff; font-family: EdS, serif; font-size: {CAP_SIZE}px; letter-spacing: -0.02em; transform: scaleY(1.12); transform-origin: center bottom;
  text-shadow: 0 0 2px rgba(0,0,0,.9), 0 0 7px rgba(0,0,0,.72), 0 2px 3px rgba(0,0,0,.85), 0 5px 14px rgba(0,0,0,.75), 0 14px 40px rgba(0,0,0,.62); }}
.cap .k {{ color: #FFD60A; font-family: EdSI, serif; font-style: italic; }}
"""


def caps():
    body, js = [], ["const tl = gsap.timeline({ paused: true });"]
    for i, (a, b, text) in enumerate(CAPS):
        assert len(text.split()) <= 3, text
        t = " ".join(f'<span class="k">{w.strip("*")}</span>' if "*" in w else w for w in text.split())
        body.append(f'<div class="cap" id="c{i}">{t}</div>')
        js.append(f'tl.set("#c{i}", {{ opacity: 1 }}, {F(a)}); tl.set("#c{i}", {{ opacity: 0 }}, {F(b)});')
    return "".join(body), "\n".join(js)


if __name__ == "__main__":
    body, js, anims = build("all" if "--check" in sys.argv else "back")
    bad = 0
    for fr, n, what in anims:
        if any(fr < b and fr + .6 * n > a for a, b in ZT):      # expo.out: the visible travel is over after ~60 % of the tween
            print(f"WARN {what} animates {fr}-{fr + n} inside a zoom window"); bad += 1
    print("cut check:", "OK" if not bad else f"{bad} warnings")
    if "--check" in sys.argv:
        # frames to look at: each pop-up fully on, in each framing it lives through
        CHK = json.load(open(f"{R}/work/chk/frames.json"))
        imgs = "".join(f'<img class="chk" id="bd{f}" src="assets/chk/bd_{f}.png" style="z-index:1"><img class="chk" id="ct{f}" src="assets/chk/cut_{f}.png" style="z-index:3">' for f in CHK)
        sets = "\n".join(f'tl.set("#bd{f}, #ct{f}", {{ opacity: 1 }}, {F(f) - .004:.3f}); tl.set("#bd{f}, #ct{f}", {{ opacity: 0 }}, {F(f) + .004:.3f});' for f in CHK)
        write("ed-check", page(imgs + body, JS0 + js + "\n" + sets, DUR, "html, body { background: #777; }"))
        os.makedirs(f"{R}/gfx/ed-check/assets/chk", exist_ok=True)
        for f in CHK:
            for k in ("bd", "cut"): shutil.copy(f"{R}/work/chk/{k}_{f}.png", f"{R}/gfx/ed-check/assets/chk/{k}_{f}.png")
        print("check times:", ",".join(f"{F(f):.3f}" for f in CHK))
    else:
        write("ed-text", page(body, JS0 + js, DUR))
        fb, fj, _ = build("front", FRONT_AT)
        write("ed-front", page(fb, JS0 + fj, (END - FRONT_AT) / 30))
        cb, cj = caps(); write("ed-caps", page(cb, cj, DUR, CCSS))
        st = [min(w[1] for ln in L for w in ln[3]) - 1 for _, _, _, L in POPS]
        pops = [(a, min((o + 9) if o else END, st[i + 1] if i + 1 < len(st) else END)) for i, (a, (_, _, o, _)) in enumerate(zip(st, POPS))]
        json.dump({"stretch": STRETCH, "caps": [(a, b) for a, b, _ in CAPS], "pops": pops}, open(f"{R}/work/gfx_plan.json", "w"), indent=1)
