"""Reel 16 (school, "what school never teaches"): B-roll with baked-in transitions (Resolve 21.0 has no AddTransition via the API).
Each clip -> 1080x1920 ProRes 4444 with alpha: 8-frame alpha dissolve + ease-out settle zoom 1.07 -> 1.0.
Clips start 4 frames before / end 4 frames after the cut so each dissolve is centred on the cut (the first clip starts at frame 0).
Back to back: the later clip sits on the track ABOVE and fades in over the earlier one (the lower clip does not fade out there)."""
import subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
ROOT = R.parents[1]
OUT = R / "broll_fx"
OUT.mkdir(exist_ok=True)
D = 8  # dissolve length in frames
B = R / "broll"
VIRAL = ROOT / "assets/stock/video/viral_school_dqTTojTija8.mp4"
PRE = {
    # Prince Ea is 2560x1080 (2.37:1): take a 9:16 window centred on him (x ~ 52 % of the frame)
    "bx_hook_princeea_v1": "crop=ih*9/16:ih:iw*0.52-ih*9/32:0,",
}

# name, source, src start (s), record in/out (timeline frames @30), fade in, fade out, track
clips = [
    ("bx_hook_princeea_v1", VIRAL, 8.30, 0, 45, False, True, "V2"),                     # 30M-view "I sued the school system": in court with the goldfish bowl
    ("bx_parenting_v1", B / "pexels_9346238.mp4", 1.00, 166, 230, True, True, "V2"),     # na koi aisi jagah: father and daughter on a tablet
    ("bx_copydad_v1", B / "pexels_9115988.mp4", 0.30, 328, 425, True, True, "V2"),       # jo ghar mein dekhte: boy copying his dad's gestures
    ("bx_marching_v1", B / "pexels_27857910.mp4", 6.00, 507, 579, True, True, "V2"),     # same routine: uniformed schoolboys marching in line
    ("bx_headset_v1", B / "pexels_8865594.mp4", 2.00, 700, 743, True, True, "V2"),       # sirf naukri: office worker on a headset
    ("bx_rupees_v1", B / "pexels_4836776.mp4", 13.00, 928, 1031, True, False, "V2"),     # lakhon rupaye: a tower of rupee notes
    ("bx_skill_v1", B / "pexels_38980922.mp4", 4.00, 1031, 1121, True, True, "V3"),      # skill sikhana: boy hammering nails into wood
    ("bx_sadboy_v1", B / "pexels_31943335.mp4", 2.00, 1574, 1621, True, False, "V2"),    # demotivate: a boy staring, downcast
    ("bx_home_v1", B / "pexels_9096883.mp4", 1.00, 1621, 1681, True, True, "V3"),        # apna ghar sudharna: father and son reading together
]
if __name__ == "__main__":
    import sys
    for name, src, ss, rin, rout, fin, fout, _ in [c for c in clips if len(sys.argv) < 2 or c[0] in sys.argv[1:]]:
        head = D // 2 if rin > 0 else 0
        n = (rout - rin) + head + D // 2
        z = f"1+0.07*pow(1-on/{n},2)"
        vf = (f"fps=30,{PRE.get(name, '')}crop='min(iw,ih*9/16)':'min(ih,iw*16/9)',scale=2160:3840,setsar=1,"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuva444p10le")
        if fin:
            vf += f",fade=t=in:s=0:n={D}:alpha=1"
        if fout:
            vf += f",fade=t=out:s={n - D}:n={D}:alpha=1"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss - head / 30:.4f}", "-i", str(src), "-vf", vf, "-frames:v", str(n), "-an",
                        "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(OUT / f"{name}.mov")], check=True)
        print(name, n, "frames, record", rin - head)
