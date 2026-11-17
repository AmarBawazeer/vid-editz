"""Reel 0533 SFX -> two gain-baked 48 kHz stereo WAV beds (Resolve 21.0 can't set clip volume via the API):
  audio/r0533_sfx_transitions_v1.wav  zoom-throughs, B-roll entries, outro
  audio/r0533_sfx_graphics_v1.wav     pop-up reveals, the "draw the line" hit
Each effect's loudest point lands on `hit` (seconds); `pk` = its peak level in dBFS (voice sits at -14 LUFS).
Every whoosh is the toneless synthesized air whoosh (scripts/air_whoosh.py). Run from the repo root."""
import subprocess, numpy as np, os
SR = 48000; R = 'videos/0533'; S = 'assets/stock/sfx/'; VER = 1
LEN = (879 + 167) / 30                                # = timeline end (outro 879 + 167)


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S + f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


TRANS = [  # file, hit s, peak dBFS, why
    ("air-whoosh_short.wav", 74 / 30, -32, "family B-roll lands"),
    ("air-whoosh_short.wav", 276 / 30, -29, "zoom-through 276 (punch-in 1.15)"),
    ("air-whoosh_short.wav", 299 / 30, -33, "worker B-roll lands"),
    ("air-whoosh_short.wav", 402 / 30, -32, "idle B-roll lands"),
    ("air-whoosh_short.wav", 506 / 30, -29, "zoom-through 506"),
    ("air-whoosh_short.wav", 592 / 30, -32, "wallet B-roll lands"),
    ("air-whoosh_short.wav", 626 / 30, -33, "regret B-roll lands"),
    ("air-whoosh_short.wav", 752 / 30, -29, "zoom-through 752 (punch-in 1.18)"),
    ("air-whoosh_long.wav", 889 / 30, -28, "Felix outro fades in"),
]
GFX = [
    ("air-whoosh_short.wav", 0.60, -37, "P1 Secure yourself"),
    ("air-whoosh_short.wav", 15.25, -37, "P3 Your help is wasted"),
    ("air-whoosh_short.wav", 17.65, -37, "P4 Help others"),
    ("air-whoosh_short.wav", 22.10, -37, "P5 too late"),
    ("air-whoosh_short.wav", 23.56, -37, "P5 Then only regret"),
    ("cinematic-impact_mixkit-2896.mp3", 25.56, -27, "P6 Draw the line"),
    ("air-whoosh_short.wav", 27.12, -37, "P7 First, yourself"),
    ("air-whoosh_short.wav", 28.40, -37, "P7 Then others"),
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
bake(TRANS, f'{R}/audio/r0533_sfx_transitions_v{VER}.wav')
bake(GFX, f'{R}/audio/r0533_sfx_graphics_v{VER}.wav')
