"""Reel IMG_0332 ("Felicity, Shadnagar: corner plot 19.5 lakh") edit plan, from videos/img0268/work/plan.py.
Everything is in SOURCE seconds and mapped to timeline frames after the cuts. Timeline = 30 fps.
Writes work/plan.json and work/IMG_0332_EN.srt."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
FPS = 30
HEAD, TAIL = 0.88, 20.50
PAD = 0.05
# Pauses below -32 dB (scripts/envelope.py; speech -18 dB, street -52 dB). Only between phrases; the
# short mid-phrase dips (2.40, 6.50, 7.84, 17.61, 18.48) stay so the speech sounds human.
PAUSES = [(5.53, 6.25), (11.31, 11.77), (14.44, 15.12), (19.23, 19.71)]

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


# Punch-ins (source second, scale). Split points inside a piece give a pattern interrupt every 2-4 s.
ZOOMS = [(0.88, 1.00), (3.40, 1.18), (6.20, 1.00), (9.05, 1.22), (11.72, 1.12), (13.15, 1.28), (15.07, 1.00),
         (17.30, 1.20), (19.66, 1.30)]

# Captions, only where no pop-up graphic is on screen.
LINES = [
    (11.78, 12.30, "So call now"),
    (12.32, 13.10, "and come quickly"),
    (19.73, 20.41, "AAJAIYE LELIJIYE"),
]

# Pop-ups (id, src_in, src_out)
GFX = [("P0_Felicity", 0.92, 2.33), ("P1_Corner", 2.33, 5.53), ("P2_Inside", 6.20, 9.05), ("P3_Size", 9.05, 11.31),
       ("P4_Fast", 13.15, 14.44), ("P5_Deadline", 15.07, 17.30), ("P6_RatesUp", 17.30, 19.23)]

# B-roll (id, src_in, src_out, file, seconds into the clip). Plots beat gets the face circle.
V = "assets/stock/video/"
S = "videos/img0332/work/site/"   # the client's own site footage (Downloads/broll/construction), CFR copies
BROLL = [("SiteFlag", 13.15, 13.95, S + "flags-excavator-distance-0178.mp4", 2.0),
         ("SiteMixer", 13.95, 15.40, S + "concrete-mixer-workers-0182.mp4", 3.0),
         ("SitePillar", 15.40, 16.27, S + "workers-setting-pillar-0183.mp4", 3.0),
         ("SitePipe", 16.27, 17.14, S + "pipe-laid-in-trench-0202.mp4", 0.5)]

end = tl(TAIL)
last_word_end = tl(20.41)
outro_at = last_word_end - 5


def srt_time(frame):
    ms = int(round(frame * 1000 / FPS))
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


with open(os.path.join(ROOT, "IMG_0332_EN.srt"), "w", encoding="utf-8") as f:
    for i, (a, b, t) in enumerate(LINES, 1):
        f.write(f"{i}\n{srt_time(tl(a))} --> {srt_time(tl(b))}\n{t}\n\n")

plan = {"fps": FPS, "cuts": cuts, "head": head, "tail": tail, "pieces": [{"src_in": a, "src_out": b} for a, b in pieces],
        "end": end, "outro_at": outro_at,
        "zooms": [{"frame": tl(s), "scale": z} for s, z in ZOOMS],
        "gfx": [{"id": i, "start": tl(a), "end": tl(b)} for i, a, b in GFX],
        "broll": [{"id": i, "start": tl(a), "end": tl(b), "file": f, "in": int(c * FPS)} for i, a, b, f, c in BROLL]}
json.dump(plan, open(os.path.join(ROOT, "plan.json"), "w", encoding="utf-8"), indent=1)
if __name__ == "__main__":
    print("pieces", pieces, "length", round(end / FPS, 2), "s; outro at", round(outro_at / FPS, 2))
    print("cuts at timeline frames", [tl(b / FPS) for a, b in cuts])
    for g in plan["gfx"] + plan["broll"]:
        print(g["id"], round(g["start"] / FPS, 2), round(g["end"] / FPS, 2))
