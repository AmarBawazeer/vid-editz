import pathlib
p=pathlib.Path("index.html"); s=p.read_text(encoding="utf8")
rep=[
 ('<span class="tx">PAYMENT ON HOLD</span></div></div>', '<span class="tx">PAYMENT <span id="p1-oh">ON HOLD</span></span></div></div>'),
 ('<div class="pill" id="p1-pill">', '<div class="pill" id="p1-pill" style="height:88px; font-size:46px; padding:0 34px 0 26px">'),
 ('const r = $("#p1-pill").getBoundingClientRect(), y = r.top + r.height / 2;\n        $("#p1-strike").setAttribute("d", `M${r.left - 18} ${y + 4} L ${r.right + 18} ${y - 4}`);',
  'const r = $("#p1-oh").getBoundingClientRect(), y = r.top + r.height * 0.42;\n        $("#p1-strike").setAttribute("d", `M${r.left - 10} ${y + 3} L ${r.right + 10} ${y - 3}`);'),
 ('id="p1-strike" d="M0 0" stroke="#ffd21f" stroke-width="12" stroke-linecap="round" fill="none" style="filter: drop-shadow(3px 3px 0 #0b0b0b) drop-shadow(-3px -3px 0 #0b0b0b) drop-shadow(3px -3px 0 #0b0b0b) drop-shadow(-3px 3px 0 #0b0b0b)"',
  'id="p1-strike" d="M0 0" stroke="#ffd21f" stroke-width="7" stroke-linecap="round" fill="none" style="filter: drop-shadow(2px 2px 0 #0b0b0b) drop-shadow(-2px -2px 0 #0b0b0b)"'),
 ('<div class="block" style="top:622px"><div class="big gold" id="p7-rise"', '<div class="block" style="top:640px"><div class="big gold" id="p7-rise"'),
 ('{ y: -40, duration: 0.22, ease: "power2.out" }, { y: 22,', '{ y: -16, duration: 0.22, ease: "power2.out" }, { y: 22,'),
 ('<div class="lab" id="p6-lab" style="font-size:30px">', '<div class="lab" id="p6-lab" style="font-size:34px">'),
 ('<div class="eb" style="font-size:50px">PEOPLE', '<div class="eb" style="font-size:58px">PEOPLE'),
 ('<div class="eb" style="font-size:50px">THOSE', '<div class="eb" style="font-size:58px">THOSE'),
 ('SLOT = 168', 'SLOT = 180'),
]
for a,b in rep:
    assert a in s, a[:70]; s=s.replace(a,b)
p.write_text(s,encoding="utf8"); print("ok")
