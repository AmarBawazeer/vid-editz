"""ffmpeg preview of a reel from the same reel.json as build_reel.py (a preview only: the deliverable is the Resolve
timeline). Layers in timeline order: ref footage ("ref", from resolve_ref.py; ungraded) · B-roll · overlays · logo PNG ·
end card · "top" overlays, plus ref audio + music bed + SFX (plan.json), loudnormed to -14 LUFS.
python -X utf8 scripts/preview_reel.py videos/<reel> <out.mp4> [--safe]   (--safe burns in the safe-zone guide)"""
import os, subprocess, sys
from reel import Reel, LOGO_FFMPEG, SAFE_ZONE

reel = Reel(sys.argv[1])
out, safe = os.path.abspath(sys.argv[2]), "--safe" in sys.argv
fps, total = reel.fps, reel.total
T = total / fps

ins, fc, last = [], [], "base"


def inp(*args):
    ins.extend(args)
    return ins.count("-i") - 1


def layer(path, src, frames, rec, alpha=True):
    global last
    k = inp("-i", path)
    lab = f"L{k}"
    fc.append(f"[{k}:v]fps={fps},trim=start_frame={src}:end_frame={src + frames},setpts=PTS-STARTPTS+{rec}/{fps}/TB[{lab}s]")
    fc.append(f"[{last}][{lab}s]overlay=eof_action=pass{':format=auto' if alpha else ''}[{lab}]")
    last = lab


k = inp("-i", reel.path(reel["ref"]))
fc.append(f"[{k}:v]fps={fps},tpad=stop_mode=clone:stop_duration={T},trim=duration={T},setpts=PTS-STARTPTS[base]")
for b in reel.get("broll", []):
    if "file" not in b:                                  # media-pool clips ("clip") exist only in Resolve
        continue
    layer(reel.path(b["file"]), b.get("src", 0), b["frames"], b["record"], alpha=False)
for top in (False, True):
    if top and reel.outro:
        f, alpha = reel.outro_file()
        layer(f, reel.outro.get("src", 2), reel.outro["frames"], reel.end, alpha=alpha)
    for o in reel.get("overlays", []):
        if bool(o.get("top")) != top:
            continue
        for a, b in o.get("ranges") or []:
            layer(reel.path(o["file"]), a, b - a, a)
        if not o.get("ranges"):
            layer(reel.path(o["file"]), o.get("src", 0), o.get("frames") or total - o.get("record", 0), o.get("record", 0))
    if not top and reel.logo():
        w, x, y = LOGO_FFMPEG
        k = inp("-loop", "1", "-i", reel.logo())
        fc.append(f"[{k}:v]scale={w}:-1,format=rgba[lg]")
        fc.append(f"[{last}][lg]overlay={x}:{y}:shortest=1:enable='lt(n,{reel.end})'[lgo]"); last = "lgo"
if safe:
    k = inp("-loop", "1", "-i", SAFE_ZONE)
    fc.append(f"[{last}][{k}:v]overlay=0:0:shortest=1:format=auto[sz]"); last = "sz"

mix = [f"[0:a]apad,atrim=duration={T}[a0]"]
for c in reel.plan():
    k = inp("-i", c["file"])
    ms = round(c["record"] / fps * 1000)
    mix.append(f"[{k}:a]adelay={ms}:all=1[s{k}]")
labels = "[a0]" + "".join(m[m.rindex("["):] for m in mix[1:])
mix.append(f"{labels}amix=inputs={len(mix)}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[a]")

fcf = os.path.join(os.path.dirname(out), "preview_fc.txt")
open(fcf, "w").write(";\n".join(fc + mix))
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-/filter_complex", fcf, "-map", f"[{last}]", "-map", "[a]", "-t", f"{T:.4f}",
                "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(fps),
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out], check=True)
print("wrote", out, f"({T:.2f}s)")
