"""Reel IMG_0268 ("Time and commitment") edit plan, from scripts/plan_reel02.py.
Everything is in SOURCE seconds and mapped to timeline frames after the cuts. Timeline = 30 fps.
Writes work/plan.json and work/IMG_0268_EN.srt."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
FPS = 30
HEAD, TAIL = 1.70, 51.20
PAD = 0.05
# Pauses below -40 dB (scripts/envelope.py). Speech -24 dB, room -57 dB.
PAUSES = [(4.90, 5.41), (5.81, 6.08), (8.19, 8.87), (12.35, 12.82), (14.58, 14.98), (16.55, 17.01), (19.65, 20.31),
          (22.27, 22.76), (28.93, 34.35), (38.50, 39.28), (45.21, 45.94), (48.89, 49.14)]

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


# Punch-ins (source second of the cut, scale). Face stays at x 470, y 800 after the handheld push-in.
ZOOMS = [(1.70, 1.00), (5.36, 1.22), (8.82, 1.00), (12.77, 1.30), (14.93, 1.00), (22.71, 1.00), (24.30, 1.20), (26.16, 1.36),
         (34.30, 1.00), (36.92, 1.24), (39.23, 1.32), (41.20, 1.00), (45.89, 1.00), (47.95, 1.30), (49.09, 1.38)]

# Captions, only where no pop-up graphic is on screen.
LINES = [
    (8.91, 10.60, "One thing I still don't get"),
    (10.73, 11.46, "In the Gulf"),
    (11.46, 12.36, "or even the West,"),
    (12.83, 14.56, "all of us living abroad"),
    (14.99, 16.54, "do our jobs properly,"),
    (17.01, 17.84, "turn up on time,"),
    (17.88, 19.62, "and take our work seriously"),
    (22.83, 24.26, "Whatever business you run,"),
    (24.35, 26.14, "the time you gave people,"),
    (26.20, 27.90, "deliver the work by then"),
    (39.30, 41.24, "It's easy for every NRI"),
    (41.25, 42.26, "once you're back in India"),
    (45.97, 47.96, "Hyderabad has so much work"),
]

# Pop-ups (id, src_in, src_out)
GFX = [("P0_Hook", 1.75, 4.88), ("P1_TwoThings", 5.38, 8.17), ("P2_Gap", 20.28, 22.25), ("P3_MoreWork", 27.95, 28.93),
       ("P4_Shortage", 34.33, 38.48), ("P5_FillGap", 42.33, 45.20), ("P6_End", 48.22, 51.10)]

# B-roll (id, src_in, src_out, file, seconds into the clip)
V = "assets/stock/video/"
BROLL = [("Dubai", 10.73, 11.46, V + "dubai_interchange_towers_pexels-19444205.mp4", 2.0),
         ("West", 11.46, 12.36, V + "newyork_street_flags_cabs_pexels-5834559.mp4", 2.0),
         ("Laptop", 14.99, 16.54, V + "indian_man_laptop_office_pexels-7125805.mp4", 1.0),
         ("Clock", 17.01, 17.86, V + "gold_alarm_clock_hands_pexels-7594018.mp4", 2.0),
         ("Towers", 20.28, 22.27, V + "hyderabad_it_towers_pexels-13759626.mp4", 1.0),
         ("Watch", 26.84, 27.90, V + "smartwatch_wrist_checking_pexels-8027978.mp4", 6.0),
         ("Plane", 41.25, 42.26, V + "plane_wing_landing_city_pexels-13067174.mp4", 3.0),
         ("Flags", 42.33, 43.70, V + "indian_man_laptop_flags_pexels-9346266.mp4", 2.0),
         ("Metro", 45.97, 47.96, V + "hyderabad_metro_aerial_pexels-16466805.mp4", 2.0)]

# SFX (file, source second it lands on, gain dB)
S = "assets/stock/sfx/"
SFX = [(S + "tick_mixkit-2568.mp3", 1.83, -16), (S + "click_mixkit-1133.mp3", 5.41, -16), (S + "click_mixkit-1133.mp3", 6.79, -16),
       (S + "whoosh_mixkit-1485.mp3", 10.70, -20), (S + "whoosh_mixkit-1490.mp3", 11.44, -22), (S + "tick_mixkit-2568.mp3", 17.01, -16),
       (S + "whoosh_mixkit-1491.mp3", 20.26, -20), (S + "impact_mixkit-1143.mp3", 20.90, -18), (S + "riser_mixkit-632.mp3", 33.60, -24),
       (S + "impact_mixkit-1143.mp3", 37.26, -18), (S + "whoosh_mixkit-1492.mp3", 41.23, -20), (S + "click_mixkit-1133.mp3", 44.57, -14),
       (S + "cinematic-impact_mixkit-2896.mp3", 49.14, -20)]

end = tl(TAIL)
last_word_end = tl(51.09)
outro_at = last_word_end - 5


def srt_time(frame):
    ms = int(round(frame * 1000 / FPS))
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


with open(os.path.join(ROOT, "IMG_0268_EN.srt"), "w", encoding="utf-8") as f:
    for i, (a, b, t) in enumerate(LINES, 1):
        f.write(f"{i}\n{srt_time(tl(a))} --> {srt_time(tl(b))}\n{t}\n\n")

plan = {"fps": FPS, "cuts": cuts, "head": head, "tail": tail, "pieces": [{"src_in": a, "src_out": b} for a, b in pieces],
        "end": end, "outro_at": outro_at,
        "zooms": [{"frame": tl(s), "scale": z} for s, z in ZOOMS],
        "gfx": [{"id": i, "start": tl(a), "end": tl(b)} for i, a, b in GFX],
        "broll": [{"id": i, "start": tl(a), "end": tl(b), "file": f, "in": int(c * FPS)} for i, a, b, f, c in BROLL],
        "sfx": [{"file": f, "at": tl(s), "db": d} for f, s, d in SFX]}
json.dump(plan, open(os.path.join(ROOT, "plan.json"), "w", encoding="utf-8"), indent=1)
print("pieces", len(pieces), "length", round(end / FPS, 2), "s; outro at", round(outro_at / FPS, 2))
for g in plan["gfx"]:
    print(g["id"], round(g["start"] / FPS, 2), round(g["end"] / FPS, 2), round((g["end"] - g["start"]) / FPS, 2))
