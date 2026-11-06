"""IMG_0359 cover layers (paper-collage language of the reel's pop-ups).
Writes cover_back.html + cover_front.html (HyperFrames, 1080x1920, fonts inlined) and, with --preview <bg.png>,
renders both with headless Chrome and composites bg + back + abid_cut + front -> scan/preview.png.
Run: PYTHONPATH=<rembg-venv site-packages> Python312 -X utf8 make_cover.py [--preview bg.png]"""
import base64, os, subprocess, sys
from PIL import Image, ImageFont

C = os.path.dirname(os.path.abspath(__file__)) + '/'
ROOT = os.path.abspath(C + '../../../../') + '/'
FD = ROOT + 'videos/dilse-popups/assets/fonts/'
FONTS = {'SpartanBlack': FD + 'LeagueSpartan-Black.ttf', 'Spartan': FD + 'LeagueSpartan-ExtraBold.ttf',
         'LucidaFaxDI': FD + 'LucidaFax-DemiboldItalic.ttf', 'Marker': ROOT + 'assets/fonts/permanent-marker/PermanentMarker-Regular.ttf'}

# --- design targets (shared with cover_notes.txt) ---
SRC_FACE = (440, 840)   # face centre in abid_cut.png (1080x1920 frame of IMG_0359 @ 21.4 s)
FACE = (540, 822)       # where the face lands on the cover
S = 1.15                # cutout scale
LOGO = (780, 722, 1030, 872)   # free box for the Felix logo (x0, y0, x1, y1)

# giant word: per-letter paper cut-outs, laid out with real font metrics
WORD, WSIZE, WBASE = 'ALTITUDE', 232, 626
f = ImageFont.truetype(FONTS['SpartanBlack'], WSIZE)
adv = [f.getlength(ch) for ch in WORD]
track = -6
total = sum(adv) + track * (len(WORD) - 1)
x = (1080 - total) / 2
ROT = [-5, 3, -2, 4, -3, 2, -4, 5]
DY = [6, -8, 4, -4, 8, -6, 2, -10]
letters = []
for i, ch in enumerate(WORD):
    letters.append((ch, round(x + adv[i] / 2, 1), WBASE + DY[i], ROT[i]))
    x += adv[i] + track

b64 = lambda p: base64.b64encode(open(p, 'rb').read()).decode()
HEAD = ('<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">\n'
        '<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>\n'
        + ''.join(f'@font-face {{ font-family: {n}; src: url(data:font/ttf;base64,{b64(p)}); }}\n' for n, p in FONTS.items()) +
        """* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: transparent; }
.clip { position: absolute; inset: 0; visibility: hidden; }
svg.full { position: absolute; left: 0; top: 0; overflow: visible; }
</style></head><body><div class="clip" data-start="0" data-duration="1" data-track-index="0">
<svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920"><defs>
<pattern id="ht" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="5" cy="5" r="1.7" fill="#000" opacity=".16"/></pattern>
<pattern id="htw" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="7" cy="7" r="2.6" fill="#fff4d6" opacity=".22"/></pattern>
<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffd21f" stop-opacity=".55"/><stop offset=".45" stop-color="#ffb21f" stop-opacity=".22"/><stop offset="1" stop-color="#ffb21f" stop-opacity="0"/></radialGradient>
<linearGradient id="topdark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0b0b" stop-opacity=".55"/><stop offset=".55" stop-color="#0b0b0b" stop-opacity=".12"/><stop offset="1" stop-color="#0b0b0b" stop-opacity="0"/></linearGradient>
</defs><g id="g"></g></svg>
</div>
<script>
const NS = "http://www.w3.org/2000/svg";
const el = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; };
const G = () => document.querySelector("#g");
let seed = SEEDV; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, jit = (a) => (rnd() * 2 - 1) * a;
// same helpers as the reel's pop-ups (videos/img0359/popups): paper cut-out, ink, masking tape
function paper(d, fill = "#f4ead5", p = G()) {
  const g = el("g", {}, p);
  el("path", { d, fill: "rgba(0,0,0,.35)", transform: "translate(7 8)", stroke: "rgba(0,0,0,.35)", "stroke-width": 12, "stroke-linejoin": "round" }, g);
  el("path", { d, fill: "#ffffff", stroke: "#ffffff", "stroke-width": 12, "stroke-linejoin": "round" }, g);
  el("path", { d, fill }, g);
  el("path", { d, fill: "url(#ht)" }, g);
  return g;
}
const ink = (d, g, w = 6, c = "#0b0b0b", fill = "none") => el("path", { d, fill, stroke: c, "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round" }, g);
function tape(x, y, w = 130, rot = -14, p = G()) {
  const h = 38;
  const g = el("g", { transform: `translate(${x} ${y}) rotate(${rot})` }, p);
  el("path", { d: `M${-w / 2} ${-h / 2} H${w / 2} L${w / 2 + 6} ${-h / 4} L${w / 2} 0 L${w / 2 + 6} ${h / 4} L${w / 2} ${h / 2} H${-w / 2} L${-w / 2 - 6} ${h / 4} L${-w / 2} 0 L${-w / 2 - 6} ${-h / 4} Z`,
    fill: "#efe4c4", "fill-opacity": .9, stroke: "rgba(0,0,0,.18)", "stroke-width": 2 }, g);
  el("path", { d: `M${-w / 2 + 8} ${-h / 2 + 9} H${w / 2 - 8}`, stroke: "rgba(255,255,255,.55)", "stroke-width": 4 }, g);
  return g;
}
// torn-paper rectangle: jagged top/bottom edges
function torn(x0, y0, x1, y1, a = 7, step = 22) {
  let d = `M${x0} ${y0 + jit(a)}`;
  for (let x = x0 + step; x < x1; x += step) d += ` L${x} ${y0 + jit(a)}`;
  d += ` L${x1} ${y0 + jit(a)} L${x1 + jit(3)} ${(y0 + y1) / 2} L${x1} ${y1 + jit(a)}`;
  for (let x = x1 - step; x > x0; x -= step) d += ` L${x} ${y1 + jit(a)}`;
  return d + ` L${x0} ${y1 + jit(a)} L${x0 + jit(3)} ${(y0 + y1) / 2} Z`;
}
const txt = (s, a, p) => { const t = el("text", a, p); t.textContent = s; return t; };
const burst = (cx, cy, r0, r1, n = 8) => { let q = ""; for (let k = 0; k < n; k++) { const a = k / n * Math.PI * 2 + .2; q += `M${cx + Math.cos(a) * r0} ${cy + Math.sin(a) * r0} L${cx + Math.cos(a) * r1} ${cy + Math.sin(a) * r1} `; } return q; };
""")
TAIL = """
const tl = gsap.timeline({ paused: true }); tl.to({}, { duration: 1 }, 0);
window.__timelines = window.__timelines || {}; window.__timelines["main"] = tl;
</script></body></html>"""

mf = ImageFont.truetype(FONTS['Marker'], 48)
NX0 = 64; w1, w2, w3 = mf.getlength('YOUR '), mf.getlength('ATTITUDE'), mf.getlength(' SHOWS YOUR')
NOTE = dict(x0=NX0, x1=round(NX0 + 26 + w1 + w2 + w3 + 26), xa=round(NX0 + 26 + w1), xe=round(NX0 + 26 + w1 + w2))
LETTERS_JS = 'const NOTE = ' + str(NOTE).replace("'", '"') + ';' + 'const LET = ' + str([[c, x, y, r] for c, x, y, r in letters]).replace("'", '"') + ';'

back_js = LETTERS_JS + f"""
const g = G();
// darken the sky a touch so the cream paper + yellow word pop, plus a warm glow behind him
el("rect", {{ x: 0, y: 0, width: 1080, height: 1100, fill: "url(#topdark)" }}, g);
el("ellipse", {{ cx: 540, cy: 900, rx: 560, ry: 560, fill: "url(#glow)" }}, g);
el("rect", {{ x: 0, y: 0, width: 1080, height: 1920, fill: "url(#htw)", opacity: .35 }}, g);

// paper mountain + red flag peeking behind the right end of the word
const mtn = paper("M742 600 L862 312 L904 368 L944 290 L1070 600 Z", "#d9d2c0");
el("path", {{ d: "M862 312 L904 368 L944 290 L980 370 L950 358 L926 388 L904 372 L882 400 L862 370 L838 380 Z", fill: "#fffaf0" }}, mtn);
ink("M742 600 L862 312 L904 368 L944 290 L1070 600", mtn, 5);
ink("M944 290 V204", mtn, 6);
el("path", {{ d: "M944 206 L1012 222 L944 246 Z", fill: "#e8442e", stroke: "#0b0b0b", "stroke-width": 5, "stroke-linejoin": "round" }}, mtn);

// note above the word: "YOUR ATTITUDE SHOWS YOUR" (laid out with measured Marker widths)
const note = el("g", {{ transform: "rotate(-2.5 400 400)" }}, g);
const np = paper(torn(NOTE.x0, 352, NOTE.x1, 444), "#fff4d6", note);
const nt = txt("", {{ x: NOTE.x0 + 26, y: 418, "font-family": "Marker", "font-size": 48, fill: "#0b0b0b", "xml:space": "preserve" }}, np);
nt.textContent = "YOUR ATTITUDE SHOWS YOUR";
const um = (NOTE.xa + NOTE.xe) / 2;
ink(`M${{NOTE.xa - 4}} 432 Q${{um - 40}} 442 ${{um}} 432 Q${{um + 40}} 426 ${{NOTE.xe + 4}} 436`, np, 7, "#e8442e");
tape(NOTE.x0 + 26, 358, 110, -24, note); tape(NOTE.x1 - 26, 360, 110, 20, note);

// giant word, every letter its own paper cut-out: drop shadow, white scissor edge, black ink line, yellow card + halftone
for (const [ch, x, y, r] of LET) {{
  const lg = el("g", {{ transform: `rotate(${{r}} ${{x}} ${{y - 80}})` }}, g);
  const A = {{ x, y, "text-anchor": "middle", "font-family": "SpartanBlack", "font-size": {WSIZE} }};
  txt(ch, {{ ...A, x: x + 8, y: y + 10, fill: "rgba(0,0,0,.4)", stroke: "rgba(0,0,0,.4)", "stroke-width": 34, "stroke-linejoin": "round" }}, lg);
  txt(ch, {{ ...A, fill: "#fff", stroke: "#fff", "stroke-width": 34, "stroke-linejoin": "round" }}, lg);
  txt(ch, {{ ...A, fill: "#0b0b0b", stroke: "#0b0b0b", "stroke-width": 12, "stroke-linejoin": "round" }}, lg);
  txt(ch, {{ ...A, fill: "#ffd21f" }}, lg);
  txt(ch, {{ ...A, fill: "url(#ht)" }}, lg);
}}
// marker sparkles at the word's ends
ink(burst(48, 440, 16, 36, 7), g, 7, "#e8442e");
ink(burst(1030, 652, 14, 32, 7), g, 7, "#fff4d6");
// a few loose paper scraps
paper(torn(-20, 980, 120, 1040, 5, 18), "#ffd21f");
paper(torn(980, 1120, 1110, 1176, 5, 18), "#fff4d6");
"""

front_js = f"""
const g = G();
// "JUST DO IT." note, taped, left of his head
const jn = el("g", {{ transform: "rotate(-6 200 820)" }}, g);
const jp = paper(torn(46, 736, 356, 896, 6, 20), "#fff4d6", jn);
txt("JUST", {{ x: 201, y: 806, "text-anchor": "middle", "font-family": "SpartanBlack", "font-size": 74, fill: "#0b0b0b" }}, jp);
txt("DO IT.", {{ x: 201, y: 878, "text-anchor": "middle", "font-family": "SpartanBlack", "font-size": 74, fill: "#e8442e", stroke: "#0b0b0b", "stroke-width": 4, "paint-order": "stroke fill" }}, jp);
tape(200, 740, 140, -6, jn);

// bottom strip: "Efforts never fail."
const bs = el("g", {{ transform: "rotate(1.8 470 1612)" }}, g);
const bp = paper(torn(108, 1560, 832, 1664, 7, 22), "#fff4d6", bs);
txt("Efforts never fail.", {{ x: 470, y: 1634, "text-anchor": "middle", "font-family": "Marker", "font-size": 70, fill: "#e8442e", stroke: "#0b0b0b", "stroke-width": 3, "paint-order": "stroke fill" }}, bp);
ink("M190 1650 Q330 1662 470 1650 Q610 1640 752 1652", bp, 6, "#0b0b0b");
tape(120, 1574, 100, -30, bs); tape(820, 1578, 100, 28, bs);
"""

open(C + 'cover_back.html', 'w', encoding='utf-8').write(HEAD.replace('SEEDV', '359') + back_js + TAIL)
open(C + 'cover_front.html', 'w', encoding='utf-8').write(HEAD.replace('SEEDV', '1359') + front_js + TAIL)
print('wrote cover_back.html, cover_front.html', [(c, x) for c, x, _, _ in letters])

if '--preview' in sys.argv:
    bg = sys.argv[sys.argv.index('--preview') + 1]
    chrome = 'C:/Program Files/Google/Chrome/Application/chrome.exe'
    os.makedirs(C + 'scan', exist_ok=True)
    shots = {}
    for n in ('cover_back', 'cover_front'):
        h = open(C + n + '.html', encoding='utf-8').read().replace('.clip { position: absolute; inset: 0; visibility: hidden; }', '.clip { position: absolute; inset: 0; }')
        pv = C + 'scan/_pv_' + n + '.html'; open(pv, 'w', encoding='utf-8').write(h)
        out = C + 'scan/_pv_' + n + '.png'
        subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1', '--window-size=1080,1920',
                        '--default-background-color=00000000', '--virtual-time-budget=4000', '--screenshot=' + out, 'file:///' + pv.replace('\\', '/')],
                       check=True, capture_output=True)
        shots[n] = Image.open(out).convert('RGBA')
    cv = Image.open(bg).convert('RGBA').resize((1080, 1920))
    cv.alpha_composite(shots['cover_back'])
    ab = Image.open(C + 'abid_cut.png').convert('RGBA')
    ab = ab.resize((round(1080 * S), round(1920 * S)), Image.LANCZOS)
    ox, oy = round(FACE[0] - SRC_FACE[0] * S), round(FACE[1] - SRC_FACE[1] * S)
    cv.alpha_composite(ab, (0, 0), (max(0, -ox), max(0, -oy))) if False else None
    layer = Image.new('RGBA', cv.size); layer.paste(ab, (ox, oy), ab); cv.alpha_composite(layer)
    cv.alpha_composite(shots['cover_front'])
    from PIL import ImageDraw
    d = ImageDraw.Draw(cv); d.rectangle(LOGO, outline=(0, 255, 255, 255), width=4); d.text((LOGO[0] + 8, LOGO[1] + 8), 'LOGO', fill=(0, 255, 255, 255))
    d.line([(0, 240), (1080, 240)], fill=(255, 0, 255, 255), width=3); d.line([(0, 1680), (1080, 1680)], fill=(255, 0, 255, 255), width=3)
    cv.convert('RGB').save(C + 'scan/preview.png'); print('preview', C + 'scan/preview.png', 'cutout offset', ox, oy)
