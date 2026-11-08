"""Bake music + SFX gain copies for Reel 07 (negative). Resolve 21.0 can't set clip volume via the API.
Each SFX row: name, source file, source in (s), duration (s), target peak dBFS.  Placement lives in build_plan.json."""
import json, subprocess, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SFX = ROOT / "assets/stock/sfx"
OUT = ROOT / "videos/negative/audio"
OUT.mkdir(exist_ok=True)

def peak(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.search(r"max_volume: ([-\d.]+)", r.stderr).group(1))

def lufs(args, af=""):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", (af + "," if af else "") + "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s+([-\d.]+) LUFS", r.stderr)[-1])

sfx = [
    ("n07_whoosh", "tunnel-reverb-whoosh_mixkit-2608.mp3", 0.20, 1.00, -14),
    ("n07_powerdown", "device-fail_mixkit-332.mp3", 1.60, 1.40, -15),
    ("n07_slam", "impact_mixkit-1143.mp3", 0.35, 1.20, -12),
    ("n07_crack", "glass-break-thud_mixkit-2826.mp3", 0.90, 2.00, -12),
    ("n07_drop", "impact_mixkit-1143.mp3", 0.35, 1.20, -16),
    ("n07_sweep", "magical-light-sweep_mixkit-870.mp3", 0.00, 1.00, -16),
    ("n07_sparkle", "sparkle-poof-hit_mixkit-2584.mp3", 1.60, 1.50, -14),
    ("n07_bubble", "water-bubble_mixkit-759.mp3", 0.00, 0.70, -16),
    ("n07_harp", "harp-sweep_mixkit-3062.mp3", 0.00, 2.20, -13),
    ("n07_outro_whoosh", "whoosh_mixkit-1490.mp3", 0.30, 1.20, -14),
]
for name, f, ss, dur, tgt in sfx:
    src = ["-ss", str(ss), "-t", str(dur), "-i", str(SFX / f)]
    g = tgt - peak(src)
    fo = min(0.4, dur / 3)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-af",
                    f"volume={g:.2f}dB,afade=t=in:d=0.01,afade=t=out:st={dur - fo:.3f}:d={fo:.3f}",
                    "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(OUT / f"{name}.wav")], check=True)
    print(f"{name}: gain {g:+.1f} dB")

# music: Complicated (Mixkit 281) from 2.64 s so its silent gap sits after "angry for?" and the drop hits "If at all" (9.56 s)
VOICE = lufs(["-i", str(ROOT / "videos/negative/renders/ref_compound.mp4"), "-vn"])
MUS = ROOT / "assets/stock/music/complicated_mixkit-281.mp3"
SS, DUR, OUTRO = 2.64, 820 / 30, 22.5
m = lufs(["-ss", str(SS), "-t", str(OUTRO), "-i", str(MUS)])
g = (VOICE - 15) - m
lift = 8  # no voice under the Felix outro, so the bed comes up
af = (f"volume={g:.2f}dB,volume='if(gte(t,{OUTRO - 0.3}),{10 ** (lift / 20):.3f},1)':eval=frame,"
      f"afade=t=in:d=0.15,afade=t=out:st={DUR - 1.2:.3f}:d=1.2")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(SS), "-t", f"{DUR:.4f}", "-i", str(MUS), "-af", af,
                "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(OUT / "n07_music.wav")], check=True)
print(f"voice {VOICE} LUFS, music segment {m} LUFS -> gain {g:+.1f} dB (outro +{lift} dB)")
