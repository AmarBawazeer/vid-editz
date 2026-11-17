"""Reel 0540 "sales job" graphics -> HyperFrames projects (timeline seconds, 1361 f @30 = footage; the outro covers after):
  gfx/popups  FRONT layer. House look (white Fraunces, black outline, gold italic key words, layered letter shadow, NO plate/scrim)
              with the cinematic motion set: per-word focus pull (blur -> sharp), slow push-in drift on every hold, anamorphic
              gold streak on the hero beats, glint on gold words, blur-out exits.
  gfx/behind  BEHIND layer (sits under the presenter cutout): giant "SALES" on the hook, giant "36" on the close.
Standing shot: hair starts y ~620 (535-590 when punched in), logo y 64-209 right -> band y 246-560.
No captions track: every spoken line is carried by a pop-up (captions never sit under a pop-up).
Rules: nothing animates within 6 f of a footage cut or inside a crash-zoom window. Usage (repo root): python -X utf8 videos/0540/work/gen_gfx.py"""
import json, os, re, sys
sys.path.insert(0, 'scripts')
import editorial_mg as E
from editorial_mg import label, fit

R = 'videos/0540'; END = 1298; DUR = END / 30
CUTS = [137, 213, 386, 475, 518, 554, 648, 790, 869, 918, 979, 1079, 1131, 1161, 1244]     # zero-pause cut: 16 pieces
HIDDEN = [475, 518, 554, 869, 1131, 1161]            # these sit inside an opaque B-roll: nothing to see, so type may move there
ZT = [(208, 219), (785, 796), (974, 985)]

SH = "0 3px 4px rgba(0,0,0,.7), 0 8px 20px rgba(0,0,0,.55), 0 18px 46px rgba(0,0,0,.45)"
CSS = f"""
.grp {{ position: absolute; inset: 0; transform-origin: 540px 420px; }}
.cl {{ position: absolute; white-space: nowrap; line-height: 1.38; }}
.cl .w {{ display: inline-block; opacity: 0; will-change: transform, filter, opacity; }}
.cl .gi {{ display: inline-block; }}
.cl.h, .cl.hi {{ color: #FFFFFF; font-weight: 760; -webkit-text-stroke: 10px #000; paint-order: stroke fill;
  stroke-linejoin: round; text-shadow: {SH}; letter-spacing: -0.005em; opacity: 1; }}
.cl.hi, .cl .g {{ color: #F4C430; }}
.cl.hi {{ font-family: EdSerifI, serif; font-style: italic; font-weight: 720; }}
.cl.big {{ line-height: 1; -webkit-text-stroke: 14px #000; }}
.lab {{ color: #FFFFFF; font-weight: 800; opacity: 1; letter-spacing: .16em; -webkit-text-stroke: 7px #000; paint-order: stroke fill;
  text-shadow: {SH}; }}
.lab .g {{ color: #F4C430; }}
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


def cl(i, kind, text, top, size, extra=""):
    """One line of words; *word* = gold. kind 'h' white serif / 'hi' gold italic. Every word is a focus-pull unit."""
    ws = []
    for w in text.split(" "):
        g = w.startswith("*"); w = w.strip("*").replace("&", "&amp;")
        inner = f'<span class="gi{" g" if g else ""}">{w}</span>' if (g or kind == "hi") else w
        ws.append(f'<span class="w">{inner}</span>')
    return f'<div class="cl c {kind} {extra}" id="{i}" style="top:{top}px;font-size:{size}px">{" ".join(ws)}</div>'


def fz(text, kind, size, maxw=880):
    return fit(text.replace("*", ""), kind, size, maxw)


J = []
a = lambda t, d, what, js: (ANIMS.append((t, d, what)), J.append(js))[1]
fin = lambda s, t, n, d=.8, st=.09: a(t, d + st * (n - 1), s, f'focusIn("{s}", {t}, {d}, {st});')
fout = lambda sels, t: a(t, .36, sels[0] + " out", f'focusOut({json.dumps(sels)}, {t});')
labin = lambda s, t: a(t, .6, s, f'lab("{s}", {t});')
labout = lambda s, t: a(t, .3, s + " out", f'labOut("{s}", {t});')
free = lambda js: J.append(js)     # drift / glint / flare never change what is readable: not cut-checked


def group(g, html, t0, t1, k=1.05):
    GRP[g] = f'<div class="grp" id="{g}">{html}</div>'
    free(f'drift("#{g}", {t0}, {t1 - t0 + .4:.2f}, {k});')


Y0, Y1, Y2 = 246, 296, 432          # label + two lines
T1, T2 = 268, 412                   # two lines, no label

# ---------------------------------------------------------------- FRONT
# P1 0.3-3.6 (piece 1, he stands left, giant SALES behind him): "Sometimes a good sales executive cannot be a good sales manager"
group("p1", cl("p1b", "h", "A good sales *executive*", 250, fz("A good sales executive", "h", 104)) +
      cl("p1c", "hi", "isn’t a good manager.", 392, fz("isn’t a good manager.", "hi", 104)), 0.3, 3.3)
fin("#p1b", 0.32, 4); fin("#p1c", 1.82, 4); free('flare(535, 1.82);'); free('glint("#p1c", 2.2);')
fout(["#p1b", "#p1c"], 3.25)
# P2 4.78-7.8 (piece 2 punch-in, exits after the crash zoom 213): "and same way, good sales manager cannot be a good business owner"
group("p2", cl("p2b", "h", "A good sales *manager*", T1, fz("A good sales manager", "h", 104)) +
      cl("p2c", "hi", "isn’t a good owner.", T2, fz("isn’t a good owner.", "hi", 108)), 4.78, 7.8)
fin("#p2b", 4.78, 4, .6, .07); fin("#p2c", 5.72, 4, .7, .07); free('glint("#p2c", 6.0);')
fout(["#p2b", "#p2c"], 7.42)
# P3 7.85-10.8 (sales pitch B-roll 228-300): "aap mein se kitne log sales ki job mauka milne par bhi nahi kare"
group("p3", cl("p3b", "h", "Offered a *sales* job,", T1, fz("Offered a sales job,", "h", 110)) +
      cl("p3c", "hi", "how many say no?", T2, fz("how many say no?", "hi", 112)), 7.85, 10.8)
fin("#p3b", 7.85, 4); fin("#p3c", 9.05, 4); free('flare(556, 9.05);'); free('glint("#p3c", 9.4);')
fout(["#p3b", "#p3c"], 10.42)
# P4 10.9-15.9: "kyunki sales ki job karne sabr chahiye | jawab dehi chahiye rehti, aur targets achieve karna padta" (graph B-roll from 425)
# the three demands stack up one by one; the third lands over the B-roll
group("p4", label("p4a", 'A sales job <span class="g">takes</span>', 246, 40) +
      cl("p4b", "h", "Patience.", 290, 114) + cl("p4c", "h", "Accountability.", 424, 114) +
      cl("p4d", "hi", "Targets.", 558, 124), 10.9, 15.9, 1.05)
labin("#p4a", 10.9)
fin("#p4b", 11.9, 1, .7); fin("#p4c", 13.1, 1, .7)
fin("#p4d", 14.45, 1, .7); free('flare(650, 14.45);'); free('glint("#p4d", 14.8);')
fout(["#p4b", "#p4c", "#p4d"], 15.52); labout("#p4a", 15.52)
# P5 16.0-18.8 (graph -> worried-man B-roll): "jo shuru ke kuch saal | ek failure jaisa feel hota"
group("p5", cl("p5b", "h", "The first few years", T1, fz("The first few years", "h", 110)) +
      cl("p5c", "hi", "feel like failure.", T2, fz("feel like failure.", "hi", 116)), 16.0, 18.8)
fin("#p5b", 16.0, 4, .75, .08); fin("#p5c", 17.3, 3); free('glint("#p5c", 17.6);')
fout(["#p5b", "#p5c"], 18.42)
# P6 18.9-22.2: "poore efforts daalne ke baad bhi targets achieve nahi hote baaz waqt" (exits after the cut 648)
group("p6", cl("p6b", "h", "Full effort.", T1, 116) + cl("p6c", "hi", "Target still missed.", T2, fz("Target still missed.", "hi", 110)), 18.9, 22.2)
fin("#p6b", 18.9, 2); fin("#p6c", 20.0, 3); free('glint("#p6c", 20.3);')
fout(["#p6b", "#p6c"], 21.82)
# P7 22.25-26.0 (piece 8 punch-in, management B-roll 704-780): "lekin phir bhi kaam karna padta, aur management ke saamne baithna padta jawab dene"
group("p7", cl("p7b", "h", "Still, you *show* *up*", T1, fz("Still, you show up", "h", 112)) +
      cl("p7c", "hi", "and face management.", T2, fz("and face management.", "hi", 108)), 22.25, 26.0)
fin("#p7b", 22.25, 4); fin("#p7c", 23.6, 3); free('glint("#p7c", 23.9);')
fout(["#p7b", "#p7c"], 25.62)
# P8 26.7-30.35 (after the crash zoom 790, handshake B-roll 846-908): "ye sab cheezon se guzarne ke baad aapke sales aasaani se hone lag jaate"
group("p8", cl("p8b", "h", "Get through all this,", T1, fz("Get through all this,", "h", 108)) +
      cl("p8c", "hi", "and sales come easy.", T2, fz("and sales come easy.", "hi", 108)), 26.7, 30.35)
fin("#p8b", 26.7, 4); fin("#p8c", 28.6, 4); free('flare(556, 28.6);'); free('glint("#p8c", 28.95);')
fout(["#p8b", "#p8c"], 29.98)
# P9 30.82-32.3 (piece 11 punch-in): "targets overshoot bhi hone lag jaate"
group("p9", label("p9a", 'Then your <span class="g">targets?</span>', 250, 40) + cl("p9b", "hi", "Overshoot.", 300, 156, "big"), 30.82, 32.3, 1.07)
labin("#p9a", 30.82); fin("#p9b", 31.18, 1, .7); free('flare(482, 31.18);'); free('glint("#p9b", 31.45);')
fout(["#p9b"], 31.96); labout("#p9a", 31.96)
# P10 32.95-36.55 (after the crash zoom 979; exits after the cut 1079): "zyadatar log bas ye sab nahi karne ke liye doosre jobs karte"
group("p10", cl("p10b", "h", "To avoid all this,", T1, fz("To avoid all this,", "h", 110)) +
      cl("p10c", "hi", "most pick other jobs.", T2, fz("most pick other jobs.", "hi", 106)), 32.95, 36.55)
fin("#p10b", 32.95, 4); fin("#p10c", 34.6, 4); free('glint("#p10c", 34.95);')
fout(["#p10b", "#p10c"], 36.2)
# P11 36.65-39.35 (salary B-roll 1090-1185): "lekin zyada paise | sales wale kamate"
group("p11", cl("p11b", "h", "But the bigger money?", T1, fz("But the bigger money?", "h", 104)) +
      cl("p11c", "hi", "Sales earns it.", T2, fz("Sales earns it.", "hi", 124)), 36.65, 39.35)
fin("#p11b", 36.65, 4, .7, .08); fin("#p11c", 37.8, 3, .7, .08); free('flare(560, 37.8);'); free('glint("#p11c", 38.1);')
fout(["#p11b", "#p11c"], 39.0)
# P12 close 39.45-end (accounts B-roll 1175-1236, then giant 36 BEHIND him from 41.68): "isliye accounts aur sales ka hamesha | 36 ka aankda rehta"
group("p12", label("p12a", 'Accounts <span class="g">vs</span> Sales', 258, 46), 39.45, DUR, 1.04)
labin("#p12a", 39.45)
free(f'tl.set({{}}, {{}}, {DUR:.3f});')


def write(dirname, html):
    d = f'{R}/gfx/{dirname}'; os.makedirs(d, exist_ok=True)
    open(f'{d}/index.html', 'w', encoding='utf-8').write(html)
    for f in ('hyperframes.json', 'package.json'):
        s = open(f'videos/0424-popups/{f}', encoding='utf-8').read().replace('0424-popups', f'0540-{dirname}')
        open(f'{d}/{f}', 'w', encoding='utf-8').write(s)
    print('wrote', d, len(html) // 1024, 'KB')


write('popups', E.page("".join(GRP.values()), JS0 + "\n".join(J), DUR, CSS))
front = list(ANIMS)

# ---------------------------------------------------------------- BEHIND (under the presenter cutout)
ANIMS.clear(); J.clear(); GRP.clear()
BCSS = CSS + """
.cl.bh { line-height: 1; -webkit-text-stroke: 16px #000; letter-spacing: .01em; }
.cl.bh .w { margin: 0 -0.02em; }
"""
sal = "".join(f'<span class="w">{c}</span>' for c in "SALES")
d36 = lambda c: f'<span class="w"><span class="gi g">{c}</span></span>'
BEH = {"sales": (6, 110), "n36": (1244, END)}                      # frames each word is on (cutout clips cover these)
# SALES: his head (x 260-480, y 710-1000) hides part of the S-A; 36: the digits flank his head (x 400-740, top y 690) and tuck behind it
body = (f'<div class="grp" id="b1" style="transform-origin:560px 800px"><div class="cl c h bh" id="b1w" style="top:650px;font-size:300px;left:20px">{sal}</div></div>'
        f'<div class="grp" id="b2" style="transform-origin:570px 700px">'
        f'<div class="cl c hi bh n36" style="top:380px;font-size:580px;left:-285px">{d36(3)}</div>'
        f'<div class="cl c hi bh n36" style="top:380px;font-size:580px;left:300px">{d36(6)}</div></div>')
J.append("""
tl.fromTo("#b1w .w", { opacity: 0, filter: "blur(30px)", scale: 1.35 }, { opacity: 1, filter: "blur(0px)", scale: 1, duration: 1.0, ease: "expo.out", stagger: .07 }, 0.28);
tl.fromTo("#b1", { scale: 1 }, { scale: 1.07, duration: 3.5, ease: "none", immediateRender: false }, 0.28);
tl.to("#b1w .w", { opacity: 0, filter: "blur(24px)", scale: 1.08, duration: .4, ease: "power2.in", stagger: .02 }, 3.2);
tl.fromTo(".n36 .w", { opacity: 0, filter: "blur(34px)", scale: 1.5 }, { opacity: 1, filter: "blur(0px)", scale: 1, duration: .9, ease: "expo.out", stagger: .1 }, 41.68);
tl.fromTo("#b2", { scale: 1 }, { scale: 1.06, duration: 1.6, ease: "none", immediateRender: false }, 41.68);
""")
J.append(f'tl.set({{}}, {{}}, {DUR:.3f});')
write('behind', E.page(body, JS0 + "\n".join(J), DUR, BCSS))

json.dump({"behind": BEH}, open(f'{R}/work/gfx_plan.json', 'w', encoding='utf-8'), indent=1)
bad = 0
for t, d, what in front:
    f0, f1 = t * 30, (t + d) * 30
    if any(f0 < c + 6 and f1 > c - 6 for c in CUTS if c not in HIDDEN) or any(f0 <= b and f1 >= x - 3 for x, b in ZT):
        print(f"WARN {what} animates {t:.2f}-{t + d:.2f}s (frames {f0:.0f}-{f1:.0f}) near a cut"); bad += 1
print("cut check:", "OK" if not bad else f"{bad} warnings")
