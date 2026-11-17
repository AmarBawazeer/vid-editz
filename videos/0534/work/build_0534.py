"""Reel 0534 (cinematic pass): build the editable timeline "0534 Edit" in the Resolve project 0534 (duplicate of Timeline 1 = the
base cut from build_cut.py: 8 pieces, silences removed; Timeline 1 stays untouched).
Tracks (bottom -> top): V1 footage (plain pieces) · Camera (slow dolly push-ins + crash-zoom cuts, one clip per piece, from
make_camera.py) · B-roll A · B-roll B · Grade (empty: an Adjustment Clip goes here, over everything that shows footage) ·
Cine vignette · Film grain (Overlay) · Pop-ups · Captions · Logo · Outro · Safe zone (off).
Audio: A1 voice (cleaned, -14 LUFS, inside the footage clip) · SFX transitions · SFX graphics.
Run with system python from the repo root: python -X utf8 videos/0534/work/build_0534.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REEL = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, Timeline

r, p, mp = connect("0534")
RN = os.path.join(REEL, "renders")
POP, CAP, SFXV, CAMV = "popups_v2.mov", "captions_v1.mov", 1, 1
mp.SetCurrentFolder(mp.GetRootFolder())
B = bin_(mp, "0534 build")
T = Timeline(p, mp, "0534 Edit", source="Timeline 1")
tl, t0 = T.tl, T.t0
M = lambda path: media(mp, os.path.abspath(path), B)
nframes = lambda it: int(float(it.GetClipProperty("Frames") or 10 ** 6))
END, OUTRO_AT, OUTRO_N = 1128, 1112, 167
tl.SetTrackName("video", 1, "Footage")

PIECES = json.load(open(os.path.join(HERE, "plan.json")))["pieces"]
ti = T.track("video", "Camera"); rec = 0
for q in PIECES:
    n = q["src_out"] - q["src_in"]
    T.put(M(os.path.join(RN, "cam", f"cam_{q['name']}_v{CAMV}.mov")), 0, n, ti, rec); rec += n

sys.path.insert(0, HERE)
import make_broll as MB
tba, tbb = T.track("video", "B-roll A"), T.track("video", "B-roll B")
for c in MB.clips:
    T.put(M(os.path.join(REEL, "broll", f"{c[0]}_v{MB.VER}.mov")), 0, c[4] - c[3], tba if c[7] == "BA" else tbb, c[3])
T.track("video", "Grade (Adjustment Clip here)")

T.put(M(os.path.join(RN, "bottom_vignette_v6.mov")), 0, END, T.track("video", "Bottom vignette"), 0)
tg = T.track("video", "Film grain"); grain = M(os.path.join(RN, "cine_grain_120f_v1.mov"))
for a in range(0, END, 120):
    T.put(grain, 0, min(120, END - a), tg, a)
for it in tl.GetItemListInTrack("video", tg):
    it.SetProperty("CompositeMode", 6); it.SetProperty("Opacity", 55.0)        # 6 = Overlay: mid-grey is neutral
print("grain composite", tl.GetItemListInTrack("video", tg)[0].GetProperty("CompositeMode"), tl.GetItemListInTrack("video", tg)[0].GetProperty("Opacity"))

G = json.load(open(os.path.join(HERE, "gfx_plan.json"), encoding="utf-8"))
tp = T.track("video", "Pop-ups"); pop = M(os.path.join(RN, POP))
for a, b in [(0, 200), (200, 308), (308, 444), (444, 570), (570, 660), (660, 786), (786, 852), (852, 960), (960, END)]:   # split at quiet frames
    T.put(pop, a, min(b, nframes(pop)) - a, tp, a)
tc = T.track("video", "Captions"); cap = M(os.path.join(RN, CAP))
for a, b, txt in G["cues"]:
    fa, fb = round(a * 30), round(b * 30)
    T.put(cap, fa, fb - fa, tc, fa)
T.put(M(os.path.join(RN, "logo_only_shadow_1128f.mov")), 0, END, T.track("video", "Logo"), 0)
T.put(M(os.path.join(RN, "outro_fadein_v1.mov")), 0, OUTRO_N, T.track("video", "Outro"), OUTRO_AT)
ts = T.track("video", "Safe zone")
T.put(M(os.path.abspath("assets/reels_safe_zone_1080x1920.png")), 0, 150, ts, 0)
tl.SetTrackEnable("video", ts, False)

# --- SFX beds (each in its own call; never linked to the voice)
for name, f in [("SFX transitions", f"r0534_sfx_transitions_v{SFXV}.wav"), ("SFX graphics", f"r0534_sfx_graphics_v{SFXV}.wav")]:
    ta = T.track("audio", name)
    item = M(os.path.join(REEL, "audio", f))
    T.put(item, 0, min(nframes(item), OUTRO_AT + OUTRO_N), ta, 0, mtype=2)

mp.SetCurrentFolder(mp.GetRootFolder())
T.dump()
r.GetProjectManager().SaveProject()
