"""Reel 0533 "help yourself first" graphics -> HyperFrames projects (timeline seconds, 903 f @30 = footage; the outro covers after):
  gfx/popups   heavy house look (white Fraunces, black outline, gold key words, layered letter shadow, NO plate/scrim).
               Seated Felix desk shot: hair starts y ~690 (lower when punched in), logo y 64-209 right -> band y 250-640.
  gfx/captions Poppins Bold white, black OUTER stroke, 2-3 words per cue, static, only where no pop-up is on screen.
Rules: nothing animates within 6 f of a footage cut or inside a zoom-through window. Usage (repo root): python -X utf8 videos/0533/work/gen_gfx.py"""
import base64, json, os, re, sys
sys.path.insert(0, 'scripts')
import editorial_mg as E
from editorial_mg import line, label, fit

R = 'videos/0533'; END = 903; DUR = END / 30
CUTS = [276, 506, 634, 752]
ZT = [(271, 282), (501, 512), (747, 758)]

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
"""
JS0 = """
const rise = (s, t, d = .7, e = EN) => { tl.set(s, { opacity: 1 }, t);
  tl.fromTo(`${s} > span`, { yPercent: 110, opacity: 0 }, { yPercent: 0, opacity: 1, duration: d, ease: e }, t); };
const sink = (s, t, d = .38) => tl.to(`${s} > span`, { yPercent: -110, opacity: 0, duration: d, ease: EX }, t);
const lab = (s, t, d = .5) => tl.fromTo(s, { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: d, ease: SUP }, t);
const out = (lines, labs, t) => { lines.forEach((s, i) => sink(s, t + i * .04)); if (labs.length) tl.to(labs, { opacity: 0, duration: .3, ease: EX }, t); };
// "draw the line": a bold gold stroke with a black outline that draws itself left -> right
const bar = (x0, x1, y, t, d, tout) => { [["#000", 24], ["#F4C430", 11]].forEach(([c, w]) => {
  const p = el("path", { d: `M${x0} ${y} H${x1}`, stroke: c, "stroke-width": w, "stroke-linecap": "round", opacity: 0 }, G());
  tl.set(p, { opacity: 1 }, t);
  tl.fromTo(p, { scaleX: 0, svgOrigin: `${x0} ${y}` }, { scaleX: 1, duration: d, ease: DRAW, immediateRender: false }, t);
  tl.to(p, { opacity: 0, duration: .3, ease: EX }, tout); }); };
"""


def write(dirname, html):
    d = f'{R}/gfx/{dirname}'; os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(html)
    for f in ('hyperframes.json', 'package.json'):
        s = open(f'videos/0424-popups/{f}', encoding='utf-8').read().replace('0424-popups', f'0533-{dirname}')
        open(f'{d}/{f}', 'w', encoding='utf-8').write(s)
    print('wrote', d, len(html) // 1024, 'KB')


B, J = [], []
# P1 hook 0.15-5.4: "jab tak aap khud apne aapki aur apne gharwalon ko financially secure nahi kar rahe" (family B-roll 66-150)
B += [label("p1a", 'First, <span class="g">financially</span>', 300, 40),
      line("p1b", "h", "Secure yourself", 352, fit("Secure yourself", "h", 128)),
      line("p1c", "hi", "&amp; your family.", 352 + 158, fit("& your family.", "hi", 124))]
J.append("""lab("#p1a", 0.15); rise("#p1b", 0.40, .75);
rise("#p1c", 2.55, .7, "power3.out");
out(["#p1b", "#p1c"], ["#p1a"], 5.05);""")
# P2 over the worker B-roll (291-357 = 9.70-11.90): "mehnat karne wale insaan ki madad zaroor kariye"
B += [line("p2b", "h", "Help the", 330, 132), line("p2c", "hi", "hardworking.", 330 + 160, fit("hardworking.", "hi", 132))]
J.append("""rise("#p2b", 9.95); rise("#p2c", 10.40, .7, "power3.out");
out(["#p2b", "#p2c"], [], 11.50);""")
# P3 13.4-16.7: "kaam hi nahi karna chahta" (idle B-roll 394-446) -> "uski madad karke bhi bekaar hai"
B += [line("p3b", "h", "Won’t even work?", 330, fit("Won’t even work?", "h", 120)),
      line("p3c", "hi", "Your help is wasted.", 330 + 152, fit("Your help is wasted.", "hi", 112))]
J.append("""rise("#p3b", 13.40); rise("#p3c", 15.05, .7, "power3.out");
out(["#p3b", "#p3c"], [], 16.30);""")
# P4 17.2-20.9: "aksar log doosron ki madad kar rahe samajh ke apne aapko barbaad kar liye" (wallet B-roll from 584 = 19.47)
B += [label("p4a", "Many people", 300, 40), line("p4b", "h", "Help others,", 352, 128),
      line("p4c", "hi", "ruin themselves.", 352 + 158, fit("ruin themselves.", "hi", 120))]
J.append("""lab("#p4a", 17.20); rise("#p4b", 17.45);
rise("#p4c", 19.62, .7, "power3.out");
out(["#p4b", "#p4c"], ["#p4a"], 20.50);""")
# P5 21.45-24.85: "bahut late samajh mein aata" (regret B-roll to 692) -> "phir baad mein afsos karte rehte"
B += [line("p5b", "h", "They realise", 330, 124), line("p5c", "hi", "too late.", 330 + 156, 140),
      line("p5d", "h", 'Then only <span class="g">regret.</span>', 400, fit("Then only regret.", "h", 124))]
J.append("""rise("#p5b", 21.45); rise("#p5c", 21.90, .7, "power3.out");
out(["#p5b", "#p5c"], [], 22.95);
rise("#p5d", 23.36);
out(["#p5d"], [], 24.42);""")
# P6 25.32-26.85: "you need to draw the line" (punch-in 1.18 after the zoom-through at 752)
B += [line("p6b", "h", 'Draw the <span class="g">line.</span>', 372, fit("Draw the line.", "h", 150))]
J.append("""rise("#p6b", 25.32, .6); bar(110, 970, 606, 25.50, .7, 26.45);
out(["#p6b"], [], 26.45);""")
# P7 close 26.9-end: "pehle khud ki madad to kariye, baad mein doosron ki"; the outro dissolves in from 879 = 29.3 s
B += [line("p7b", "h", "First, yourself.", 340, fit("First, yourself.", "h", 128)),
      line("p7c", "hi", "Then others.", 340 + 158, 132)]
J.append("""rise("#p7b", 26.92); rise("#p7c", 28.20, .65, "power3.out");""")
J.append(f'tl.set({{}}, {{}}, {DUR:.3f});')
write('popups', E.page("".join(B), JS0 + "\n".join(J), DUR, CSS))
POPS = [(0.15, 5.45), (9.95, 11.9), (13.4, 16.7), (17.2, 20.9), (21.45, 24.85), (25.32, 26.85), (26.92, DUR)]

# ------------------------------------------------------------------ captions (English, from the Hindi/Urdu)
CUES = [
    (5.51, 6.30, "Until then,"), (6.30, 7.20, "you can’t help"), (7.20, 8.06, "anyone else."),
    (8.12, 8.96, "And you shouldn’t."),
    (11.95, 13.06, "But someone idle,"),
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

for t in [float(x) for x in re.findall(r'(?:rise|sink|lab|out|bar)\([^)]*?([\d]+\.\d+)', "\n".join(J))]:
    f = t * 30
    if any(abs(f - c) < 6 for c in CUTS) or any(a - 3 <= f <= b for a, b in ZT):
        print(f"WARN animation at {t:.2f}s (frame {f:.0f}) near a cut")
