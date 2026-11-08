"""Reel 0424 pop-ups, editorial kit (ivory Fraunces, tracked Geist labels, gold hairlines, masked reveals, no scrim).
One full-length transparent composition (timeline seconds) -> videos/0424-popups/index.html.
Band: sky above the umbrella, y 330-840 (logo bug sits at x 612-1000 / y 50-295)."""
import os, sys
sys.path.insert(0, 'scripts')
import editorial_mg as E
from editorial_mg import line, label, tw, fit

DUR = 40.2   # outro starts at 1206 f
OUT = 'videos/0424-popups'
os.makedirs(OUT, exist_ok=True)

body, js = [], []

# P1 hook (0.25-5.6): "I love farming too, but this sun..."
s1 = fit("I love farming too,", "h", 112)
body += [label("p1a", "Field notes", 352, 30), line("p1b", "h", "I love farming too,", 396, s1), line("p1c", "hi", "but this sun…", 396 + int(s1 * 1.25), 100, "ivory")]
js.append(f"""trackIn("#p1a", 0.20); reveal("#p1b", 0.45);
rule(380, 700, {396 + int(s1 * 1.22)}, 1.6, .7);
reveal("#p1c", 2.55, .8, "power3.out");
exitAll(["#p1b", "#p1c"], ["#p1a", "#r1"], 5.25);""")

# P2 process (15.35-22.9): Dried. Milled. Husked. Stored. synced to the speech
rows = [("p2b", "Dried.", 15.45), ("p2c", "Milled.", 16.95), ("p2d", "Husked.", 19.55), ("p2e", "Stored.", 21.95)]
body.append(label("p2a", "After the harvest", 352, 30))
for k, (i, t, _) in enumerate(rows):
    body.append(line(i, "h" if k < 3 else "hi", t, 396 + k * 122, 108))
js.append('trackIn("#p2a", 15.30);')
for k, (i, t, at) in enumerate(rows):
    js.append(f'reveal("#{i}", {at:.2f});' + (f' dim("#{rows[k-1][0]}", {at:.2f}, .75);' if k else ""))
js.append('exitAll(["#p2b", "#p2c", "#p2d", "#p2e"], ["#p2a"], 22.55);')

# P3 the number (26.1-32.6): 6 months, of storage
body += [label("p3a", "Before it’s ready to cook", 352, 30),
         '<div class="ln h c" id="p3b" style="top:390px;font-size:190px"><span><span id="p3n">6</span> months</span></div>',
         line("p3c", "hi", "of storage.", 640, 104, "ivory")]
js.append("""trackIn("#p3a", 26.10); reveal("#p3b", 26.55);
odo("#p3n", "6", 27.25, .7);
rule(360, 720, 628, 28.2, .8);
reveal("#p3c", 31.15, .8, "power3.out");
exitAll(["#p3b", "#p3c"], ["#p3a"], 32.45);""")

# P4 close (38.9-40.2, outro dissolves over it)
body += [line("p4b", "h", "Only those who farm", 350, fit("Only those who farm", "h", 112)), line("p4c", "hi", "really know.", 350 + 136, 104, "ivory")]
js.append("""reveal("#p4b", 38.90); reveal("#p4c", 39.55, .8, "power3.out");""")

html = E.page("".join(body), "\n".join(js), DUR)
# the hairline of P1 needs an id for its exit: tag the first rule path
html = html.replace('rule(380, 700,', 'const r1 = rule(380, 700,').replace('["#p1a", "#r1"]', '["#p1a", r1]')
# P2/P3 hairlines leave with their block
html = html.replace('rule(360, 720, 628, 28.2, .8);', 'const r3 = rule(360, 720, 628, 28.2, .8);').replace('["#p3a"], 32.45', '["#p3a", r3], 32.45')
open(f'{OUT}/index.html', 'w', encoding='utf-8').write(html)
for w in E.hold_check("all", "".join(body), "\n".join(js), DUR):
    print("hold:", w)
print("wrote", OUT, len(html) // 1024, "KB")
