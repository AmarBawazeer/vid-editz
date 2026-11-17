"""Reel 0565 SFX -> two gain-baked 48 kHz stereo WAV beds (Resolve 21.0 can't set clip volume via the API):
  audio/r0565_sfx_transitions_vN.wav  zoom-throughs, B-roll entries, outro
  audio/r0565_sfx_graphics_vN.wav     pop-up reveals, low cinematic impacts on the key lines
Each effect's loudest point lands on `hit` (seconds); `pk` = its peak level in dBFS (voice sits at -14 LUFS).
Every whoosh is the toneless synthesized air whoosh (scripts/air_whoosh.py). Run from the repo root."""
import subprocess, numpy as np, os
SR = 48000; R = 'videos/0565'; S = 'assets/stock/sfx/'; VER = 1
LEN = (1447 + 167) / 30                                # = timeline end (outro 1447 + 167)


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S + f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


TRANS = [  # file, hit s, peak dBFS, why
    *[("air-whoosh_short.wav", c / 30, -30, f"zoom move at cut {c}") for c in (117, 248, 271, 308, 355, 435, 466, 508, 711, 787, 1176, 1276, 1315, 1353)],
    ("air-whoosh_short.wav", 140 / 30, -32, "factory B-roll lands"),
    ("air-whoosh_short.wav", 532 / 30, -33, "good-times B-roll lands"),
    ("air-whoosh_short.wav", 612 / 30, -33, "leaving B-roll lands"),
    ("air-whoosh_short.wav", 926 / 30, -32, "Saudi B-roll lands"),
    ("air-whoosh_short.wav", 1042 / 30, -33, "call-back B-roll lands"),
    ("air-whoosh_long.wav", 1457 / 30, -28, "Felix outro fades in"),
]
W = "air-whoosh_short.wav"
# user, 2026-11-15: no impact / "explosion" hits; only the soft toneless air whoosh, kept subtle.
GFX = [
    (W, 8 / 30, -35, "A hook: Every company"),
    (W, 76 / 30, -34, "A the giant 1"),
    (W, 86 / 30, -36, "A hero"),
    (W, 259 / 30, -37, "B Do you have one?"),
    (W, 336 / 30, -35, "B build it"),
    (W, 374 / 30, -37, "C Every company has a"),
    (W, 391 / 30, -35, "C superstar"),
    (W, 477 / 30, -35, "D Never lose that person"),
    (W, 723 / 30, -37, "E Later they offer"),
    (W, 740 / 30, -34, "E the giant 2x"),
    (W, 769 / 30, -36, "E back"),
    (W, 1188 / 30, -36, "F Take care"),
    (W, 1227 / 30, -37, "F & hero employee"),
    (W, 1296 / 30, -37, "G Or be so strong"),
    (W, 1370 / 30, -35, "G hero"),
    (W, 1417 / 30, -37, "G a new hero"),
]


def bake(items, out):
    bed = np.zeros((int(LEN * SR), 2), np.float32)
    for f, hit, pk, why in items:
        x = load(f)
        env = np.abs(x).max(1)
        p = int(np.argmax(np.convolve(env, np.ones(480) / 480, "same")))     # loudest 10 ms
        x = x * (10 ** (pk / 20) / max(env.max(), 1e-6))
        s = int(hit * SR) - p
        a, b = max(0, s), min(len(bed), s + len(x))
        bed[a:b] += x[a - s:b - s]
        print(f"{why:34s} {f:40s} hit {hit:6.2f}s  starts {s / SR:6.2f}s")
    print(out, "peak", round(20 * np.log10(np.abs(bed).max() + 1e-9), 1), "dBFS")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", out], stdin=subprocess.PIPE)
    p.stdin.write(bed.tobytes()); p.stdin.close(); p.wait()


os.makedirs(f'{R}/audio', exist_ok=True)
bake(TRANS, f'{R}/audio/r0565_sfx_transitions_v{VER}.wav')
bake(GFX, f'{R}/audio/r0565_sfx_graphics_v{VER}.wav')
