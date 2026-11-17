"""Reel 0569 SFX -> two gain-baked 48 kHz stereo WAV beds (Resolve 21.0 can't set clip volume via the API):
  audio/r0569_sfx_transitions_vN.wav  zoom-throughs, B-roll entries, outro
  audio/r0569_sfx_graphics_vN.wav     pop-up reveals, low cinematic impacts on the key lines
Each effect's loudest point lands on `hit` (seconds); `pk` = its peak level in dBFS (voice sits at -14 LUFS).
Every whoosh is the toneless synthesized air whoosh (scripts/air_whoosh.py). Run from the repo root."""
import subprocess, numpy as np, os
SR = 48000; R = 'videos/0569'; S = 'assets/stock/sfx/'; VER = 2
OUTRO_AT, OUTRO_N = 1512, 167
LEN = (OUTRO_AT + OUTRO_N) / 30                    # = timeline end


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S + f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


TRANS = [  # file, hit s, peak dBFS, why
    *[("air-whoosh_short.wav", c / 30, -30, f"zoom move at cut {c}") for c in (220, 403, 1198, 1276, 1448)],
    *[("air-whoosh_short.wav", (r + 4) / 30, -33, f"B-roll {n} lands") for n, r in (("doctor", 84), ("fees", 315), ("news", 558), ("class", 780), ("plots", 968))],
    ("air-whoosh_long.wav", (OUTRO_AT + 8) / 30, -28, "Felix outro fades in"),
]
W = "air-whoosh_short.wav"
# user, 2026-11-15: no impact / "explosion" hits; only the soft toneless air whoosh, kept subtle.
GFX = [
    (W, 8 / 30, -34, "A depth title Doctors"),
    (W, 231 / 30, -37, "B Never force"),
    (W, 282 / 30, -36, "B fees"),
    (W, 415 / 30, -34, "C depth title Journalists"),
    (W, 678 / 30, -37, "D Teachers"),
    (W, 716 / 30, -36, "D well"),
    (W, 854 / 30, -37, "E Real estate"),
    (W, 942 / 30, -35, "E ventures"),
    (W, 1170 / 30, -37, "F them well"),
    (W, 1250 / 30, -36, "G hurt"),
    (W, 1311 / 30, -35, "H right"),
    (W, 1401 / 30, -35, "I respect"),
    (W, 1458 / 30, -37, "J Many people"),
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
bake(TRANS, f'{R}/audio/r0569_sfx_transitions_v{VER}.wav')
bake(GFX, f'{R}/audio/r0569_sfx_graphics_v{VER}.wav')
