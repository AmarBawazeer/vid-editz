"""Reel IMG_0336 ("Hyderabad winter? 16-18 degrees, two pleasant months") edit plan, from videos/img0332/work/plan.py.
Everything is in SOURCE seconds and mapped to timeline frames after the cuts. Timeline = 30 fps.
Writes work/plan.json and work/IMG_0336_EN.srt."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
FPS = 30
HEAD, TAIL = 1.62, 21.40
PAD = 0.05
# Pauses below -40 dB (scripts/envelope.py; speech -25 dB, office -64 dB). The 7.25 and 19.6 breaths stay.
PAUSES = [(2.78, 3.45), (8.06, 8.88), (12.97, 13.88), (17.64, 18.24)]

cuts = [(int(round((a + PAD) * FPS)), int(round((b - PAD) * FPS))) for a, b in PAUSES]
head, tail = int(round(HEAD * FPS)), int(round(TAIL * FPS))
pieces, at = [], head
for a, b in cuts:
    pieces.append((at, a)); at = b
pieces.append((at, tail))


def tl(sec):
    """Source seconds -> timeline frame after the cuts."""
    f = int(round(sec * FPS)); out = 0
    for a, b in pieces:
        if f >= b:
            out += b - a
        elif f > a:
            return out + f - a
        else:
            return out
    return out


CUT_SRC = [b / FPS for a, b in cuts]          # first source second after each cut
# Punch-ins (source second, scale). Face ~ (570, 790).
ZOOMS = [(1.62, 1.00), (3.40, 1.20), (4.78, 1.07), (8.88, 1.24), (18.24, 1.12)]

# Captions, only where no pop-up graphic is on screen.
LINES = [(18.28, 19.56, "For everyone else,")]

# Pop-ups (id, src_in, src_out)
GFX = [("P0_Hyd", 1.66, 2.83), ("P1_Degrees", 3.40, 6.15), ("P2_Sweater", 6.15, 8.06), ("P3_NotWinter", 8.88, 10.08),
       ("P4_TwoMonths", 10.08, 12.97), ("P5_Early", 13.88, 17.64), ("P6_Same", 19.62, 21.40)]

# B-roll (id, src_in, src_out, file, seconds into the clip). Qutb Shahi + flyover get the face circle.
V = "assets/stock/video/"
BROLL = [("QutbShahi", 10.08, 12.97, V + "qutb_shahi_tomb_lawn_hyderabad_pexels-20801357.mp4", 1.0),
         ("MistySunrise", 12.97, 15.40, V + "misty_sunrise_fields_pexels-15499818.mp4", 4.0),
         ("Chai", 15.40, 17.64, V + "chai_stall_steam_jacket_india_pexels-20188099.mp4", 0.2),
         ("Flyover", 19.62, 21.40, V + "hyderabad_flyover_road_morning_pexels-18752124.mp4", 2.0)]
CIRCLES = [("C1", 10.08, 12.97), ("C2", 19.62, 21.40)]
BEHIND = ("WINTER?", 1.66, 2.83)

end = tl(TAIL)
last_word_end = tl(21.13)
outro_at = last_word_end - 5


def srt_time(frame):
    ms = int(round(frame * 1000 / FPS))
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


with open(os.path.join(ROOT, "IMG_0336_EN.srt"), "w", encoding="utf-8") as f:
    for i, (a, b, t) in enumerate(LINES, 1):
        f.write(f"{i}\n{srt_time(tl(a))} --> {srt_time(tl(b))}\n{t}\n\n")

plan = {"fps": FPS, "cuts": cuts, "head": head, "tail": tail, "pieces": [{"src_in": a, "src_out": b} for a, b in pieces],
        "end": end, "outro_at": outro_at, "cut_frames": [tl(s) for s in CUT_SRC],
        "zooms": [{"frame": tl(s), "scale": z} for s, z in ZOOMS],
        "gfx": [{"id": i, "start": tl(a), "end": tl(b)} for i, a, b in GFX],
        "broll": [{"id": i, "start": tl(a), "end": tl(b), "file": f, "in": int(c * FPS)} for i, a, b, f, c in BROLL],
        "circles": [{"id": i, "start": tl(a), "end": tl(b)} for i, a, b in CIRCLES],
        "behind": {"text": BEHIND[0], "start": tl(BEHIND[1]), "end": tl(BEHIND[2])}}
for z in plan["zooms"]:
    c = min(plan["cut_frames"], key=lambda x: abs(x - z["frame"]))
    if 0 < abs(c - z["frame"]) <= 2:
        z["frame"] = c
for g in plan["gfx"] + plan["broll"] + plan["circles"]:     # edges within 2 frames of a cut sit exactly on it
    for k in ("start", "end"):
        c = min(plan["cut_frames"], key=lambda x: abs(x - g[k]))
        if 0 < abs(c - g[k]) <= 2:
            g[k] = c
json.dump(plan, open(os.path.join(ROOT, "plan.json"), "w", encoding="utf-8"), indent=1)
if __name__ == "__main__":
    print("pieces", pieces, "length", round(end / FPS, 2), "s; outro at", round(outro_at / FPS, 2))
    print("cuts at timeline frames", plan["cut_frames"])
    for g in plan["gfx"] + plan["broll"] + plan["circles"]:
        print(g["id"], g["start"], g["end"], round(g["start"] / FPS, 2), round(g["end"] / FPS, 2))
