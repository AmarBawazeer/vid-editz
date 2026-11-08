import sys, os; sys.path.insert(0,'scripts')
import editorial_mg as E
from editorial_mg import line, label, fit
SH = "0 2px 3px rgba(0,0,0,.65), 0 6px 16px rgba(0,0,0,.55), 0 16px 42px rgba(0,0,0,.45)"
OUT2 = ", ".join(f"{x}px {y}px 0 rgba(18,12,6,.9)" for x, y in [(2,0),(-2,0),(0,2),(0,-2),(1.5,1.5),(-1.5,1.5),(1.5,-1.5),(-1.5,-1.5)])
V = {
 "A": f""".ln.h, .ln.hi {{ color:#fff; font-weight:680; text-shadow:{SH}; }} .ln.hi, .ln .hi {{ color:#F4C430; font-weight:600; }}
        .lab {{ color:#fff; font-weight:650; font-size:38px !important; opacity:1; text-shadow:{SH}; }}""",
 "B": f""".ln.h, .ln.hi {{ color:#fff; font-weight:680; text-shadow:{OUT2}, {SH}; }} .ln.hi, .ln .hi {{ color:#F4C430; font-weight:600; }}
        .lab {{ color:#fff; font-weight:650; font-size:38px !important; opacity:1; text-shadow:{OUT2}, {SH}; }}""",
 "C": """.ln.h, .ln.hi { color:#0B1B33; font-weight:720; text-shadow:0 2px 4px rgba(255,255,255,.55), 0 8px 26px rgba(0,0,0,.28); } .ln.hi, .ln .hi { color:#9A6A08; font-weight:650; }
        .lab { color:#0B1B33; font-weight:700; font-size:38px !important; opacity:1; text-shadow:0 2px 6px rgba(255,255,255,.6); }""",
}
for k, css in V.items():
    body = label("a", "If Allah has given you money", 236, 38) + line("b", "h", "Look after", 280, 118) + line("c", "hi", "your relationships.", 280 + 140, fit("your relationships.", "hi", 104))
    js = 'tl.set("#a",{opacity:1},0); reveal("#b",0.05,.1); reveal("#c",0.05,.1); tl.set({}, {}, 2);'
    d = f"videos/0435/work/vt/{k}"; os.makedirs(d, exist_ok=True)
    open(f"{d}/index.html","w",encoding="utf-8").write(E.page(body, js, 2.0, css))
    for f in ("hyperframes.json","package.json"):
        open(f"{d}/{f}","w").write(open(f"videos/0424-popups/{f}").read())
