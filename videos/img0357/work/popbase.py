"""Shared HyperFrames pop-up helpers (CSS, GSAP helpers, page(), tw(), cx()), lifted from videos/img0336/work/step3_popups.py."""
import base64, json, os, sys, time
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

W = 'videos/img0336/work/'
W = 'videos/img0357/work/'
F = 'videos/dilse-popups/assets/fonts/'
b64 = lambda n: base64.b64encode(open(F + n, 'rb').read()).decode()
BEATS = json.load(open(W + 'beats.json'))['beat_seconds'] if os.path.exists(W + 'beats.json') else []
G = {g['id']: g for g in json.load(open(W + 'plan.json', encoding='utf-8'))['gfx']}


def snap(t, win=0.15):
    if not BEATS: return t
    b = min(BEATS, key=lambda x: abs(x - t))
    return b - 1 / 30 if abs(b - t) <= win else t


CSS = f"""
@font-face {{ font-family: LucidaFaxDI; src: url(data:font/ttf;base64,{b64('LucidaFax-DemiboldItalic.ttf')}); }}
@font-face {{ font-family: Spartan; src: url(data:font/ttf;base64,{b64('LeagueSpartan-ExtraBold.ttf')}); }}
@font-face {{ font-family: SpartanBlack; src: url(data:font/ttf;base64,{b64('LeagueSpartan-Black.ttf')}); }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.clip {{ position: absolute; inset: 0; visibility: hidden; }}
:root {{ --y: #ffd21f; --c: #fff4d6; --r: #ff3b47; --ice: #cdeeff; --k: #0b0b0b; }}
.en {{ font-family: LucidaFaxDI, serif; color: var(--y); -webkit-text-stroke: 8px var(--k); paint-order: stroke fill; text-shadow: 0 6px 22px rgba(0,0,0,.55); line-height: 1.1; }}
.caps {{ font-family: Spartan, sans-serif; color: var(--c); letter-spacing: .14em; text-transform: uppercase; -webkit-text-stroke: 6px var(--k); paint-order: stroke fill; text-shadow: 0 4px 16px rgba(0,0,0,.6); }}
.big {{ font-family: SpartanBlack, "Nirmala UI", "Segoe UI", sans-serif; color: var(--y); -webkit-text-stroke: 11px var(--k); paint-order: stroke fill; text-shadow: 0 8px 26px rgba(0,0,0,.6); line-height: 1; letter-spacing: -.02em; }}
.abs {{ position: absolute; }}
.odo {{ display: inline-flex; align-items: flex-start; line-height: 1.2; }}
.dg {{ display: inline-block; height: 1.2em; overflow: hidden; vertical-align: top; padding: 0 .1em; margin: 0 -.1em;
  -webkit-mask-image: linear-gradient(transparent, #000 13%, #000 87%, transparent); mask-image: linear-gradient(transparent, #000 13%, #000 87%, transparent); }}
.dg > span {{ display: block; }} .dg > span > b {{ display: block; height: 1.2em; line-height: 1.2em; font-weight: inherit; text-align: center; }}
svg.full {{ position: absolute; left: 0; top: 0; overflow: visible; }}
"""
JS = """
const NS = "http://www.w3.org/2000/svg", tl = gsap.timeline({ paused: true }), ease = "power3.out";
const el = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; };
const G = () => document.querySelector("#g");
// a line drawn on: black underlay + coloured stroke, both draw together
const line = (d, c = "#fff4d6", w = 6, g = G()) => [["#0b0b0b", w + 8], [c, w]].map(([s, sw]) => el("path", { d, fill: "none", stroke: s, "stroke-width": sw, "stroke-linecap": "round", "stroke-linejoin": "round", pathLength: 1, "stroke-dasharray": 1, "stroke-dashoffset": 1 }, g));
const draw = (p, t, d = .45, e = "power3.inOut") => tl.to(p, { attr: { "stroke-dashoffset": 0 }, duration: d, ease: e }, t);
const rect = (x, y, w, h) => `M${x} ${y} H${x + w} V${y + h} H${x} Z`;
const wipe = (s, t, d = .5) => tl.fromTo(s, { opacity: 1, clipPath: "inset(-30% 106% -30% -6%)" }, { clipPath: "inset(-30% -6% -30% -6%)", duration: d, ease: "expo.out" }, t);
const rise = (s, t, d = .5) => tl.fromTo(s, { opacity: 1, clipPath: "inset(100% -6% -30% -6%)", y: 40 }, { clipPath: "inset(-30% -6% -30% -6%)", y: 0, duration: d, ease: "expo.out" }, t);
// filled plot: a gold block that grows from its road edge
const fill = (x, y, w, h, t, c = "#ffd21f", o = 1, d = .32) => { const r = el("rect", { x, y, width: w, height: h, fill: c, "fill-opacity": o }, G()); tl.fromTo(r, { scaleY: 0, transformOrigin: "50% 100%" }, { scaleY: 1, duration: d, ease: "power4.out" }, t); return r; };
// odometer: each digit column rolls through 0-9 and lands on the target; lands at time `land`
function odo(sel, str, land, roll = .55, stagger = .07) {
  const host = document.querySelector(sel); host.classList.add("odo"); host.innerHTML = "";
  const cols = [];
  [...str].forEach((ch) => { const s = document.createElement("span");
    if (/[0-9]/.test(ch)) { s.className = "dg"; const strip = document.createElement("span"); const n = +ch;
      for (let k = 0; k <= 10 + n; k++) { const b = document.createElement("b"); b.textContent = k % 10; strip.appendChild(b); }
      s.appendChild(strip); cols.push([strip, 10 + n]); } else { s.textContent = ch; }
    host.appendChild(s);
    if (s.className === "dg") { const m = document.createElement("span"); m.textContent = ch; host.appendChild(m);
      const fz = parseFloat(getComputedStyle(host).fontSize);
      s.style.width = (m.getBoundingClientRect().width + .2 * fz) + "px"; host.removeChild(m); } });
  const fs = parseFloat(getComputedStyle(host).fontSize) * 1.2, last = cols.length - 1;
  cols.forEach(([strip, n], i) => tl.fromTo(strip, { y: 0 }, { y: -n * fs, duration: roll + (last - i) * stagger, ease: "power3.out" }, land - roll - (last - i) * stagger));
}
const pop = (s, t) => tl.fromTo(s, { scale: 1 }, { keyframes: [{ scale: 1.08, duration: .07, ease: "power2.out" }, { scale: 1, duration: .22, ease: "power2.inOut" }] }, t);
const out = (s, t) => tl.to(s, { opacity: 0, y: -16, duration: .18, ease: "power3.in", stagger: { each: .02, from: "end" } }, t);
const arrow = (x, y, ang, c = "#fff4d6", g = G()) => { const p = el("path", { d: "M-16 -11 L0 0 L-16 11", fill: "none", stroke: c, "stroke-width": 6, "stroke-linecap": "round", "stroke-linejoin": "round", transform: `translate(${x} ${y}) rotate(${ang})` }, g); return p; };
"""


def page(body, script, dur):
    return f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>{CSS}</style></head><body>
<div class="clip" data-start="0" data-duration="{dur:.3f}" data-track-index="0"><svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920"><g id="g"></g></svg>{body}</div>
<script>{JS}
{script}
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;</script></body></html>"""


from PIL import ImageFont
_FN = {"big": "LeagueSpartan-Black.ttf", "caps": "LeagueSpartan-ExtraBold.ttf", "en": "LucidaFax-DemiboldItalic.ttf"}


def tw(text, kind, size):
    """Visible width (px) of a line in the pop-up classes: .big -0.02em, .caps uppercase +0.14em (minus the trailing gap)."""
    f = ImageFont.truetype(F + _FN[kind], size)
    if kind == "caps":
        return f.getlength(text.upper()) + .14 * size * (len(text) - 1)
    if kind == "big":
        return f.getlength(text) - .02 * size * (len(text) - 1)
    return f.getlength(text)


cx = lambda w: round((1080 - w) / 2)   # left edge that centres a block of width w
