"""Reel IMG_0357 (helmets + camera e-challans: "common sense, save your money") edit plan, from videos/img0336/work/plan.py.
Everything is in SOURCE seconds and mapped to timeline frames after the cuts. Timeline = 30 fps.
Writes work/plan.json and work/IMG_0357_EN.srt."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
FPS = 30
HEAD, TAIL = 3.58, 45.10
PAD = 0.08
# Pauses below -40 dB (scripts/envelope.py: speech -25 dB, office -64 dB). Short breaths (< 0.45 s) stay.
PAUSES = [(6.00, 6.70), (11.45, 12.07), (15.60, 16.32), (19.04, 20.09), (22.60, 23.56), (25.09, 26.10),
          (31.43, 31.99), (33.26, 34.02), (36.63, 37.33)]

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
# Punch-ins (source second, scale). Face ~ (555, 975) in the 1080x1920 frame. Text-behind pieces stay wide (1.0).
ZOOMS = [(3.58, 1.00), (6.62, 1.16), (11.99, 1.06), (16.24, 1.10), (20.01, 1.18), (23.48, 1.00), (26.02, 1.08),
         (31.91, 1.22), (33.94, 1.07), (37.25, 1.28), (38.71, 1.10)]

# Captions, only where no pop-up graphic is on screen.
LINES = [(3.66, 6.06, "Think it through, and things get clear."),
         (31.95, 33.30, "And if losing money hurts..."),
         (37.30, 38.26, "Enough now, bhai.")]

# Pop-ups (id, src_in, src_out)
GFX = [("P1_Roadside", 6.62, 11.20), ("P2_Camera", 11.20, 15.68), ("P3_NoHelmet", 16.24, 19.12), ("P4_PileUp", 20.01, 22.68),
       ("P5_Why", 26.02, 28.36), ("P6_SafetyMoney", 28.36, 31.51), ("P7_Light", 33.94, 36.71),
       ("P8_Expensive", 38.71, 40.30), ("P9_Family", 40.30, 45.10)]

# B-roll (id, src_in, src_out, file, seconds into the clip)
V = "assets/stock/video/"
BROLL = [("CityRoad", 11.20, 16.40, V + "hyderabad_city_road_red_bus_pexels-20599011.mp4", 3.0),
         ("HelmetOff", 16.40, 20.25, V + "rider_removing_helmet_highway_india_pexels-20493621.mp4", 1.0),
         ("HelmetMirror", 25.10, 28.36, V + "helmet_on_motorcycle_mirror_pexels-8745478.mp4", 4.0),
         ("RidePOV", 28.36, 31.70, V + "helmet_pov_highway_ride_india_pexels-15247315.mp4", 30.0),
         ("SunsetCity", 38.55, 40.30, V + "hyderabad_sunset_junction_aerial_pexels-20222453.mp4", 3.0)]
CIRCLES = [("C1", 11.99, 15.68), ("C2", 26.02, 31.51), ("C3", 38.71, 40.30)]
BEHIND = [("CLARITY", 3.58, 6.08), ("COMMON SENSE", 23.48, 25.17)]

end = tl(TAIL)
last_word_end = tl(44.90)
outro_at = last_word_end - 5


def srt_time(frame):
    ms = int(round(frame * 1000 / FPS))
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


with open(os.path.join(ROOT, "IMG_0357_EN.srt"), "w", encoding="utf-8") as f:
    for i, (a, b, t) in enumerate(LINES, 1):
        f.write(f"{i}\n{srt_time(tl(a))} --> {srt_time(tl(b))}\n{t}\n\n")

plan = {"fps": FPS, "cuts": cuts, "head": head, "tail": tail, "pieces": [{"src_in": a, "src_out": b} for a, b in pieces],
        "end": end, "outro_at": outro_at, "cut_frames": [tl(s) for s in CUT_SRC],
        "zooms": [{"frame": tl(s), "scale": z} for s, z in ZOOMS],
        "gfx": [{"id": i, "start": tl(a), "end": tl(b)} for i, a, b in GFX],
        "broll": [{"id": i, "start": tl(a), "end": tl(b), "file": f, "in": int(c * FPS)} for i, a, b, f, c in BROLL],
        "circles": [{"id": i, "start": tl(a), "end": tl(b)} for i, a, b in CIRCLES],
        "behind": [{"text": t, "start": tl(a), "end": tl(b), "src_in": int(round(a * FPS))} for t, a, b in BEHIND]}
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
    for g in plan["gfx"] + plan["broll"] + plan["circles"] + plan["behind"]:
        print(g.get("id", g.get("text")), g["start"], g["end"], round(g["start"] / FPS, 2), round(g["end"] / FPS, 2))
