"""Reel 0540 "sales job": build the editable timeline "0540 Edit" in the Resolve project 0540 (duplicate of Timeline 1 = the
zero-pause base cut from build_cut.py: 16 pieces; Timeline 1 stays untouched). NO colour work anywhere (user: "don't touch the
colour grading"): no CDL on any clip; the Grade track is left empty for the user's own Adjustment Clip.
Tracks (bottom -> top): V1 Footage (plain pieces) · Camera (slow push-ins, hard punch changes, crash zooms; one clip per piece,
make_camera.py) · B-roll A · B-roll B · Behind text (giant SALES / 36) · Cutout (the presenter, cut out of the Camera clip, so
the word sits behind him) · Grade (empty) · Bottom vignette · Film grain (Overlay) · Pop-ups · Logo · Outro · Safe zone (off).
Audio: A1 voice (cleaned, -14 LUFS, inside the footage clip) · SFX transitions · SFX graphics. No music, no captions track.
Run with system python from the repo root: python -X utf8 videos/0540/work/build_0540.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REEL = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, Timeline

r, p, mp = connect("0540")
RN = os.path.join(REEL, "renders")
POP, BEHIND, CUTV, SFXV, CAMV = "popups_v3.mov", "behind_v4.mov", 2, 2, 2
mp.SetCurrentFolder(mp.GetRootFolder())
B = bin_(mp, "0540 build")
T = Timeline(p, mp, "0540 Edit", source="Timeline 1")
tl, t0 = T.tl, T.t0
M = lambda path: media(mp, os.path.abspath(path), B)
nframes = lambda it: int(float(it.GetClipProperty("Frames") or 10 ** 6))
END, OUTRO_AT, OUTRO_N = 1298, 1282, 167
tl.SetTrackName("video", 1, "Footage")

PIECES = json.load(open(os.path.join(HERE, "plan.json")))["pieces"]
ti = T.track("video", "Camera"); rec = 0; START = {}
for q in PIECES:
    n = q["src_out"] - q["src_in"]; START[q["name"]] = rec
    T.put(M(os.path.join(RN, "cam", f"cam_{q['name']}_v{CAMV}.mov")), 0, n, ti, rec); rec += n
assert rec == END, rec

sys.path.insert(0, HERE)
import make_broll as MB
tba, tbb = T.track("video", "B-roll A"), T.track("video", "B-roll B")
for c in MB.clips:
    T.put(M(os.path.join(REEL, "broll", f"{c[0]}_v{MB.VER}.mov")), 0, c[4] - c[3], tba if c[7] == "BA" else tbb, c[3])

G = json.load(open(os.path.join(HERE, "gfx_plan.json"), encoding="utf-8"))["behind"]
tb, tc = T.track("video", "Behind text"), T.track("video", "Cutout")
beh = M(os.path.join(RN, BEHIND))
for key, (a, b) in G.items():
    T.put(beh, a, b - a, tb, a)
    T.put(M(os.path.join(RN, f"cutout_{key}_v{CUTV}.mov")), 0, b - a, tc, a)
T.track("video", "Grade (Adjustment Clip here)")

T.put(M(os.path.join(RN, "bottom_vignette_1361f_v1.mov")), 0, END, T.track("video", "Bottom vignette"), 0)
tg = T.track("video", "Film grain"); grain = M(os.path.join(RN, "cine_grain_120f_v1.mov"))
for a in range(0, END, 120):
    T.put(grain, 0, min(120, END - a), tg, a)
for it in tl.GetItemListInTrack("video", tg):
    it.SetProperty("CompositeMode", 6); it.SetProperty("Opacity", 55.0)        # 6 = Overlay: mid-grey is neutral
print("grain composite", tl.GetItemListInTrack("video", tg)[0].GetProperty("CompositeMode"), tl.GetItemListInTrack("video", tg)[0].GetProperty("Opacity"))

tp = T.track("video", "Pop-ups"); pop = M(os.path.join(RN, POP))
SPLIT = [0, 125, 325, 478, 565, 666, 790, 918, 979, 1098, 1182, END]            # quiet frames between pop-ups
for a, b in zip(SPLIT, SPLIT[1:]):
    T.put(pop, a, min(b, nframes(pop)) - a, tp, a)
T.put(M(os.path.join(RN, "logo_only_shadow_1361f.mov")), 0, END, T.track("video", "Logo"), 0)
T.put(M(os.path.join(RN, "outro_fadein_v1.mov")), 0, OUTRO_N, T.track("video", "Outro"), OUTRO_AT)
ts = T.track("video", "Safe zone")
T.put(M(os.path.abspath("assets/reels_safe_zone_1080x1920.png")), 0, 150, ts, 0)
tl.SetTrackEnable("video", ts, False)

# --- SFX beds (each in its own call; never linked to the voice)
for name, f in [("SFX transitions", f"r0540_sfx_transitions_v{SFXV}.wav"), ("SFX graphics", f"r0540_sfx_graphics_v{SFXV}.wav")]:
    ta = T.track("audio", name)
    item = M(os.path.join(REEL, "audio", f))
    T.put(item, 0, min(nframes(item), OUTRO_AT + OUTRO_N), ta, 0, mtype=2)

mp.SetCurrentFolder(mp.GetRootFolder())
T.dump()
r.GetProjectManager().SaveProject()
