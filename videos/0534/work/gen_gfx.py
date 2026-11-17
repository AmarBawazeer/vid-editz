"""Reel 0534 "dard / merit" (cinematic pass) graphics -> HyperFrames projects (timeline seconds, 1128 f @30 = footage; the outro covers after):
  gfx/popups   heavy house look (white Fraunces, black outline, gold key words, layered letter shadow, NO plate/scrim).
               Seated Felix desk shot: hair starts y ~690 (lower when punched in), logo y 64-209 right -> band y 250-640.
  gfx/captions Poppins Bold white, black OUTER stroke, 2-3 words per cue, static, only where no pop-up is on screen.
Rules: nothing animates within 6 f of a footage cut or inside a zoom-through window. Usage (repo root): python -X utf8 videos/0534/work/gen_gfx.py"""
import base64, json, os, re, sys
sys.path.insert(0, 'scripts')
import editorial_mg as E
from editorial_mg import line, label, fit

R = 'videos/0534'; END = 1128; DUR = END / 30
CUTS = [224, 300, 439, 570, 658, 853, 1008]
ZT = [(219, 230), (295, 306), (434, 445), (565, 576), (1003, 1014)]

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
  tl.fromTo(`${s} > span`, { yPercent: 110, opacity: 0, filter: "blur(14px)" }, { yPercent: 0, opacity: 1, filter: "blur(0px)", duration: d, ease: e }, t); };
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
        s = open(f'videos/0424-popups/{f}', encoding='utf-8').read().replace('0424-popups', f'0534-{dirname}')
        open(f'{d}/{f}', 'w', encoding='utf-8').write(s)
    print('wrote', d, len(html) // 1024, 'KB')


B, J = [], []
Y0, Y1, Y2 = 300, 352, 510
# P1 hook 0.2-5.6: "jo deserving nahi rehta, usko agar badi position pe bitha diye, to une zulm karne lag jata" (boss B-roll 62-170)
B += [label("p1a", 'The <span class="g">wrong</span> person', Y0, 40),
      line("p1b", "h", "Not deserving,", Y1, fit("Not deserving,", "h", 128)),
      line("p1c", "hi", "yet in power?", Y2, fit("yet in power?", "hi", 128)),
      line("p1d", "h", 'He turns <span class="g">cruel.</span>', 400, fit("He turns cruel.", "h", 132))]
J.append("""lab("#p1a", 0.20); rise("#p1b", 0.40, .8);
rise("#p1c", 2.42, .7, "power3.out");
out(["#p1b", "#p1c"], ["#p1a"], 3.85);
rise("#p1d", 4.50, .65);
out(["#p1d"], [], 5.60);""")
# P2 7.8-10.0 (punch-in piece B): "koi hamdardi bhi nahi rehti doosron ke liye"
B += [line("p2b", "h", "No empathy", Y1 - 20, 136), line("p2c", "hi", "for anyone else.", Y2 - 20, fit("for anyone else.", "hi", 124))]
J.append("""rise("#p2b", 7.80); rise("#p2c", 8.48, .7, "power3.out");
out(["#p2b", "#p2c"], [], 9.55);""")
# P3 10.5-14.6: "isliye merit pe logon ko job dena, aur haqdaar ko uska position dena" (interview B-roll 318-398)
B += [line("p3b", "h", 'Hire on <span class="g">merit.</span>', 400, fit("Hire on merit.", "h", 140)),
      line("p3c", "h", "Give the rightful", Y1 - 20, fit("Give the rightful", "h", 122)),
      line("p3d", "hi", "their place.", Y2 - 20, 136)]
J.append("""rise("#p3b", 10.58);
out(["#p3b"], [], 12.02);
rise("#p3c", 12.42); rise("#p3d", 13.22, .7, "power3.out");
out(["#p3c", "#p3d"], [], 14.18);""")
# P4 15.05-18.75: "kyunki dard sirf uske paas rehta jo mehnat karke koi muqaam haasil karta" (grinder B-roll 500-563)
B += [line("p4b", "h", 'Only they <span class="g">feel</span> it,', Y1 - 20, fit("Only they feel it,", "h", 124)),
      line("p4c", "hi", "who worked for it.", Y2 - 20, fit("who worked for it.", "hi", 124))]
J.append("""rise("#p4b", 15.05); rise("#p4c", 16.92, .7, "power3.out");
out(["#p4b", "#p4c"], [], 18.35);""")
# P5 19.3-21.6: "aur business mein bhi dard rakhna bahut zaroori rehta"
B += [line("p5b", "h", "Business needs", Y1 - 20, fit("Business needs", "h", 128)), line("p5c", "hi", "a heart, too.", Y2 - 20, 136)]
J.append("""rise("#p5b", 19.30); rise("#p5c", 20.30, .7, "power3.out");
out(["#p5b", "#p5c"], [], 21.20);""")
# P6 22.85-26.1: "aaj bahut se EV bike companies khulte aur band bhi ho rahe" (workshop 644-742 -> shut outlet 730-790)
B += [label("p6a", 'EV bike <span class="g">companies</span>', Y0, 40),
      line("p6b", "h", "Many open,", Y1, 132), line("p6c", "hi", "many shut down.", Y2, fit("many shut down.", "hi", 124))]
J.append("""lab("#p6a", 22.85); rise("#p6b", 23.55);
rise("#p6c", 24.56, .7, "power3.out");
out(["#p6b", "#p6c"], ["#p6a"], 25.72);""")
# P7 26.3-28.4: "ye log business sirf profit and loss hai samjhe the"
B += [line("p7b", "h", "Not just", Y1 - 20, 132), line("p7c", "hi", "profit &amp; loss.", Y2 - 20, fit("profit & loss.", "hi", 136))]
J.append("""rise("#p7b", 26.32); rise("#p7c", 26.98, .7, "power3.out");
out(["#p7b", "#p7c"], [], 27.72);""")
# P8 28.75-30.2 over the rupee B-roll (839-915): "logon ke paise barbaad kare"
B += [line("p8b", "h", "People’s money,", Y1 - 20, fit("People’s money,", "h", 128)), line("p8c", "hi", "wasted.", Y2 - 20, 150)]
J.append("""rise("#p8b", 28.75); rise("#p8c", 29.45, .6, "power3.out");
out(["#p8b", "#p8c"], [], 30.02);""")
# P9 close 33.95-end (final push-in): "logon ke paison ka dard rakhna chahiye, aap koi bhi business kariye"; the outro dissolves in at 1112
B += [label("p9a", 'Whatever your <span class="g">business</span>', Y0, 40),
      line("p9b", "h", "Feel the weight of", Y1, fit("Feel the weight of", "h", 118)),
      line("p9c", "hi", "people’s money.", Y2, fit("people’s money.", "hi", 128))]
J.append("""rise("#p9b", 33.98, .8); rise("#p9c", 34.62, .7, "power3.out"); lab("#p9a", 36.05);""")
J.append(f'tl.set({{}}, {{}}, {DUR:.3f});')
write('popups', E.page("".join(B), JS0 + "\n".join(J), DUR, CSS))
POPS = [(0.20, 4.25), (4.50, 6.0), (7.80, 9.95), (10.58, 12.4), (12.42, 14.58), (15.05, 18.75), (19.30, 21.6), (22.85, 26.12), (26.32, 28.12),
        (28.75, 30.42), (33.98, DUR)]

# ------------------------------------------------------------------ captions (English, from the Hindi/Urdu)
CUES = [
    (6.02, 7.42, "And such people"),                                   # "aur aise insaan ke paas" -> P2 "No empathy"
    (30.44, 31.28, "earned people’s curses,"), (31.34, 32.58, "then shut down"), (32.68, 33.48, "or made losses."),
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
