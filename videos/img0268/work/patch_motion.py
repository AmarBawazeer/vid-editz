"""One-off: move step3_popups.py from fade/pop entrances to clip-path wipes (Lumen motion-design-craft)."""
import re
f = 'videos/img0268/work/step3_popups.py'
s = open(f, encoding='utf-8').read()
s, n = re.subn(r'tl\.fromTo\("(#\w+)", \{\{ opacity: 0[^}]*\}\}, \{\{[^}]*\}\}, (\{T\([\d.]+\)\}|[\d.]+)\);', r'wipe("\1", \2);', s)
print("entrances", n)
old = 'const words = (s, t, step, from = { opacity: 0, y: 34 }) => gsap.utils.toArray(s).forEach((w, i) => tl.fromTo(w, from, { opacity: 1, y: 0, x: 0, scale: 1, duration: 0.3, ease }, t + i * step));'
new = '''const wipe = (s, t, d = .55) => tl.fromTo(s, { opacity: 1, clipPath: "inset(-25% 106% -25% -6%)" }, { clipPath: "inset(-25% -6% -25% -6%)", duration: d, ease: "expo.out" }, t);
const words = (s, t, step) => gsap.utils.toArray(s).forEach((w, i) => wipe(w, t + i * step, .45));'''
assert old in s
s = s.replace(old, new)
s = s.replace('const out = (s, t) => tl.to(s, { opacity: 0, y: -24, duration: .18, ease: "power2.in" }, t);', 'const out = (s, t) => tl.to(s, { opacity: 0, y: -18, duration: .2, ease: "power3.in", stagger: { each: .02, from: "end" } }, t);')
open(f, 'w', encoding='utf-8').write(s)
