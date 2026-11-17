"""Reel 0569 "hero product, hero employee": the MAGAZINE EDITORIAL text look (user brief 2026-11-15), copied from the working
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
Usage (repo root): python -X utf8 videos/0569/work/gen_ed.py [--check]"""
import json, os, shutil, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace(os.sep, '/'); END = 1522; DUR = END / 30
REF = R + '/../0562/gfx/editorial-test'
ZCUTS = [220, 403, 1198, 1276, 1448]
ZT = [(c - 5, c + 6) for c in ZCUTS]
F = lambda fr: round(fr / 30, 3)
# the stretches that carry behind-person text: record frames [a, b) -> one Backdrop clip + one Cutout clip each
STRETCH = {"hook": (0, 100), "journ": (405, 560)}

# pop-up: id, drift origin, exit frame (None = holds into the outro), lines
# line: (left, top, font px, [words]); word: (text, start frame, kind[, extra css]); kind: "" | "sc" script capital | "acc" accent | "num"
POPS = [
    ("a", "540px 700px", 80, [
        (96, 610, 300, [("Doctors", 6, "acc")]),                                    # depth title behind his head
        (60, 330, 124, [("Read", 46, "sc"), ("the", 52, ""), ("scan", 56, "")]),
    ]),
    ("b", "540px 560px", 312, [
        (60, 350, 150, [("Never", 229, "sc"), ("force", 236, "")]),
        (330, 520, 150, [("extra", 268, ""), ("fees.", 280, "acc")]),
    ]),
    ("c", "540px 560px", 556, [
        (30, 640, 226, [("Journalists", 413, "acc")]),                              # depth title behind his head
        (60, 316, 124, [("Report", 448, "sc"), ("the", 463, "")]),
        (200, 463, 112, [("news,", 467, ""), ("tell", 500, ""), ("people.", 511, "")]),
    ]),
    ("d", "540px 560px", 776, [
        (50, 296, 140, [("Teachers", 676, "sc")]),
        (300, 460, 116, [("teach", 700, ""), ("well.", 714, "acc")]),
        (40, 601, 92, [("for", 734, ""), ("the", 740, ""), ("next", 744, ""), ("generation.", 751, "")]),
    ]),
    ("e", "540px 560px", 962, [
        (50, 296, 140, [("Real", 852, "sc"), ("estate:", 858, "")]),
        (200, 460, 116, [("give", 882, ""), ("clients", 893, "")]),
        (40, 596, 124, [("great", 925, ""), ("ventures.", 940, "acc")]),
    ]),
    ("f", "540px 560px", 1188, [          # magazine look over the whole Parents line (replaces the user's two captions there)
        (50, 296, 140, [("Parents:", 1086, "sc")]),
        (320, 460, 116, [("raise", 1122, ""), ("them", 1128, "")]),
        (200, 601, 150, [("well,", 1159, "acc")]),
    ]),
    ("g", "540px 560px", 1290, [
        (60, 330, 140, [("So", 1207, "sc"), ("they", 1210, ""), ("never", 1230, "")]),
        (260, 506, 150, [("hurt", 1248, "acc"), ("others.", 1258, "")]),
    ]),
    ("h", "540px 560px", 1350, [
        (50, 316, 140, [("Do", 1296, "sc"), ("your", 1299, ""), ("work", 1303, "")]),
        (300, 486, 170, [("right,", 1309, "acc")]),
    ]),
    ("i", "540px 560px", 1436, [
        (50, 296, 140, [("The", 1356, "sc"), ("world", 1369, "")]),
        (260, 460, 116, [("will", 1384, ""), ("surely", 1392, "")]),
        (60, 596, 140, [("respect", 1399, "acc"), ("you.", 1407, "")]),
    ]),
    ("j", "540px 560px", None, [
        (50, 296, 120, [("Think", 1456, "sc"), ("of", 1460, ""), ("the", 1462, ""), ("people", 1468, "")]),
        (200, 466, 150, [("you", 1489, ""), ("respect.", 1500, "acc")]),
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
FRONT = set()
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
        open(f"{d}/{f}", "w", encoding="utf-8").write(open(f"{REF}/{f}", encoding="utf-8").read().replace("0562-editorial-test", f"0569-{name}"))
    open(f"{d}/index.html", "w", encoding="utf-8").write(html); print("wrote", d, len(html) // 1024, "KB")


# ---------------------------------------------------------------- captions (own track, above the grade; never under a pop-up)
# (first frame, end frame, text): *word* = the key word, yellow italic. 2-3 words per cue, static.
CAPS = [   # record frames of the user's cut in "0569 Edit"
    (100, 138, "and *treat* it."), (142, 176, "Tell the *patient*"), (178, 210, "how it's *treated*"),
    (318, 352, "Don't *misuse* position"), (365, 400, "You're *respected*"),
    (562, 584, "Society's *problems*"), (585, 606, "That's *all*"), (607, 636, "Taking *sides*"), (636, 660, "isn't their *job*"),
    (783, 812, "Society takes *shape*"), (812, 850, "through *you*"),
    (985, 1010, "so people's"), (1010, 1050, "*investment* stays safe"),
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
        cb, cj = caps(); write("ed-caps", page(cb, cj, DUR, CCSS))
        st = [min(w[1] for ln in L for w in ln[3]) - 1 for _, _, _, L in POPS]
        pops = [(a, min((o + 9) if o else END, st[i + 1] if i + 1 < len(st) else END)) for i, (a, (_, _, o, _)) in enumerate(zip(st, POPS))]
        json.dump({"stretch": STRETCH, "caps": [(a, b) for a, b, _ in CAPS], "pops": pops}, open(f"{R}/work/gfx_plan.json", "w"), indent=1)
