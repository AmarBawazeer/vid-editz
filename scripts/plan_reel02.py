"""Reel 02 (IMG_4203, Habib Jalib couplet / "repent before your last breath") edit plan.

PIECES are source ranges (seconds) laid back to back, each with a punch-in zoom so every cut reads
as intentional. Captions, pop-up graphics, B-roll and SFX are given in SOURCE seconds and mapped to
timeline frames. Writes work/reel02_plan.json and work/reel02_EN.srt. Timeline = 30 fps.
Copy this file for the next reel: only the data blocks change.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FPS = 30

# (src_in, src_out, zoom)  walk-and-talk: only the two long pauses are tightened
PIECES = [
    (2.80, 11.62, 1.00),   # couplet + "Habib Jalib ka sher hai" (walking in from the logo wall)
    (12.04, 20.12, 1.10),  # "aapka jo bhi position ho ... khuda samajh baithe"
    (20.50, 29.75, 1.00),  # "kisi pe zulm karna ... kamzor logon pe"
    (29.75, 33.20, 1.18),  # punch in: "tauba kariye, saans rukne se pehle" + walks out
]

# Subtitles only where no pop-up graphic is on screen (house rule)
LINES = [
    (12.17, 13.43, "Whatever your position,"),
    (13.67, 15.45, "and you're unjust"),
    (15.53, 17.45, "to the people below you,"),
]

# Pop-up motion graphics (src_in, src_out, id, text)
GFX = [
    (2.94, 10.15, "G1_Couplet", "The one who sat on this throne before you\nwas just as sure he was God."),
    (10.27, 11.62, "G2_Jalib", "— Habib Jalib"),
    (17.49, 20.12, "G3_God", "YOU'VE MADE YOURSELF GOD"),
    (20.61, 23.95, "G4_King", "To oppress, you don't need\nto be a KING"),
    (24.10, 29.60, "G5_List", "Some oppress their FAMILY\nsome their STAFF\nsome the WEAK"),
    (30.05, 32.60, "G6_Repent", "REPENT\nbefore your last breath."),
]
# List build-in points (source s) for G5
LIST_BEATS = [24.10, 26.10, 27.43]

# B-roll on V2 (src_in, src_out of the narration covered, file, clip source start s)
BROLL = [
    (13.67, 17.41, "office_colleague_scolded_india_pexels-7581266.mp4", 2.0),
    (24.10, 26.08, "woman_dupatta_grief_pexels-7249087.mp4", 0.5),
    (26.08, 27.42, "office_man_stressed_india_pexels-7581228.mp4", 1.0),
    (27.42, 29.60, "woman_carrying_load_sunset_pexels-14280299.mp4", 3.0),
]

# SFX (src time of the hit, file, gain dB)
SFX = [
    (2.80, "sfx_whoosh_soft.wav", -6),
    (10.20, "sfx_swish_short.wav", -10),
    (13.60, "sfx_whoosh_soft.wav", -10),
    (17.45, "sfx_swish_short.wav", -8),
    (20.58, "sfx_swish_short.wav", -8),
    (24.05, "sfx_swish_short.wav", -10),
    (26.05, "sfx_swish_short.wav", -10),
    (27.38, "sfx_swish_short.wav", -10),
    (29.98, "impact_mixkit-1143.mp3", -9),
]
OUTRO_OVERLAP = 0.17  # Felix outro starts this many seconds before the last piece ends


rec, plan = 0, []
for a, b, z in PIECES:
    sf, ef = round(a * FPS), round(b * FPS)
    plan.append({"src_in": sf, "src_out": ef, "rec_in": rec, "rec_out": rec + (ef - sf), "zoom": z})
    rec += ef - sf
total = rec


def to_tl(t):
    """source seconds -> timeline frame (clamped into the piece containing t, or the next piece)."""
    f = t * FPS
    for p in plan:
        if p["src_in"] <= f < p["src_out"]:
            return round(p["rec_in"] + (f - p["src_in"]))
        if f < p["src_in"]:
            return p["rec_in"]
    return total


caps = [[to_tl(a), to_tl(b), t] for a, b, t in LINES]
for i in range(len(caps) - 1):  # close tiny gaps so captions don't flicker
    if caps[i + 1][0] - caps[i][1] < 10:
        caps[i][1] = caps[i + 1][0]


def tc(f):
    s = f / FPS
    return f"{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{int(s % 60):02d},{int(round((s % 1) * 1000)) % 1000:03d}"


os.makedirs(os.path.join(ROOT, "work"), exist_ok=True)
srt = "\n".join(f"{i}\n{tc(a)} --> {tc(b)}\n{t}\n" for i, (a, b, t) in enumerate(caps, 1))
open(os.path.join(ROOT, "work", "reel02_EN.srt"), "w", encoding="utf-8").write(srt)

out = {
    "fps": FPS, "total_frames": total, "outro_rec_in": total - round(OUTRO_OVERLAP * FPS),
    "pieces": plan,
    "captions": caps,
    "gfx": [{"id": i, "text": t, "rec_in": to_tl(a), "rec_out": to_tl(b)} for a, b, i, t in GFX],
    "list_beats": [to_tl(t) for t in LIST_BEATS],
    "broll": [{"file": f, "src_start_s": s, "rec_in": to_tl(a), "rec_out": to_tl(b)} for a, b, f, s in BROLL],
    "sfx": [{"file": f, "gain_db": g, "rec_in": to_tl(t)} for t, f, g in SFX],
}
json.dump(out, open(os.path.join(ROOT, "work", "reel02_plan.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"pieces: {len(plan)}  speech: {total / FPS:.2f}s  outro at {out['outro_rec_in'] / FPS:.2f}s")
for p in plan:
    print(f"  src {p['src_in'] / FPS:6.2f}-{p['src_out'] / FPS:6.2f} -> tl {p['rec_in']:4d}-{p['rec_out']:4d}  zoom {p['zoom']}")
for g in out["gfx"] + out["broll"] + out["sfx"]:
    print(" ", g.get("id", g.get("file")), g["rec_in"], g.get("rec_out", ""))
print("captions:", caps)
