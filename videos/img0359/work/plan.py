"""Reel IMG_0359 ("Everyone's short on time, but just do it… your attitude shows your altitude") edit plan, from videos/img0336/work/plan.py.
Everything is in SOURCE seconds and mapped to timeline frames after the cuts. Timeline = 30 fps.
Writes work/plan.json and work/IMG_0359_EN.srt."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
FPS = 30
HEAD, TAIL = 2.50, 34.30
PAD = 0.06
# Pauses below -42 dB (scripts/envelope.py; speech -25 dB, room -64 dB). The 12.14-12.40 breath stays.
PAUSES = [(3.96, 4.36), (4.59, 4.94), (6.54, 7.23), (13.15, 14.18), (16.35, 17.05), (20.26, 20.91), (21.29, 21.72),
          (22.71, 23.33), (25.23, 25.79), (29.17, 30.17)]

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


# Face centre in the 1080x1920 frame (source second -> px), read off gridded frames; Abid walks from the FELIX wall to the glass door.
FACE = [(2.5, 540, 870), (5.5, 510, 870), (7.8, 420, 840), (11.0, 450, 840), (14.5, 600, 810), (15.8, 525, 825), (18.5, 465, 795),
        (21.0, 450, 810), (24.0, 495, 795), (27.0, 510, 840), (31.0, 465, 870), (34.3, 465, 870)]


def face(sec):
    for (a, x0, y0), (b, x1, y1) in zip(FACE, FACE[1:]):
        if a <= sec <= b:
            k = (sec - a) / (b - a)
            return round(x0 + (x1 - x0) * k), round(y0 + (y1 - y0) * k)
    return FACE[-1][1:]


CUT_SRC = [b / FPS for a, b in cuts]          # first source second after each cut
# Punch-ins (source second, scale). Each uncovered cut gets a real zoom change.
ZOOMS = [(2.50, 1.00), (4.36, 1.18), (4.94, 1.04), (7.23, 1.20), (8.633, 1.00), (14.18, 1.22), (17.05, 1.00), (20.91, 1.10), (21.72, 1.24),
         (23.33, 1.05), (25.79, 1.15), (30.17, 1.00), (32.10, 1.20)]

# Captions, only where no pop-up graphic is on screen (none: every line has a pop-up).
LINES = []

# Pop-ups (id, src_in, src_out): paper-collage language (pinned notes, tape, marker, slapped on at 12 fps)
GFX = [("P0_Time", 2.55, 3.96), ("P1_JustDo", 4.36, 7.37), ("P2_Something", 7.37, 8.62), ("P3_Talk", 8.70, 9.90),
       ("P4_Nothing", 9.90, 13.15), ("P5_Winner", 14.18, 16.35), ("P6_Dubai", 17.05, 20.26), ("P7_Efforts", 20.91, 22.71),
       ("P8_Altitude", 23.33, 25.23), ("P9_Ponder", 25.79, 29.17), ("P10_GoodBig", 30.17, 34.00)]

# B-roll (id, src_in, src_out, seconds into the clip); files come from work/broll.json. DUBAI + ALTITUDE get the face circle.
BROLL = [("DUBAI", 16.15, 21.10), ("ALTITUDE", 22.45, 25.95), ("CITY", 28.75, 30.75)]
CIRCLES = [("C1", 17.05, 20.26), ("C2", 23.33, 25.23)]
BEHIND = ("ATTITUDE", 14.18, 16.35)

end = tl(TAIL)
last_word_end = tl(34.13)
outro_at = last_word_end - 5


def srt_time(frame):
    ms = int(round(frame * 1000 / FPS))
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


with open(os.path.join(ROOT, "IMG_0359_EN.srt"), "w", encoding="utf-8") as f:
    for i, (a, b, t) in enumerate(LINES, 1):
        f.write(f"{i}\n{srt_time(tl(a))} --> {srt_time(tl(b))}\n{t}\n\n")

plan = {"fps": FPS, "cuts": cuts, "head": head, "tail": tail, "pieces": [{"src_in": a, "src_out": b} for a, b in pieces],
        "end": end, "outro_at": outro_at, "cut_frames": [tl(s) for s in CUT_SRC],
        "zooms": [{"frame": tl(s), "scale": z, "src": s} for s, z in ZOOMS],
        "gfx": [{"id": i, "start": tl(a), "end": tl(b)} for i, a, b in GFX],
        "broll": [{"id": i, "start": tl(a), "end": tl(b)} for i, a, b in BROLL],
        "circles": [{"id": i, "start": tl(a), "end": tl(b), "face": face((a + b) / 2)} for i, a, b in CIRCLES],
        "behind": {"text": BEHIND[0], "start": tl(BEHIND[1]), "end": tl(BEHIND[2])},
        "face": FACE}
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
    print("zooms", [(z["frame"], z["scale"]) for z in plan["zooms"]])
    for g in plan["gfx"] + plan["broll"] + plan["circles"]:
        print(g["id"], g["start"], g["end"], round(g["start"] / FPS, 2), round(g["end"] / FPS, 2))
