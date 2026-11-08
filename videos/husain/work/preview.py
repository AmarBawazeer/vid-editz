"""Preview composite (ffmpeg, NOT the deliverable) of Reel 15: compound with the planned punch-ins + B-roll + pop-ups + outro.
Usage: preview.py <popups.mov> <out.mp4> [frames t1,t2,... -> PNG stills instead of a video]"""
import subprocess, sys
from pathlib import Path
from make_broll_dissolves import clips, D

R = Path(__file__).resolve().parents[1]
FPS = 30
# V1 pieces of the compound: (record start, end, zoom). Zoom anchors on the face (x 540, y 540).
PIECES = [(0, 312, 1.0), (312, 440, 1.15), (440, 528, 1.0), (528, 612, 1.15), (612, 711, 1.0), (711, 810, 1.15), (810, 994, 1.0)]
OUTRO_AT = 986

def zoom(z):
    if z == 1.0:
        return ""
    w, h = 1080 / z, 1920 / z
    return f",crop={w:.0f}:{h:.0f}:{540 - 540 / z:.0f}:{540 - 540 / z:.0f},scale=1080:1920"

pop, out = sys.argv[1], sys.argv[2]
ins = ["-i", str(R / "work/compound_v1.mov")]
fc = "".join(f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS{zoom(z)},setsar=1[p{i}];" for i, (a, b, z) in enumerate(PIECES))
fc += "".join(f"[p{i}]" for i in range(len(PIECES))) + f"concat=n={len(PIECES)}:v=1:a=0,tpad=stop=180:color=black,format=yuva444p10le[v0];"
last, k = "v0", 1
for name, _, _, rin, *_ in sorted(clips, key=lambda c: c[7]):  # V2 first, then V3 on top
    ins += ["-i", str(R / f"broll_fx/{name}.mov")]
    start = rin - (D // 2 if rin > 0 else 0)
    fc += f"[{k}:v]setpts=PTS-STARTPTS+{start}/{FPS}/TB[b{k}];[{last}][b{k}]overlay=eof_action=pass:format=auto[v{k}];"
    last, k = f"v{k}", k + 1
ins += ["-i", pop, "-i", str(R / "broll_fx/outro_fadein_v1.mov")]
fc += f"[{last}][{k}:v]overlay=eof_action=pass:format=auto[vp];"
fc += f"[{k + 1}:v]setpts=PTS-STARTPTS+{OUTRO_AT}/{FPS}/TB[e];[vp][e]overlay=eof_action=pass:format=auto,format=yuv420p[vout]"
if len(sys.argv) > 3:
    sel = "+".join(f"eq(n,{round(float(t) * FPS)})" for t in sys.argv[3].split(","))
    fc = fc.replace("format=yuv420p[vout]", f"format=yuv420p,select='{sel}',scale=360:640[vout]")
    cmd = ["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "[vout]", "-fps_mode", "passthrough", out]
else:
    cmd = ["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "[vout]", "-map", "0:a", "-t", "38.5",
           "-c:v", "libx264", "-crf", "20", "-preset", "fast", "-c:a", "aac", out]
subprocess.run(cmd, check=True)
