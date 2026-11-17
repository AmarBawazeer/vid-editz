"""Reel 0554 "himmat nahi haarna": build the editable timeline "0554 Edit" in the Resolve project 0554.
Timeline 1 (the zero-pause base cut from build_cut.py, 15 pieces) stays untouched.
"0554 Edit" starts life as an imported .drt that holds ONE blank Adjustment Clip of the reel's length
(scripts/adjustment_clip_drt.py: the API cannot create one), so the user gets a real, editable grade clip. The look
(a light CDL, see LOOK) sits ONLY on that Adjustment Clip: no source clip, Camera clip or B-roll is colour-corrected.
Tracks (bottom -> top): Footage (plain pieces + voice) · Camera (face-following crop, slow pushes, hard punch changes, crash
zooms; make_camera.py) · B-roll A · Face circle (his live face while a B-roll covers the frame) · Behind text (3D hook words) ·
Cutout (the presenter cut out of the Camera clip, so the word sits behind him) · GRADE (Adjustment Clip) · Bottom vignette ·
Film grain (Overlay) · Pop-ups · Logo · Outro · Safe zone (off).
Audio: A1 voice (cleaned, -14 LUFS, inside the footage clip) · SFX transitions · SFX graphics. No music, no captions track.
Run with system python from the repo root: python -X utf8 videos/0554/work/build_0554.py"""
import json, os, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); REEL = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
from resolve_api import connect, bin_, media, timelines, Timeline
import adjustment_clip_drt as ADJ

r, p, mp = connect("0554")
RN = os.path.join(REEL, "renders")
POP, BEHIND, CUTV, SFXV, CAMV, CIRV = "popups_v2.mov", "behind_v3.mov", 1, 1, 1, 1
PLAN = json.load(open(os.path.join(HERE, "plan.json"))); PIECES = PLAN["pieces"]
END, OUTRO_AT, OUTRO_N = PLAN["end"], 1388, 167
NAME = "0554 Edit"
UNDER = ["Footage", "Camera", "B-roll A", "Face circle", "Behind text", "Cutout"]      # footage-type layers, under the grade
GRADE = "GRADE (Adjustment Clip: edit me)"
LOOK = {"NodeIndex": "1", "Slope": "1.03 1.005 0.975", "Offset": "-0.022 -0.020 -0.014", "Power": "1.08 1.08 1.08", "Saturation": "1.07"}

mp.SetCurrentFolder(mp.GetRootFolder())
if NAME not in timelines(p):
    drt = ADJ.make(END, os.path.join(tempfile.gettempdir(), NAME + ".drt"))
    tl = mp.ImportTimelineFromFile(drt, {"importSourceClips": False})
    tl.SetName(NAME); p.SetCurrentTimeline(tl)
    for _ in UNDER:
        tl.AddTrack("video", {"index": 1})             # inserts below: the Adjustment Clip moves up
    for i, n in enumerate(UNDER):
        tl.SetTrackName("video", i + 1, n)
    tl.SetTrackName("video", len(UNDER) + 1, GRADE)
    tl.SetTrackName("audio", 1, "Voice")
B = bin_(mp, "0554 build")
T = Timeline(p, mp, NAME)
tl, t0 = T.tl, T.t0
M = lambda path, b=B: media(mp, os.path.abspath(path), b)
nframes = lambda it: int(float(it.GetClipProperty("Frames") or 10 ** 6))

# --- Footage + voice (V1 + A1 together, one clip per kept piece), then the Camera clips over them
tf = T.track("video", "Footage"); T.track("audio", "Voice")
src = M(os.path.join(HERE, "IMG_0554_cfr30_v1.mov"), bin_(mp, "0554 footage"))
for q in PIECES:
    mp.AppendToTimeline([{"mediaPoolItem": src, "startFrame": q["src_in"], "endFrame": q["src_out"], "trackIndex": tf, "recordFrame": t0 + q["rec"]}])
ti = T.track("video", "Camera")
for q in PIECES:
    T.put(M(os.path.join(RN, "cam", f"cam_{q['name']}_v{CAMV}.mov")), 0, q["src_out"] - q["src_in"], ti, q["rec"])

sys.path.insert(0, HERE)
import make_broll as MB
tba, tfc = T.track("video", "B-roll A"), T.track("video", "Face circle")
for c in MB.clips:
    T.put(M(os.path.join(REEL, "broll", f"{c[0]}_v{MB.VER}.mov")), 0, c[4] - c[3], tba, c[3])
    T.put(M(os.path.join(RN, f"circle_{c[0]}_v{CIRV}.mov")), 0, c[4] - c[3] - 6, tfc, c[3] + 3)

G = json.load(open(os.path.join(HERE, "gfx_plan.json"), encoding="utf-8"))["behind"]
tb, tc = T.track("video", "Behind text"), T.track("video", "Cutout")
beh = M(os.path.join(RN, BEHIND))
for key, (a, b) in G.items():
    T.put(beh, a, b - a, tb, a)
    T.put(M(os.path.join(RN, f"cutout_{key}_v{CUTV}.mov")), 0, b - a, tc, a)

# --- the grade: ONLY on the Adjustment Clip
names = {tl.GetTrackName("video", i): i for i in range(1, tl.GetTrackCount("video") + 1)}
adj = tl.GetItemListInTrack("video", names[GRADE]) or []
print("adjustment clip:", [(x.GetName(), x.GetStart() - t0, x.GetEnd() - t0) for x in adj], "CDL set:", [x.SetCDL(LOOK) for x in adj])

T.put(M(os.path.join(RN, "bottom_vignette_1407f_v2.mov")), 0, END, T.track("video", "Bottom vignette"), 0)
tg = T.track("video", "Film grain"); grain = M(os.path.join(RN, "cine_grain_120f_v1.mov"))
for a in range(0, END, 120):
    T.put(grain, 0, min(120, END - a), tg, a)
for it in tl.GetItemListInTrack("video", tg):
    it.SetProperty("CompositeMode", 6); it.SetProperty("Opacity", 55.0)        # 6 = Overlay: mid-grey is neutral

tp = T.track("video", "Pop-ups"); pop = M(os.path.join(RN, POP))
SPLIT = [0, 78, 152, 204, 318, 390, 455, 546, 660, 755, 860, 962, 1010, 1112, 1222, 1296, END]      # quiet frames between pop-ups
for a, b in zip(SPLIT, SPLIT[1:]):
    T.put(pop, a, min(b, nframes(pop)) - a, tp, a)
T.put(M(os.path.join(RN, "logo_only_shadow_1407f.mov")), 0, END, T.track("video", "Logo"), 0)
T.put(M(os.path.join(RN, "outro_fadein_v1.mov")), 0, OUTRO_N, T.track("video", "Outro"), OUTRO_AT)
ts = T.track("video", "Safe zone")
T.put(M(os.path.abspath("assets/reels_safe_zone_1080x1920.png")), 0, 150, ts, 0)
tl.SetTrackEnable("video", ts, False)

# --- SFX beds (each in its own call; never linked to the voice)
for name, f in [("SFX transitions", f"r0554_sfx_transitions_v{SFXV}.wav"), ("SFX graphics", f"r0554_sfx_graphics_v{SFXV}.wav")]:
    ta = T.track("audio", name)
    item = M(os.path.join(REEL, "audio", f))
    T.put(item, 0, min(nframes(item), OUTRO_AT + OUTRO_N), ta, 0, mtype=2)

mp.SetCurrentFolder(mp.GetRootFolder())
T.dump()
r.GetProjectManager().SaveProject()
