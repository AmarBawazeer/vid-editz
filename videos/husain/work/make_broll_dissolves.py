"""Reel 15 (husain, generosity): B-roll with baked-in transitions (Resolve 21.0 has no AddTransition via the API).
Each clip -> 1080x1920 ProRes 4444 with alpha: 8-frame alpha dissolve + ease-out settle zoom 1.07 -> 1.0.
Clips start 4 frames before / end 4 frames after the cut so each dissolve is centred on the cut (the first clip starts at frame 0).
B-roll = ONLY the user's Husain Mansuri scooter video (husainbroll.mp4) + the viral hook (his 148M-view toy-car Short).
Back to back: the later clip sits on the track ABOVE and fades in over the earlier one."""
import subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
ROOT = R.parents[1]
OUT = R / "broll_fx"
OUT.mkdir(exist_ok=True)
D = 8  # dissolve length in frames
SCOOTER = R / "husainbroll.mp4"
VIRAL = ROOT / "assets/stock/video/viral_husain_toycar_mX_njzl0CRQ.mp4"
PRE = {
    # hand-on-heart shot: a billboard slogan sits in the top strip; crop it off (keeps 9:16)
    "bx_heart_v1": "crop=iw*0.86:ih*0.86:iw*0.07:ih*0.14,",
}
# the scooter video is overcast (YAVG ~115) next to the bright office (~143) and the viral Short (~140): light gamma lift
LIFT = {SCOOTER: "eq=gamma=1.15,"}

# name, source, src start (s), record in/out (timeline frames @30), fade in, fade out, track
clips = [
    ("bx_hook_joy_v2", VIRAL, 57.90, 0, 45, False, False, "V2"),     # 148M Short: baby laughing with the toy car (hook payoff first; the Short crossfades from white until 57.87)
    ("bx_hook_face_v1", VIRAL, 50.55, 45, 93, True, True, "V3"),     # Husain cups the baby's face
    ("bx_reveal_v2", SCOOTER, 63.20, 93, 153, False, False, "V2"),   # dil se madad: scooter just unveiled (source dips to black 62.6-63.0); no fade-in: the hook clip above dissolves over it
    ("bx_hug_v1", SCOOTER, 76.60, 153, 214, True, True, "V3"),       # dil ko chhu jaate: the hug
    ("bx_cycle_v1", SCOOTER, 8.50, 255, 312, True, True, "V2"),      # sabki apni zimmedariyan: rider pedalling with his delivery bag
    ("bx_husain_v1", SCOOTER, 84.00, 440, 528, True, True, "V2"),    # na main Hussain Mansuri ban sakta: Husain, hand on his shoulder
    ("bx_tears_v1", SCOOTER, 80.00, 810, 873, True, False, "V2"),    # hum sab ko kuch aisa: tears, Husain's hand on his face
    ("bx_heart_v1", SCOOTER, 125.00, 873, 930, True, True, "V3"),    # dil ko chhu sake: hand on heart
]
if __name__ == "__main__":
    import sys
    for name, src, ss, rin, rout, fin, fout, _ in [c for c in clips if len(sys.argv) < 2 or c[0] in sys.argv[1:]]:
        head = D // 2 if rin > 0 else 0
        n = (rout - rin) + head + D // 2
        z = f"1+0.07*pow(1-on/{n},2)"
        vf = (f"fps=30,{LIFT.get(src, '')}{PRE.get(name, '')}crop='min(iw,ih*9/16)':'min(ih,iw*16/9)',scale=2160:3840,setsar=1,"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuva444p10le")
        if fin:
            vf += f",fade=t=in:s=0:n={D}:alpha=1"
        if fout:
            vf += f",fade=t=out:s={n - D}:n={D}:alpha=1"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss - head / 30:.4f}", "-i", str(src), "-vf", vf, "-frames:v", str(n), "-an",
                        "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(OUT / f"{name}.mov")], check=True)
        print(name, n, "frames, record", rin - head)
