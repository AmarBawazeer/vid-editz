"""Reel 12 v3 (user, 2026-10-23): the earlier B-roll (stock + IMG_4346/4350) was the wrong place. Every B-roll is now real Tranquil
footage (DJI drone screen exports 832x464 + two portrait phone clips) and the user's house render, with only a light touch of grade.
Landscape drone clips: a sharp 2.3x band across the middle (feathered edges) over a blurred, darkened copy of itself.
Portrait clips: full frame. House render: a slow eased pan across the facade ending on the door (portrait crop of the 1600x900 render).
All then get the usual treatment: 1080x1920 ProRes 4444, 8-frame alpha dissolve centred on the cut, settle zoom 1.07 -> 1.0."""
import subprocess
from pathlib import Path

R = Path(__file__).resolve().parents[1]
OUT = R / "broll_fx"
D = 8
LIGHT = "eq=contrast=1.06:saturation=1.10"   # user: "dont color grade it much"
BAND = 1060
LAND = (f"split[a][b];[a]scale=-2:1920,crop=1080:1920,format=gbrpf32le,gblur=sigma=45,format=yuv444p,eq=brightness=-0.07:saturation=0.9[bg];"
        f"[b]scale=-2:{BAND}:flags=lanczos,crop=1080:{BAND},unsharp=5:5:0.6,format=yuva444p,"
        f"geq=lum='p(X,Y)':cb='p(X,Y)':cr='p(X,Y)':a='255*min(1,min(Y,H-1-Y)/36)'[fg];"
        f"[bg][fg]overlay=0:(H-h)/2:format=auto,{LIGHT}")
PORT = f"scale=1080:1920:flags=lanczos,unsharp=5:5:0.5,{LIGHT}"
# name, source, src start (s), record in/out (timeline frames @30), fade in, fade out, track, layout
clips = [
    ("bx3_land_reveal", "IMG_6301.MP4", 1.0, 167, 287, True, True, "B-roll A", "land"),      # jab ye land dekhne gaya / pehli nazar: drone flies in over the land
    ("bx3_roadwork", "IMG_6299.MP4", 0.5, 624, 729, True, False, "B-roll A", "land"),         # venture start kara: mixer + crew laying the road
    ("bx3_site_crew", "WhatsApp Video 2026-10-23 at 8.10.47 PM.mp4", 17.4, 729, 806, True, True, "B-roll B", "port"),  # chalte chalte seekhne ko: crew on the paver grid
    ("bx3_house_render", "broll/tranquil_house_render.png", 0.0, 884, 971, True, False, "B-roll A", "image"),  # jab shape mein aa jayega: the Tranquil house
    ("bx3_farmhouse", "IMG_6300.MP4", 135.4, 971, 1046, True, True, "B-roll B", "land"),       # log plots lekar ghar bana rahe: a built farmhouse on a plot
    ("bx3_road_grid", "IMG_6298.MP4", 17.5, 1106, 1152, True, True, "B-roll A", "land"),       # venture ke development: drone over the paved grid
]
if __name__ == "__main__":
    for name, src, ss, rin, rout, fin, fout, _, kind in clips:
        n = (rout - rin) + D
        z = f"1+0.07*pow(1-on/{n},2)"
        tail = (f"fps=30,scale=2160:3840,setsar=1,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,format=yuva444p10le")
        if fin:
            tail += f",fade=t=in:s=0:n={D}:alpha=1"
        if fout:
            tail += f",fade=t=out:s={n - D}:n={D}:alpha=1"
        if kind == "image":
            # render is 1600x900: scale to 1920 tall (3413 wide), pan the 1080 window from the garden on the left to centre on the door
            dur = n / 30
            pan = f"crop=1080:1920:x='560+1080*(1-pow(1-min(t/{dur:.3f},1),2))':y=0"
            vf = f"scale=-2:1920:flags=lanczos,{pan},{LIGHT},{tail}"
            inp = ["-loop", "1", "-framerate", "30", "-t", f"{dur:.3f}", "-i", str(R / src)]
            cmd = ["ffmpeg", "-v", "error", "-y", *inp, "-vf", vf]
        else:
            body = LAND if kind == "land" else PORT
            inp = ["-ss", f"{ss - 4 / 30:.4f}", "-i", str(R / src)]
            cmd = ["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", f"[0:v]fps=30,{body},{tail}"]
        cmd += ["-frames:v", str(n), "-an", "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", str(OUT / f"{name}.mov")]
        subprocess.run(cmd, check=True)
        print(name, n, "frames, record", rin - D // 2)
