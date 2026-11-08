"""Reel 08 (genz) Gen Z outro SFX gain copies. Rows: name, outro time (s), source file, source in (s), duration (s), target peak dBFS.
The outro (videos/genz-outro, genz_outro_v1.mov) starts at timeline frame 397."""
import subprocess, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SFX = ROOT / "assets/stock/sfx"
OUT = ROOT / "videos/genz/audio"
OUTRO_START = 397

def peak(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.search(r"max_volume: ([-\d.]+)", r.stderr).group(1))

sfx = [
    ("g08o_logo_pop", 0.36, "long-pop_mixkit-2358.mp3", 0.0, 0.5, -16),
    ("g08o_name_sparkle", 0.72, "sparkle-poof-hit_mixkit-2584.mp3", 1.6, 1.0, -17),
    ("g08o_tap", 2.38, "click_mixkit-1133.mp3", 0.0, 0.3, -14),
    ("g08o_follow_pop", 2.42, "message-pop-alert_mixkit-2354.mp3", 0.0, 0.4, -14),
    ("g08o_hearts", 2.50, "cartoon-bubbles-pop_mixkit-729.mp3", 0.0, 0.8, -19),
    ("g08o_plane", 3.05, "whoosh_mixkit-1489.mp3", 0.0, 1.2, -17),
]
for name, t, f, ss, dur, tgt in sfx:
    src = ["-ss", str(ss), "-t", str(dur), "-i", str(SFX / f)]
    g = tgt - peak(src)
    fo = min(0.4, dur / 3)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-af",
                    f"volume={g:.2f}dB,afade=t=in:d=0.01,afade=t=out:st={dur - fo:.3f}:d={fo:.3f}",
                    "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(OUT / f"{name}.wav")], check=True)
    print(f"{name}: record frame {OUTRO_START + round(t * 30)}, gain {g:+.1f} dB")
