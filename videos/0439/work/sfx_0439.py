"""Reel 0439 SFX -> two gain-baked 48 kHz stereo WAV beds (Resolve 21.0 can't set clip volume via the API):
  audio/r0439_sfx_transitions_v4.wav  zoom-throughs, punch-ins, B-roll entries, coins, outro
  audio/r0439_sfx_graphics_v4.wav     pop-up reveals, list clicks, behind-word whooshes
Each effect's loudest point lands on `hit` (seconds); `pk` = its peak level in dBFS (voice sits at -22.5 LUFS, peaks -2)."""
import subprocess, numpy as np, os
SR = 48000; R = 'videos/0439'; S = 'assets/stock/sfx/'
LEN = 958 / 30                                # = timeline end (outro 791 + 167)


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S + f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


TRANS = [  # file, hit s, peak dBFS, why
    ("air-whoosh_short.wav", 78 / 30, -32, "Chabutra A lands"),
    ("wood-hard-hit_mixkit-2182.mp3", 136 / 30, -27, "lathi swing on 'dande'"),
    ("air-whoosh_short.wav", 311 / 30, -29, "zoom-through 311"),
    ("air-whoosh_short.wav", 375 / 30, -32, "Chabutra B lands"),
    ("air-whoosh_short.wav", 491 / 30, -29, "zoom-through 491"),
    ("air-whoosh_short.wav", 635 / 30, -32, "Chabutra C lands"),
    ("air-whoosh_short.wav", 745 / 30, -33, "punch-in 745"),
    ("air-whoosh_long.wav", 801 / 30, -28, "Felix outro fades in"),
]
GFX = [
    ("air-whoosh_short.wav", 0.65, -37, "P1 your parents?"),
    ("air-whoosh_short.wav", 3.15, -37, "P2 Out all night?"),
    ("air-whoosh_short.wav", 7.30, -37, "P3 Sleep at night"),
    ("air-whoosh_short.wav", 8.86, -37, "P3 Work by day"),
    ("air-whoosh_short.wav", 13.30, -37, "P4 Shamed on the street"),
    ("tick_mixkit-2568.mp3", 16.70, -32, "P5 clock tick"),
    ("cinematic-impact_mixkit-2896.mp3", 17.02, -27, "P5 12 AM"),
    ("air-whoosh_short.wav", 19.32, -37, "P5 will change your life"),
    ("air-whoosh_short.wav", 23.60, -37, "P6 You become"),
    ("air-whoosh_short.wav", 25.90, -37, "P7 wisely."),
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
# user 2026-11-08: no sharp 'sword' swish and no whistly whooshes: every whoosh is the toneless synthesized air whoosh (scripts/air_whoosh.py)
bake(TRANS, f'{R}/audio/r0439_sfx_transitions_v4.wav')
bake(GFX, f'{R}/audio/r0439_sfx_graphics_v4.wav')
