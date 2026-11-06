"""Editorial motion-graphics kit for Felix reels (HyperFrames + GSAP), replacing the yellow/black-stroke pop-up language.
Look: ivory serif (Fraunces, opsz 144, wght 500) + small tracked Geist labels + gold hairlines, soft close shadow, no strokes,
no boxes, no bounce. Motion: masked line reveals (expo.out 0.8-1.0 s), tracking-in labels, hairlines that draw with
power3.inOut, exits 40-60 % shorter with power2.in, one hero element at a time, holds of 1.5 s+.
Style sheet: .claude/skills/editorial-motion-graphics/SKILL.md. Fonts: assets/fonts (OFL), embedded as base64 under the
family names EdSerif / EdSerifI / EdSans so renders look the same in Lumen and in the offline hyperframes snapshot.

Python API: page(body, script, dur) -> HTML; line(id, kind, text, top, size, cls, left, width) -> masked line markup;
tw(text, kind, size) -> visible width px; fit(text, kind, size, maxw) -> size that fits; cx(w) -> centred left edge.
JS API inside the page: reveal / conceal (masked lines), trackIn, fadeUp, fade, rule, strokePath, frame, scrim, odo, exitAll, breathe.
"""
import base64, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(ROOT, "assets", "fonts")
_F = {"serif": "fraunces/Fraunces[SOFT,WONK,opsz,wght].ttf", "serifi": "fraunces/Fraunces-Italic[SOFT,WONK,opsz,wght].ttf", "sans": "geist/Geist[wght].ttf"}
PAL = {"ivory": "#FBF3E2", "gold": "#E3B04B", "bronze": "#8C6A2A", "ink": "#140F09", "red": "#B23A2E"}
TRACK = 0.22          # label letter-spacing in em
_b64 = lambda rel: base64.b64encode(open(os.path.join(FONTS, rel), "rb").read()).decode()

CSS = f"""
@font-face {{ font-family: EdSerif; src: url(data:font/ttf;base64,{_b64(_F['serif'])}); font-weight: 100 900; }}
@font-face {{ font-family: EdSerifI; src: url(data:font/ttf;base64,{_b64(_F['serifi'])}); font-weight: 100 900; font-style: italic; }}
@font-face {{ font-family: EdSans; src: url(data:font/ttf;base64,{_b64(_F['sans'])}); font-weight: 100 900; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: transparent; }}
.clip {{ position: absolute; inset: 0; visibility: hidden; }}
:root {{ --ivory: {PAL['ivory']}; --gold: {PAL['gold']}; --bronze: {PAL['bronze']}; --ink: {PAL['ink']}; --red: {PAL['red']}; }}
.ln {{ position: absolute; overflow: hidden; white-space: nowrap; line-height: 1.22; opacity: 0; }}
.ln > span {{ display: inline-block; will-change: transform; }}
.abs {{ position: absolute; white-space: nowrap; }}
.c {{ left: 0; width: 1080px; text-align: center; }}
.h {{ font-family: EdSerif, serif; font-weight: 500; font-variation-settings: "opsz" 144, "SOFT" 0, "WONK" 0; font-kerning: normal; color: var(--ivory);
     letter-spacing: -0.012em; text-shadow: 0 2px 4px rgba(0,0,0,.38), 0 12px 34px rgba(0,0,0,.42); }}
.hi {{ font-family: EdSerifI, serif; font-style: italic; font-weight: 450; font-variation-settings: "opsz" 144, "SOFT" 0, "WONK" 0; color: var(--gold);
      letter-spacing: -0.005em; text-shadow: 0 2px 4px rgba(0,0,0,.38), 0 12px 34px rgba(0,0,0,.42); }}
.gold {{ color: var(--gold); }} .ivory {{ color: var(--ivory); }} .red {{ color: var(--red); }}
.lab {{ font-family: EdSans, sans-serif; font-weight: 500; text-transform: uppercase; letter-spacing: {TRACK}em; color: var(--ivory); opacity: .94;
       text-shadow: 0 1px 2px rgba(0,0,0,.5), 0 8px 22px rgba(0,0,0,.4); }}
.num {{ font-variant-numeric: tabular-nums; }}
.odo {{ display: inline-flex; align-items: flex-start; line-height: 1.2; }}
.dg {{ display: inline-block; height: 1.2em; overflow: hidden; vertical-align: top; padding: 0 .06em; margin: 0 -.06em; }}
.dg > span {{ display: block; }} .dg > span > b {{ display: block; height: 1.2em; line-height: 1.2em; font-weight: inherit; text-align: center; }}
svg.full {{ position: absolute; left: 0; top: 0; overflow: visible; }}
"""

JS = r"""
const NS = "http://www.w3.org/2000/svg", tl = gsap.timeline({ paused: true });
const IV = "#FBF3E2", GD = "#E3B04B", BZ = "#8C6A2A", INK = "#140F09";
const EN = "expo.out", SUP = "power2.out", DRAW = "power3.inOut", EX = "power2.in";
const el = (t, a, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; };
const G = () => document.querySelector("#g"), DEFS = () => document.querySelector("#defs");
let _n = 0; const uid = (p) => p + (_n++);
// ---- type ----
// masked line reveal: the line's inner span rises into its clipped box (hero: 0.85 s expo.out; supporting: 0.6 s power2.out)
const reveal = (s, t, d = .85, e = EN) => { tl.set(s, { opacity: 1 }, t); tl.fromTo(`${s} > span`, { yPercent: 115 }, { yPercent: 0, duration: d, ease: e }, t); };
// masked exit upward, 60 % of the entrance
const conceal = (s, t, d = .45) => tl.to(`${s} > span`, { yPercent: -115, duration: d, ease: EX }, t);
// small caps label: tracking in from wide + fade
const trackIn = (s, t, d = .9, to = ".22em") => tl.fromTo(s, { opacity: 0, letterSpacing: ".58em" }, { opacity: 1, letterSpacing: to, duration: d, ease: "power3.out" }, t);
const fadeUp = (s, t, d = .6, dy = 22) => tl.fromTo(s, { opacity: 0, y: dy }, { opacity: 1, y: 0, duration: d, ease: SUP }, t);
const fade = (s, t, d = .35) => tl.to(s, { opacity: 0, duration: d, ease: EX }, t);
const dim = (s, t, o = .45, d = .5) => tl.to(s, { opacity: o, duration: d, ease: SUP }, t);
// a 1-3 % drift that keeps a hold alive (apply to a wrapper div, never to a masked span)
const breathe = (s, t, d, k = 1.015) => tl.fromTo(s, { scale: 1 }, { scale: k, duration: d, ease: "none", transformOrigin: "50% 50%" }, t);
// ---- lines ----
// gold hairline: grows from its centre (or left/right end) with power3.inOut
function rule(x0, x1, y, t, d = .7, from = "center", c = GD, w = 2, g = G()) {
  const p = el("path", { d: `M${x0} ${y} H${x1}`, stroke: c, "stroke-width": w, opacity: .92 }, g);
  const ox = from === "left" ? x0 : from === "right" ? x1 : (x0 + x1) / 2;
  tl.fromTo(p, { scaleX: 0, svgOrigin: `${ox} ${y}` }, { scaleX: 1, duration: d, ease: DRAW }, t);
  return p;
}
const vrule = (x, y0, y1, t, d = .6, c = GD, w = 2, g = G()) => { const p = el("path", { d: `M${x} ${y0} V${y1}`, stroke: c, "stroke-width": w, opacity: .92 }, g);
  tl.fromTo(p, { scaleY: 0, svgOrigin: `${x} ${y0}` }, { scaleY: 1, duration: d, ease: DRAW }, t); return p; };
// any path that draws itself (fine line icons, charts): 2.5 px, round caps
function strokePath(d, t, dur = .8, c = IV, w = 2.5, g = G(), e = DRAW) {
  const p = el("path", { d, fill: "none", stroke: c, "stroke-width": w, "stroke-linecap": "round", "stroke-linejoin": "round", pathLength: 1, "stroke-dasharray": 1, "stroke-dashoffset": 1 }, g);
  tl.to(p, { attr: { "stroke-dashoffset": 0 }, duration: dur, ease: e }, t);
  return p;
}
// thin frame around a block: the two horizontals grow from the centre, then the verticals
function frame(x, y, w, h, t, c = GD, sw = 1.5, g = G()) {
  const grp = el("g", {}, g);
  rule(x, x + w, y, t, .7, "center", c, sw, grp); rule(x, x + w, y + h, t, .7, "center", c, sw, grp);
  vrule(x, y, y + h, t + .45, .5, c, sw, grp); vrule(x + w, y, y + h, t + .45, .5, c, sw, grp);
  return grp;
}
// soft dark ellipse behind a block, only where the footage is too busy for ivory type
function scrim(cx, cy, rx, ry, t, o = .4, g = G()) {
  const id = uid("sc"), gr = el("radialGradient", { id }, DEFS());
  el("stop", { offset: 0, "stop-color": INK, "stop-opacity": o }, gr); el("stop", { offset: .65, "stop-color": INK, "stop-opacity": o * .55 }, gr); el("stop", { offset: 1, "stop-color": INK, "stop-opacity": 0 }, gr);
  const e = el("ellipse", { cx, cy, rx, ry, fill: `url(#${id})`, opacity: 0 }, g);
  tl.to(e, { opacity: 1, duration: .6, ease: SUP }, t); return e;
}
// ---- numbers ----
// serif odometer: each digit rolls through 0-9 and lands at `land` (seek-safe: no onUpdate counters)
function odo(sel, str, land, roll = .7, stagger = .08) {
  const host = document.querySelector(sel); host.classList.add("odo"); host.innerHTML = "";
  const cols = [], fz = parseFloat(getComputedStyle(host).fontSize);
  [...str].forEach((ch) => { const s = document.createElement("span");
    if (/[0-9]/.test(ch)) { s.className = "dg"; const strip = document.createElement("span"); const n = +ch;
      for (let k = 0; k <= 10 + n; k++) { const b = document.createElement("b"); b.textContent = k % 10; strip.appendChild(b); }
      s.appendChild(strip); cols.push([strip, 10 + n]); s.style.width = (fz * .58) + "px"; } else { s.textContent = ch; }
    host.appendChild(s); });
  const fs = fz * 1.2, last = cols.length - 1;
  cols.forEach(([strip, n], i) => tl.fromTo(strip, { y: 0 }, { y: -n * fs, duration: roll + (last - i) * stagger, ease: "power3.out" }, land - roll - (last - i) * stagger));
}
// ---- exits ----
// everything out: masked lines rise away, the rest fades, in reverse reading order (d = conceal duration; .35 for tight clips)
function exitAll(lines, others, t, step = .05, d = .45) {
  [...lines].reverse().forEach((s, i) => conceal(s, t + i * step, d));
  if (others && others.length) tl.to(others, { opacity: 0, duration: Math.min(.4, d), ease: EX }, t);
}
"""


def hold_check(gid, body, script, exit_t, base=.35, per_word=.25, floor=.9):
    """Reading-time guard: every reveal("#id", t) must start at least max(floor, base + per_word * words) seconds before the
    exit (clip-relative). Returns warning strings; the first IMG_0357 pass had four second lines on screen under a second."""
    import re
    texts = {m.group(1): re.sub(r"<[^>]+>", "", m.group(2)) for m in re.finditer(r'id="([\w-]+)"[^>]*>(.*?)</div>', body, re.S)}
    warn = []
    for m in re.finditer(r'reveal\("#([\w-]+)",\s*([\d.]+)', script):
        i, t = m.group(1), float(m.group(2))
        n = len(texts.get(i, "").split())
        need = max(floor, base + per_word * n)
        if exit_t - t < need - 1e-6:
            warn.append(f"{gid} #{i} '{texts.get(i, '')}': {exit_t - t:.2f} s from reveal to exit, needs {need:.2f} s")
    return warn


def page(body, script, dur, extra_css=""):
    return f"""<!doctype html><html><head><meta charset="utf-8"><meta data-composition-id="main" data-width="1080" data-height="1920">
<script src="https://cdn.jsdelivr.net/npm/gsap@3/dist/gsap.min.js"></script><style>{CSS}{extra_css}</style></head><body>
<div class="clip" data-start="0" data-duration="{dur:.3f}" data-track-index="0"><svg class="full" width="1080" height="1920" viewBox="0 0 1080 1920"><defs id="defs"></defs><g id="g"></g></svg>{body}</div>
<script>{JS}
{script}
window.__timelines = window.__timelines || {{}}; window.__timelines["main"] = tl;</script></body></html>"""


# ---- measuring (PIL with the variable axes set like the CSS) ----
_fonts = {}


def _font(kind, size):
    key = (kind, size)
    if key not in _fonts:
        from PIL import ImageFont
        rel = {"h": _F["serif"], "hi": _F["serifi"], "lab": _F["sans"]}[kind]
        f = ImageFont.truetype(os.path.join(FONTS, rel), size)
        if kind == "h":
            f.set_variation_by_axes([144, 500, 0, 0])      # opsz, wght, SOFT, WONK
        elif kind == "hi":
            f.set_variation_by_axes([144, 450, 0, 0])
        else:
            f.set_variation_by_axes([500])
        _fonts[key] = f
    return _fonts[key]


def tw(text, kind, size):
    """Visible width in px of a line set in class kind ('h' serif, 'hi' italic serif, 'lab' tracked caps label)."""
    f = _font(kind, size)
    if kind == "lab":
        text = text.upper()
        return f.getlength(text) + TRACK * size * (len(text) - 1)
    ls = -0.012 if kind == "h" else -0.005
    return f.getlength(text) + ls * size * (len(text) - 1)


def fit(text, kind, size, maxw=940):
    while tw(text, kind, size) > maxw and size > 18:
        size -= 2
    return size


cx = lambda w: round((1080 - w) / 2)


def line(i, kind, text, top, size, cls="", left=None, width=None):
    """A masked line: <div class="ln {kind}" id=i><span>text</span></div>. Centred across the frame unless left is given."""
    pos = "c" if left is None else ""
    style = f"top:{top}px;font-size:{size}px" + ("" if left is None else f";left:{left}px") + (f";width:{width}px" if width else "")
    return f'<div class="ln {kind} {pos} {cls}" id="{i}" style="{style}"><span>{text}</span></div>'


def label(i, text, top, size=30, cls="", left=None):
    """A tracked caps label (not masked; use trackIn)."""
    pos = "c" if left is None else ""
    style = f"top:{top}px;font-size:{size}px;opacity:0" + ("" if left is None else f";left:{left}px")
    return f'<div class="abs lab {pos} {cls}" id="{i}" style="{style}">{text}</div>'
