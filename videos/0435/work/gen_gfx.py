"""Reel 0435 graphics -> three HyperFrames projects (timeline seconds, 1442 f @30):
  gfx/popups   editorial pop-ups. Over the talking head they sit on the cream ceiling above his head (y 262-560) in
               INK (espresso Fraunces + bronze italic); over dark B-roll tops in IVORY.
  gfx/behind   giant words behind his head (navy Fraunces caps); the cutout track goes above this layer.
  gfx/captions Poppins Bold white, black stroke only OUTSIDE the letters (round-joined stroke drawn behind the fill),
               2-3 words per cue, static; no caption while a pop-up is on screen (user rule). CUES is exported for the
               Resolve build (one timeline clip per cue).
Rules: nothing animates within 6 f of a footage cut or inside a zoom-through window. Usage: gen_gfx.py"""
import base64, json, os, sys
sys.path.insert(0, 'scripts')
import editorial_mg as E
from editorial_mg import line, label, fit

R = 'videos/0435'; DUR = 1442 / 30
CUTS = [66, 109, 216, 379, 484, 653, 717, 762, 817, 1004, 1075, 1181, 1256, 1378]
ZT = [(61, 72), (479, 490), (1070, 1081), (1251, 1262)]

# visibility pass (user 2026-11-07: "the graphics aren't visible ... adding shadows changing color", "dont add a bg"):
# bold white serif + Felix-gold italic, a layered drop shadow ON THE LETTERS only (no plates, scrims or glows), bigger labels.
SH = "0 2px 3px rgba(0,0,0,.65), 0 6px 16px rgba(0,0,0,.55), 0 16px 42px rgba(0,0,0,.45)"
INK_CSS = f"""
.ln.h, .ln.hi, .ln.ink {{ color: #FFFFFF; font-weight: 680; text-shadow: {SH}; }}
.ln.hi, .ln .hi, .ln.hi.ink, .ink .hi {{ color: #F4C430; font-weight: 600; text-shadow: {SH}; }}
.ln.h .hi {{ font-family: EdSerifI, serif; font-style: italic; }}
.lab, .lab.ink {{ color: #FFFFFF; font-weight: 650; font-size: 38px !important; opacity: 1; text-shadow: {SH}; }}
.ln.navy, .lab.navy {{ color: #0B1B33; text-shadow: 0 2px 4px rgba(255,255,255,.35), 0 10px 28px rgba(0,0,0,.25); }}
.ln.navy {{ font-weight: 720; }}
svg.full path {{ filter: drop-shadow(0 2px 3px rgba(0,0,0,.6)) drop-shadow(0 6px 14px rgba(0,0,0,.45)); }}
"""
INKRULE = '"#F4C430"'


def write(dirname, html):
    d = f'{R}/gfx/{dirname}'; os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(html)
    for f in ('hyperframes.json', 'package.json'):
        s = open(f'videos/0424-popups/{f}', encoding='utf-8').read().replace('0424-popups', f'0435-{dirname}')
        open(f'{d}/{f}', 'w', encoding='utf-8').write(s)
    print('wrote', d, len(html) // 1024, 'KB')


# ------------------------------------------------------------------ pop-ups
B, J = [], []
# P1 hook 0.35-4.15 (walk-in; zoom-through 61-71 = 2.03-2.37 s untouched)
s = fit("the heart stays home.", "hi", 100)
B += [line("p1b", "h", "Far from India,", 300, 108, "ink"), line("p1c", "hi", "the heart stays home.", 300, s, "ink")]
J.append(f"""reveal("#p1b", 0.35); const r1 = rule(400, 680, 438, 0.75, .7, "center", {INKRULE});
conceal("#p1b", 1.50, .4); tl.to(r1, {{ opacity: 0, duration: .3, ease: EX }}, 1.5);
reveal("#p1c", 2.40, .85);
conceal("#p1c", 3.70, .45);""")
# P2 Hyderabad 4.25-7.45 over Charminar / old-city arch (bright skies -> ink)
B += [label("p2a", "I miss every single thing about", 300, 32, "navy"), line("p2b", "h", "Hyderabad.", 344, 156, "navy")]   # navy: both B-rolls have bright skies
J.append(f"""trackIn("#p2a", 4.25); reveal("#p2b", 5.66);
const r2 = rule(330, 750, 552, 6.15, .8, "center", {INKRULE});
exitAll(["#p2b"], ["#p2a", r2], 7.00);""")
# P3 hoarding 18.6-21.25 (talking head, head top ~660)
B += [line("p3b", "h", "Too much money.", 300, fit("Too much money.", "h", 112), "ink"), line("p3c", "hi", "Never spent.", 440, 100, "ink")]
J.append(f"""reveal("#p3b", 18.60); const r3 = rule(390, 690, 434, 19.25, .7, "center", {INKRULE});
reveal("#p3c", 19.95, .8, "power3.out");
exitAll(["#p3b", "#p3c"], [r3], 20.80);""")
# P4 property 26.0-28.0 over the papers B-roll (dark top -> ivory)
B += [label("p4a", "When they were gone", 290, 32), line("p4b", "h", "The property?", 334, 120), line("p4c", "hi", "Divided up.", 334 + 146, 100)]
J.append("""trackIn("#p4a", 26.00); reveal("#p4b", 26.36);
reveal("#p4c", 26.70, .8, "power3.out");
exitAll(["#p4b", "#p4c"], ["#p4a"], 27.50);""")
# P5 the hero list 28.15-35.6 (talking head; cut 1004 = 33.47 s is a punch-in, nothing moves 33.27-33.67)
B += [label("p5a", "If Allah has given you money", 238, 32, "ink"),
      line("p5b", "h", "Look after", 280, 112, "ink"), line("p5c", "hi", "your relationships.", 280 + 134, fit("your relationships.", "hi", 100), "ink"),
      label("p5d", "Spend it", 238, 34, "ink"),
      line("p5e", "h", "On yourself.", 280, 120, "ink"), line("p5f", "h", "On your family.", 280, fit("On your family.", "h", 120), "ink"),
      line("p5g", "h", 'On those <span class="hi">you know.</span>', 280, fit("On those you know.", "h", 120), "ink")]
J.append(f"""trackIn("#p5a", 28.15); reveal("#p5b", 28.85); reveal("#p5c", 29.40, .8, "power3.out");
conceal("#p5c", 30.12, .4); conceal("#p5b", 30.17, .4); fade("#p5a", 30.12, .35);
trackIn("#p5d", 30.62); const r5 = rule(470, 610, 286, 30.9, .6, "center", {INKRULE});
tl.to(r5, {{ opacity: 0, duration: .25 }}, 31.3);
reveal("#p5e", 31.50, .7); conceal("#p5e", 32.18, .28);
reveal("#p5f", 32.45, .7); conceal("#p5f", 33.00, .26);
reveal("#p5g", 33.68, .8);
exitAll(["#p5g"], ["#p5d"], 35.15);""")
# P6 the test 38.95-41.2 over the shared-meal B-roll (dark wood top -> ivory)
B += [label("p6a", "It’s a test", 300, 34), line("p6b", "h", 'Do you <span class="hi">pass it on?</span>', 344, fit("Do you pass it on?", "h", 120))]
J.append("""trackIn("#p6a", 38.95); reveal("#p6b", 39.40);
const r6 = rule(400, 680, 500, 39.9, .7);
exitAll(["#p6b"], ["#p6a", r6], 40.75);""")
# P7 close 44.4-end (punch-in cut 1378 = 45.93 s: hero lands 46.10); the outro fades in over it from 47.67 s
B += [label("p7a", "Hide it away,", 238, 34, "ink"), line("p7b", "h", "It only shrinks.", 280, fit("It only shrinks.", "h", 116), "ink"),
      line("p7c", "hi", "It never grows.", 280 + 140, 100, "ink")]
J.append(f"""trackIn("#p7a", 44.40); reveal("#p7b", 46.18); rule(400, 680, 414, 46.6, .7, "center", {INKRULE});
reveal("#p7c", 47.00, .8, "power3.out");""")
J.append(f'tl.set({{}}, {{}}, {DUR:.3f});')   # keep the render full length
write('popups', E.page("".join(B), "\n".join(J), DUR, INK_CSS))
POPS = [(0.35, 4.15), (4.25, 7.45), (18.6, 21.25), (26.0, 28.0), (28.15, 35.6), (38.95, 41.2), (44.4, DUR)]

# ------------------------------------------------------------------ behind words
BEHIND = [  # text, start, end, size, top (px, glyph box top), centre x
    ("LIVE", 14.55, 15.92, 300, 445, 540),
    ("SPEND", 42.15, 44.20, 262, 520, 540),
]
bb, bj = [], []
for k, (w, t0, t1, size, top, x) in enumerate(BEHIND):
    chars = "".join(f'<span class="ch">{c}</span>' for c in w)
    bb.append(f'<div class="bw" id="bw{k}" style="top:{top}px;font-size:{size}px;left:{x - 540}px">{chars}</div>')
    bj.append(f"""(() => {{ const chs = document.querySelectorAll("#bw{k} .ch"), mid = (chs.length - 1) / 2;
  tl.set("#bw{k}", {{ opacity: 1 }}, {t0});
  tl.fromTo(chs, {{ opacity: 0, filter: "blur(10px)", x: (j) => (j - mid) * {size} * .12 }},
            {{ opacity: 1, filter: "blur(0px)", x: 0, duration: .75, ease: "power3.out", stagger: .04 }}, {t0});
  tl.fromTo("#bw{k}", {{ scale: .97 }}, {{ scale: 1.03, duration: {t1 - t0:.2f}, ease: "none" }}, {t0});
  tl.to(chs, {{ opacity: 0, filter: "blur(8px)", duration: .35, ease: EX, stagger: .02 }}, {t1 - 0.42:.2f}); }})();""")
BCSS = """.bw { position: absolute; width: 1080px; text-align: center; opacity: 0; white-space: nowrap; line-height: 1;
  font-family: EdSerif, serif; font-weight: 720; font-variation-settings: "opsz" 144, "SOFT" 0, "WONK" 0; color: #0B1B33;
  letter-spacing: .02em; filter: drop-shadow(0 4px 6px rgba(0,0,0,.28)) drop-shadow(0 14px 34px rgba(0,0,0,.30)); transform-origin: 50% 70%; }
.bw .ch { display: inline-block; }"""
bj.append(f'tl.set({{}}, {{}}, {DUR:.3f});')
write('behind', E.page("".join(bb), "\n".join(bj), DUR, BCSS))

# ------------------------------------------------------------------ captions
CUES = [
    (7.46, 8.37, "Now I’m back,"), (8.37, 9.48, "living my life."),
    (9.72, 10.38, "While Allah"), (10.38, 10.92, "gives me health,"), (10.92, 11.97, "I’ll keep working"), (11.97, 12.60, "day and night."),
    (12.65, 13.36, "Everyone has to"), (13.36, 14.04, "earn money,"), (14.04, 15.00, "but very few"), (15.00, 15.66, "know how"), (15.66, 16.15, "to live."),
    (16.20, 16.93, "I’ve even seen"), (16.93, 17.90, "some people"), (17.90, 18.55, "who had"),
    (21.86, 22.30, "nor let"), (22.30, 22.74, "their children"), (22.74, 23.85, "use it."),
    (24.00, 24.70, "And when they"), (24.70, 25.95, "left this world,"),
    (36.08, 36.85, "If Allah has"), (36.85, 37.45, "given you money,"), (37.45, 38.00, "it’s only"), (38.00, 38.88, "to test you."),
    (41.28, 42.10, "or not?"), (42.13, 42.86, "Spend it,"), (42.88, 43.42, "and more"), (43.42, 44.32, "comes to you."),
]
for a, b, txt in CUES:
    assert len(txt.split()) <= 3, txt
    assert not any(p0 < b and a < p1 for p0, p1 in POPS), ("caption under a pop-up", txt)
pop = base64.b64encode(open('assets/fonts/poppins/Poppins-Bold.ttf', 'rb').read()).decode()
CY, SIZE, STROKE = 1392, 70, 20      # stroke-width 20 drawn behind the fill = 10 px of black outside the letters
cb, cj = [], []
for k, (a, b, txt) in enumerate(CUES):
    t = txt.replace("&", "&amp;")
    cb.append(f'<g id="c{k}" opacity="0"><text x="540" y="{CY}" class="cs">{t}</text><text x="540" y="{CY}" class="cf">{t}</text></g>')
    cj.append(f'tl.set("#c{k}", {{ opacity: 1 }}, {a:.3f}); tl.set("#c{k}", {{ opacity: 0 }}, {b:.3f});')
CCSS = f"""@font-face {{ font-family: CapPop; src: url(data:font/ttf;base64,{pop}); font-weight: 700; }}
#cap text {{ font-family: CapPop, sans-serif; font-weight: 700; font-size: {SIZE}px; text-anchor: middle; dominant-baseline: middle; letter-spacing: .005em; }}
#cap .cs {{ fill: #000; stroke: #000; stroke-width: {STROKE}px; stroke-linejoin: round; stroke-linecap: round; }}
#cap .cf {{ fill: #fff; }}"""
body = f'<svg id="cap" class="full" width="1080" height="1920" viewBox="0 0 1080 1920">{"".join(cb)}</svg>'
cj.append(f'tl.set({{}}, {{}}, {DUR:.3f});')
write('captions', E.page(body, "\n".join(cj), DUR, CCSS))
json.dump({"cues": CUES, "pops": POPS, "behind": BEHIND}, open(f'{R}/work/gfx_plan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# guard: no animation start within 6 f of a cut / inside a zoom-through
import re
starts = [float(x) for x in re.findall(r'(?:reveal|conceal|trackIn|rule|fade|exitAll)\([^)]*?([\d]+\.\d+)', "\n".join(J))]
for t in starts:
    f = t * 30
    if any(abs(f - c) < 6 for c in CUTS) or any(a - 3 <= f <= b for a, b in ZT):
        print(f"WARN animation at {t:.2f}s (frame {f:.0f}) near a cut")
for w in E.hold_check("pop", "".join(B), "\n".join(J), DUR):
    print("hold:", w)
