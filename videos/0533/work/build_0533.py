"""Reel 0533: build the editable timeline "0533 Edit" in the Resolve project 0533 (duplicate of Timeline 1 = the base cut from
build_cut.py: 5 pieces, silences removed, punch-ins 1.15 / 1.18 on pieces B and E; Timeline 1 stays untouched).
Tracks (bottom -> top): V1 footage · Cut FX (zoom-throughs) · B-roll A · B-roll B · Grade (empty: an Adjustment Clip goes here,
over everything that shows footage) · Pop-ups · Captions · Logo · Outro · Safe zone (off).
Audio: A1 voice (cleaned, -14 LUFS, inside the footage clip) · SFX transitions · SFX graphics.
One clip per element/cue so each stays editable. Run with system python from the repo root: python -X utf8 videos/0533/work/build_0533.py"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REEL = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, Timeline

r, p, mp = connect("0533")
RN = os.path.join(REEL, "renders")
POP, CAP, SFXV = "popups_v1.mov", "captions_v1.mov", 1
mp.SetCurrentFolder(mp.GetRootFolder())
B = bin_(mp, "0533 build")
T = Timeline(p, mp, "0533 Edit", source="Timeline 1")
tl, t0 = T.tl, T.t0
M = lambda path: media(mp, os.path.abspath(path), B)
nframes = lambda it: int(float(it.GetClipProperty("Frames") or 10 ** 6))
END, OUTRO_AT, OUTRO_N = 903, 879, 167
tl.SetTrackName("video", 1, "Footage")

ti = T.track("video", "Cut FX")
for cut in (276, 506, 752):
    T.put(M(os.path.join(RN, "zc", f"zc_{cut:04d}_v2.mov")), 0, 11, ti, cut - 5)

sys.path.insert(0, HERE)
import make_broll as MB
tba, tbb = T.track("video", "B-roll A"), T.track("video", "B-roll B")
for c in MB.clips:
    T.put(M(os.path.join(REEL, "broll", f"{c[0]}_v{MB.VER}.mov")), 0, c[4] - c[3], tba if c[7] == "BA" else tbb, c[3])
T.track("video", "Grade (Adjustment Clip here)")

G = json.load(open(os.path.join(HERE, "gfx_plan.json"), encoding="utf-8"))
tp = T.track("video", "Pop-ups"); pop = M(os.path.join(RN, POP))
for a, b in [(0, 180), (280, 380), (380, 508), (508, 635), (635, 752), (752, 806), (806, END)]:   # split at quiet frames
    T.put(pop, a, min(b, nframes(pop)) - a, tp, a)
tc = T.track("video", "Captions"); cap = M(os.path.join(RN, CAP))
for a, b, txt in G["cues"]:
    fa, fb = round(a * 30), round(b * 30)
    T.put(cap, fa, fb - fa, tc, fa)
T.put(M(os.path.join(RN, "logo_only_shadow_903f.mov")), 0, END, T.track("video", "Logo"), 0)
T.put(M(os.path.join(RN, "outro_fadein_v1.mov")), 0, OUTRO_N, T.track("video", "Outro"), OUTRO_AT)
ts = T.track("video", "Safe zone")
T.put(M(os.path.abspath("assets/reels_safe_zone_1080x1920.png")), 0, 150, ts, 0)
tl.SetTrackEnable("video", ts, False)

# --- SFX beds (each in its own call; never linked to the voice)
for name, f in [("SFX transitions", f"r0533_sfx_transitions_v{SFXV}.wav"), ("SFX graphics", f"r0533_sfx_graphics_v{SFXV}.wav")]:
    ta = T.track("audio", name)
    item = M(os.path.join(REEL, "audio", f))
    T.put(item, 0, min(nframes(item), OUTRO_AT + OUTRO_N), ta, 0, mtype=2)

mp.SetCurrentFolder(mp.GetRootFolder())
T.dump()
r.GetProjectManager().SaveProject()
