"""Reel 0439 "Chabutra mission" graphics -> HyperFrames projects (timeline seconds, 803 f @30 = footage; the outro covers after):
  gfx/popups   pop-ups in the heavy house look (user 2026-11-07: big, bold, black-outlined like the captions, gold key
               words, layered letter shadow, NO plate/scrim). Seated desk shot: his hair starts at y ~690 and the logo sits
               at y 64-209 right, so pop-ups use the band y 250-640 (over the slatted wall and the gold FELIX sign: white
               + black outline reads on both). Over the Chabutra B-roll the same band is night sky. No source credit.
  gfx/captions Poppins Bold white, black stroke only OUTSIDE the letters, 2-3 words per cue, static, only where no
               pop-up is on screen. CUES is exported for the Resolve build (one clip per cue).
Rules: nothing animates within 6 f of a footage cut or inside a zoom-through window. Usage: gen_gfx.py"""
import base64, json, os, re, sys
sys.path.insert(0, 'scripts')
import editorial_mg as E
from editorial_mg import line, label, fit

R = 'videos/0439'; END = 803; DUR = END / 30
CUTS = [160, 311, 381, 491, 643, 745]
ZT = [(306, 316), (486, 496)]
BROLL = [(70, 182), (367, 472), (627, 665)]            # Chabutra footage (Mega9tv), faces blurred

SH = "0 3px 4px rgba(0,0,0,.7), 0 8px 20px rgba(0,0,0,.55), 0 18px 46px rgba(0,0,0,.45)"
CSS = f"""
.ln {{ line-height: 1.38; }}
.ln.h, .ln.hi {{ color: #FFFFFF; font-weight: 760; -webkit-text-stroke: 10px #000; paint-order: stroke fill;
  stroke-linejoin: round; text-shadow: {SH}; letter-spacing: -0.005em; }}
.ln.hi, .ln .g {{ color: #F4C430; }}
.ln.hi {{ font-family: EdSerifI, serif; font-style: italic; font-weight: 720; }}
.lab {{ color: #FFFFFF; font-weight: 800; opacity: 1; letter-spacing: .16em; -webkit-text-stroke: 7px #000; paint-order: stroke fill;
  text-shadow: {SH}; }}
.lab .g {{ color: #F4C430; }}
.big {{ font-variant-numeric: lining-nums; }}
.credit {{ position: absolute; left: 64px; top: 1508px; font-family: EdSans, sans-serif; font-weight: 600; font-size: 27px;
  color: rgba(255,255,255,.92); letter-spacing: .04em; text-shadow: 0 1px 3px rgba(0,0,0,.9), 0 4px 12px rgba(0,0,0,.6); opacity: 0; }}
"""
JS0 = """
// mask rise that also fades in (an outlined word parked below its mask can leak stroke specks otherwise)
const rise = (s, t, d = .7, e = EN) => { tl.set(s, { opacity: 1 }, t);
  tl.fromTo(`${s} > span`, { yPercent: 110, opacity: 0 }, { yPercent: 0, opacity: 1, duration: d, ease: e }, t); };
const sink = (s, t, d = .38) => tl.to(`${s} > span`, { yPercent: -110, opacity: 0, duration: d, ease: EX }, t);
const pop = (s, t, d = .55) => { tl.set(s, { opacity: 1 }, t);
  tl.fromTo(`${s} > span`, { scale: .6, opacity: 0, transformOrigin: "50% 60%" }, { scale: 1, opacity: 1, duration: d, ease: "back.out(1.6)" }, t); };
const lab = (s, t, d = .5) => tl.fromTo(s, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: d, ease: SUP }, t);
const out = (lines, labs, t) => { lines.forEach((s, i) => sink(s, t + i * .04)); if (labs.length) tl.to(labs, { opacity: 0, duration: .3, ease: EX }, t); };
"""


def write(dirname, html):
    d = f'{R}/gfx/{dirname}'; os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(html)
    for f in ('hyperframes.json', 'package.json'):
        s = open(f'videos/0424-popups/{f}', encoding='utf-8').read().replace('0424-popups', f'0439-{dirname}')
        open(f'{d}/{f}', 'w', encoding='utf-8').write(s)
    print('wrote', d, len(html) // 1024, 'KB')


B, J = [], []
# P1 hook 0.15-2.20 (talking head): "maa-baap ki baat nahi sune" -> ignored your parents?
B += [label("p1a", "Didn’t listen to", 300, 40), line("p1b", "h", 'your <span class="g">parents?</span>', 352, 132)]
J.append("""lab("#p1a", 0.15); rise("#p1b", 0.45, .75);
out(["#p1b"], ["#p1a"], 1.92);""")
# P2 over Chabutra A (70-182 = 2.33-6.07 s; cut 160 = 5.33 s): night roaming -> the lathi
B += [label("p2a", 'Mission <span class="g">Chabutra</span> · Hyderabad', 286, 36),
      line("p2b", "h", "Out all night?", 336, fit("Out all night?", "h", 124)),
      line("p2c", "hi", "Then face the lathi.", 336 + 150, fit("Then face the lathi.", "hi", 112))]
J.append("""lab("#p2a", 2.62); rise("#p2b", 2.95);
rise("#p2c", 4.20, .7, "power3.out");
out(["#p2b", "#p2c"], ["#p2a"], 5.62);""")
# P3 5.45-10.15 (talking head; zoom-through 306-316 = 10.20-10.53 untouched)
B += [label("p3a", "Want to build a life?", 300, 40),
      line("p3b", "h", "Sleep at night.", 352, fit("Sleep at night.", "h", 128)),
      line("p3c", "hi", "Work by day.", 352 + 158, 124)]
J.append("""lab("#p3a", 5.95); rise("#p3b", 7.10);
rise("#p3c", 8.66, .7, "power3.out");
out(["#p3b", "#p3c"], ["#p3a"], 9.80);""")
# P4 over Chabutra B (label sits under the footage window, y 1296) (367-472 = 12.23-15.73 s; cut 381 = 12.70 s -> first move at 12.95)
B += [line("p4b", "h", "Shamed on", 300, 128), line("p4c", "hi", "the street.", 300 + 158, 124),
      label("p4d", 'Our <span class="g">own</span> children.', 1296, 42)]
J.append("""rise("#p4b", 13.10); rise("#p4c", 13.55, .7, "power3.out");
lab("#p4d", 14.50);
out(["#p4b", "#p4c"], ["#p4d"], 15.25);""")
# P5 16.60-20.80: "raat ke 12 baje kya discussion..." (zoom-through ends 16.53 s)
B += [label("p5a", "What talk at", 290, 40), line("p5b", "h big", '<span class="g">12 AM</span>', 330, 220),
      line("p5c", "h", "will change", 300, 124), line("p5d", "hi", "your life by morning?", 300 + 154, fit("your life by morning?", "hi", 112))]
J.append("""lab("#p5a", 16.62); pop("#p5b", 16.88, .6);
sink("#p5b", 18.80, .35); tl.to("#p5a", { opacity: 0, duration: .3, ease: EX }, 18.8);
rise("#p5c", 19.12); rise("#p5d", 19.80, .7, "power3.out");
out(["#p5c", "#p5d"], [], 20.62);""")
# P6 21.55-24.50: over Chabutra C (627-665) then the talking head; "aap jaise logon ke saath..."
B += [label("p6a", "Stay with people like that", 290, 38), line("p6b", "h", "You become", 340, 128),
      line("p6c", "hi", "just like them.", 340 + 158, fit("just like them.", "hi", 120))]
J.append("""lab("#p6a", 21.70); rise("#p6b", 23.40); rise("#p6c", 23.85, .7, "power3.out");
out(["#p6b", "#p6c"], ["#p6a"], 24.15);""")
# P7 close 25.05-end (punch-in cut 745 = 24.83 s); the outro dissolves in over it from 791 = 26.37 s
B += [line("p7b", "h", "Choose your friends", 310, fit("Choose your friends", "h", 116)),
      line("p7c", "hi", "wisely.", 310 + 150, 150)]
J.append("""rise("#p7b", 25.08); rise("#p7c", 25.78, .6, "power3.out");""")
# no source credit (user 2026-11-08: the faces are blurred, so the source isn't mentioned)
J.append(f'tl.set({{}}, {{}}, {DUR:.3f});')
write('popups', E.page("".join(B), JS0 + "\n".join(J), DUR, CSS))
POPS = [(0.15, 2.25), (2.62, 6.0), (5.62, 10.15), (13.1, 15.6), (16.62, 21.0), (21.6, 24.8), (25.08, DUR)]

# ------------------------------------------------------------------ captions (English, from the Hindi/Urdu)
CUES = [
    (10.37, 11.02, "That’s the only"), (11.02, 11.74, "way to fix"), (11.74, 12.68, "your life."),
    (15.75, 16.36, "Can’t understand it."),
]
for a, b, txt in CUES:
    assert len(txt.split()) <= 3, txt
    assert not any(p0 < b and a < p1 for p0, p1 in POPS), ("caption under a pop-up", txt)
popf = base64.b64encode(open('assets/fonts/poppins/Poppins-Bold.ttf', 'rb').read()).decode()
CY, SIZE, STROKE = 1392, 70, 20
cb, cj = [], []
for k, (a, b, txt) in enumerate(CUES):
    t = txt.replace("&", "&amp;")
    cb.append(f'<g id="c{k}" opacity="0"><text x="540" y="{CY}" class="cs">{t}</text><text x="540" y="{CY}" class="cf">{t}</text></g>')
    cj.append(f'tl.set("#c{k}", {{ opacity: 1 }}, {a:.3f}); tl.set("#c{k}", {{ opacity: 0 }}, {b:.3f});')
CCSS = f"""@font-face {{ font-family: CapPop; src: url(data:font/ttf;base64,{popf}); font-weight: 700; }}
#cap text {{ font-family: CapPop, sans-serif; font-weight: 700; font-size: {SIZE}px; text-anchor: middle; dominant-baseline: middle; letter-spacing: .005em; }}
#cap .cs {{ fill: #000; stroke: #000; stroke-width: {STROKE}px; stroke-linejoin: round; stroke-linecap: round; }}
#cap .cf {{ fill: #fff; }}"""
body = f'<svg id="cap" class="full" width="1080" height="1920" viewBox="0 0 1080 1920">{"".join(cb)}</svg>'
cj.append(f'tl.set({{}}, {{}}, {DUR:.3f});')
write('captions', E.page(body, "\n".join(cj), DUR, CCSS))
json.dump({"cues": CUES, "pops": POPS}, open(f'{R}/work/gfx_plan.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# guard: no animation start within 6 f of a cut / inside a zoom-through
for t in [float(x) for x in re.findall(r'(?:rise|sink|pop|lab|out)\([^)]*?([\d]+\.\d+)', "\n".join(J))]:
    f = t * 30
    if any(abs(f - c) < 6 for c in CUTS) or any(a - 3 <= f <= b for a, b in ZT):
        print(f"WARN animation at {t:.2f}s (frame {f:.0f}) near a cut")
