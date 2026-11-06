"""Editorial redesign of IMG_0357, step 2: the nine pop-ups in the editorial kit (scripts/editorial_mg.py).
Language: ivory Fraunces serif lines that rise out of a mask, tracked Geist labels, gold hairlines, a soft scrim behind each block.
Times are written as @S(source seconds) and mapped to clip-relative timeline seconds through plan.tl; @OUT = the clip's exit.
Writes videos/img0357/popups_ed/<id>/index.html. --snap: offline hyperframes snapshots composited over the stripped-timeline
frames (work/ed/bg_*.png) into work/ed/review_<id>.png. Usage: ed2_popups.py [--snap] [id ...]"""
import glob, json, os, re, subprocess, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'videos/img0357/work')
import editorial_mg as E
from editorial_mg import line, label, tw, fit, cx

W = 'videos/img0357/work/'; OUT = 'videos/img0357/popups_ed/'
plan = json.load(open(W + 'plan.json', encoding='utf-8'))
tl = __import__('plan').tl
GX = {g["id"]: g for g in plan["gfx"]}
OUTRO = plan["outro_at"]


def mk(gid, body, script, out=0.5):
    g = GX[gid]; s0 = g["start"] / 30; d = (g["end"] - g["start"]) / 30
    end = min(d, (OUTRO - 2 - g["start"]) / 30)
    sc = re.sub(r"@S\(([\d.]+)\)", lambda m: f"{max(0.0, tl(float(m.group(1))) / 30 - s0):.3f}", script)
    sc = sc.replace("@OUT", f"{end - out:.3f}")
    return gid, E.page(body, sc, d), d


# ---------- the nine graphics ----------
def p1():
    # "these days traffic police mostly don't stop you on the road for a challan"
    body = label("a", "These days", 314, 32) + line("b", "h", "Traffic police", 352, 132) + line("c", "hi", "don’t stop you anymore.", 548, 94, "ivory")
    s = """scrim(540, 500, 600, 290, @S(6.70), .42);
trackIn("#a", @S(7.05)); reveal("#b", @S(7.45));
rule(330, 750, 536, @S(8.55), .8);
reveal("#c", @S(9.45), .8, "power3.out");
exitAll(["#b", "#c"], ["#a"], @OUT);"""
    return mk("P1_Roadside", body, s)


def p2():
    # over the city-road B-roll: a fine viewfinder, "One photo." with a soft shutter flash, "Challan sent to your phone."
    body = label("a", "Camera challan", 400, 32) + line("b", "h", "One photo.", 440, 140) + line("c", "hi", "Challan sent to your phone.", 626, 80)
    s = """const R = [[150, 330, 1, 1], [930, 330, -1, 1], [150, 1150, 1, -1], [930, 1150, -1, -1]];
R.forEach(([x, y, sx, sy], k) => strokePath(`M${x} ${y + 90 * sy} V${y} H${x + 90 * sx}`, @S(11.35) + k * .06, .7, IV, 2.5));
scrim(540, 560, 600, 270, @S(12.50), .45);
trackIn("#a", @S(12.95));
reveal("#b", @S(13.62));
const fl = el("rect", { x: 0, y: 0, width: 1080, height: 1920, fill: "#ffffff", opacity: 0 }, G());
tl.fromTo(fl, { opacity: 0 }, { keyframes: [{ opacity: .32, duration: .05 }, { opacity: 0, duration: .4, ease: "power2.out" }] }, @S(13.82));
rule(330, 750, 614, @S(14.25), .8);
reveal("#c", @S(14.60), .8, "power3.out");
exitAll(["#b", "#c"], ["#a", "#g"], @OUT);"""
    return mk("P2_Camera", body, s)


def p3():
    # the helmet graphic sits on his head, so the line goes under the chin
    body = label("a", "And still", 1146, 32) + line("b", "h", "No helmet.", 1184, 124)
    s = """scrim(540, 1255, 460, 170, @S(17.20), .4);
trackIn("#a", @S(17.35)); reveal("#b", @S(17.85));
rule(400, 680, 1352, @S(18.55), .7);
exitAll(["#b"], ["#a", "#g"], @OUT);"""
    return mk("P3_NoHelmet", body, s)


def p4():
    # "and when the challans add up, then the panic starts"
    body = line("b", "h", "Challans add up,", 352, 126) + line("c", "hi", "then the panic starts.", 548, 92, "ivory")
    s = """scrim(540, 500, 600, 290, @S(20.05), .42);
reveal("#b", @S(20.25));
const st = el("g", {}, G());                       // three stacked hairlines: the pile
[0, 1, 2].forEach(k => rule(460, 620, 520 + k * 8, @S(20.95) + k * .12, .5, "left", GD, 2, st));
reveal("#c", @S(21.40), .8, "power3.out");
exitAll(["#b", "#c"], ["#g"], @OUT);"""
    return mk("P4_PileUp", body, s)


def p5():
    # over the mirror B-roll: "Why so stubborn?"
    body = line("b", "h", 'Why so <span class="hi">stubborn?</span>', 430, 124) + label("a", "About a helmet", 596, 32)
    s = """scrim(540, 520, 560, 220, @S(25.95), .45);
reveal("#b", @S(26.05));
rule(330, 750, 582, @S(26.90), .8);
trackIn("#a", @S(27.10));
exitAll(["#b"], ["#a", "#g"], @OUT);"""
    return mk("P5_Why", body, s)


def p6():
    # over the ride POV: a two-item list, gold numerals, hairlines
    body = (label("n1", "01", 450, 34, "gold", left=170) + line("b", "h", "Your safety", 420, 110, left=258)
            + label("n2", "02", 620, 34, "gold", left=170) + line("c", "h", "Your money", 590, 110, left=258))
    s = """scrim(520, 560, 560, 240, @S(28.60), .45);
trackIn("#n1", @S(28.80), .7); reveal("#b", @S(28.95));
rule(170, 910, 574, @S(29.75), .8, "left");
trackIn("#n2", @S(30.10), .7); reveal("#c", @S(30.25));
rule(170, 910, 744, @S(31.00), .8, "left");
exitAll(["#c", "#b"], ["#n1", "#n2", "#g"], @OUT);"""
    return mk("P6_SafetyMoney", body, s)


def p7():
    # "taking everything lightly, and regretting later": the first line is struck through by a hairline and dims
    w = tw("Taking it lightly…", "h", 112)
    body = line("b", "h", "Taking it lightly…", 352, 112) + line("c", "h", "Regret later.", 520, 136)
    s = f"""scrim(540, 500, 600, 290, @S(33.96), .42);
reveal("#b", @S(34.05));
rule({cx(w) - 10}, {cx(w) + round(w) + 10}, 422, @S(35.25), .55, "left", GD, 2.5);
dim("#b", @S(35.45), .5);
reveal("#c", @S(35.62));
exitAll(["#c", "#b"], ["#g"], @OUT);"""
    return mk("P7_Light", body, s)


def p8():
    # over the sunset city: a fine rising line, then "Prices are already high."
    body = line("b", "h", "Prices are already high.", 800, 98)
    s = """scrim(540, 660, 640, 360, @S(38.72), .58);
rule(180, 900, 764, @S(38.75), .7, "left", IV, 1.5).setAttribute("opacity", .7); vrule(180, 470, 764, @S(38.75), .6, IV, 1.5).setAttribute("opacity", .7);
strokePath("M200 724 L340 676 L470 696 L620 606 L760 566 L880 486", @S(38.95), 1.0, IV, 3.5, G(), "power2.inOut");
const dot = el("circle", { cx: 880, cy: 486, r: 8, fill: GD, opacity: 0 }, G());
tl.fromTo(dot, { opacity: 0, scale: 0, svgOrigin: "880 486" }, { opacity: 1, scale: 1, duration: .35, ease: "back.out(1.4)" }, @S(39.85));
reveal("#b", @S(39.05));
exitAll(["#b"], ["#g"], @OUT);"""
    return mk("P8_Expensive", body, s)


def p9():
    # "save every rupee; it comes back to your family": the hero moment gets a hairline frame
    body = line("b", "h", "Save every rupee.", 372, 126) + line("c", "hi", "It comes back to your family.", 572, 86, "ivory")
    s = """scrim(540, 500, 600, 290, @S(40.70), .42);
reveal("#b", @S(40.90));
frame(190, 346, 700, 196, @S(41.55));
reveal("#c", @S(43.30), .8, "power3.out");
exitAll(["#b", "#c"], ["#g"], @OUT);"""
    return mk("P9_Family", body, s, out=0.45)


ALL = [p1, p2, p3, p4, p5, p6, p7, p8, p9]
# review moments per graphic (clip-relative seconds): end of the entrance, mid hold, start of the exit
SNAP = {"P1_Roadside": [1.2, 3.4, 4.2], "P2_Camera": [0.8, 2.9, 3.7], "P3_NoHelmet": [1.5, 2.3, 2.6], "P4_PileUp": [0.9, 1.9, 2.3],
        "P5_Why": [0.6, 1.4, 1.9], "P6_SafetyMoney": [1.1, 2.4, 2.9], "P7_Light": [0.9, 2.1, 2.5], "P8_Expensive": [0.6, 1.1, 1.3],
        "P9_Family": [1.0, 2.5, 3.6]}


NPX = "C:/Program Files/nodejs/npx.cmd"


def snap(gid, d):
    env = dict(os.environ); env["PATH"] = r"C:\Program Files\nodejs;" + env["PATH"]
    ts = ",".join(f"{t:.2f}" for t in SNAP[gid] if t < d - .05)
    subprocess.run([NPX, "--yes", "hyperframes@0.8.160", "snapshot", ".", "--at", ts, "--no-end", "-o", "snaps"], cwd=OUT + gid, env=env, check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    from PIL import Image
    bgs = sorted(glob.glob(f"{W}ed/bg_{gid[:2]}*.png"))
    bg = Image.open(bgs[-1] if len(bgs) > 1 else bgs[0]).convert("RGBA").resize((1080, 1920))
    tiles = [Image.alpha_composite(bg, Image.open(f).convert("RGBA")).resize((405, 720)) for f in sorted(glob.glob(f"{OUT}{gid}/snaps/frame-*.png"))]
    sheet = Image.new("RGB", (405 * len(tiles), 720), "black")
    for i, t in enumerate(tiles):
        sheet.paste(t.convert("RGB"), (i * 405, 0))
    sheet.save(f"{W}ed/review_{gid}.png")


if __name__ == "__main__":
    want = [a for a in sys.argv[1:] if not a.startswith("--")]
    for fn in ALL:
        gid, html, d = fn()
        if want and gid not in want:
            continue
        os.makedirs(OUT + gid, exist_ok=True)
        open(OUT + gid + "/index.html", "w", encoding="utf-8").write(html)
        print(gid, round(d, 2), "s", len(html) // 1024, "KB", flush=True)
        if "--snap" in sys.argv:
            snap(gid, d)
