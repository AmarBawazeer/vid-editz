"""Reel 0534 SFX -> two gain-baked 48 kHz stereo WAV beds (Resolve 21.0 can't set clip volume via the API):
  audio/r0534_sfx_transitions_v1.wav  zoom-throughs, B-roll entries, outro
  audio/r0534_sfx_graphics_v1.wav     pop-up reveals, low cinematic impacts on the key lines
Each effect's loudest point lands on `hit` (seconds); `pk` = its peak level in dBFS (voice sits at -14 LUFS).
Every whoosh is the toneless synthesized air whoosh (scripts/air_whoosh.py). Run from the repo root."""
import subprocess, numpy as np, os
SR = 48000; R = 'videos/0534'; S = 'assets/stock/sfx/'; VER = 1
LEN = (1112 + 167) / 30                                # = timeline end (outro 1112 + 167)


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S + f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


TRANS = [  # file, hit s, peak dBFS, why
    ("air-whoosh_short.wav", 70 / 30, -32, "boss B-roll lands"),
    ("air-whoosh_short.wav", 224 / 30, -29, "crash zoom 224 (into punch-in B)"),
    ("air-whoosh_short.wav", 300 / 30, -30, "crash zoom 300"),
    ("air-whoosh_short.wav", 326 / 30, -33, "interview B-roll lands"),
    ("air-whoosh_short.wav", 439 / 30, -29, "crash zoom 439 (into punch-in D)"),
    ("air-whoosh_short.wav", 508 / 30, -33, "grinder B-roll lands"),
    ("air-whoosh_short.wav", 570 / 30, -29, "crash zoom 570"),
    ("air-whoosh_short.wav", 652 / 30, -32, "bike workshop B-roll lands"),
    ("air-whoosh_short.wav", 738 / 30, -33, "shut outlet B-roll lands"),
    ("air-whoosh_short.wav", 847 / 30, -32, "rupees B-roll lands"),
    ("air-whoosh_short.wav", 1008 / 30, -28, "crash zoom 1008 (final push-in)"),
    ("air-whoosh_long.wav", 1122 / 30, -28, "Felix outro fades in"),
]
GFX = [
    ("cinematic-impact_mixkit-2896.mp3", 0.45, -26, "P1 hook: Not deserving"),
    ("air-whoosh_short.wav", 2.50, -37, "P1 yet in power?"),
    ("cinematic-impact_mixkit-2896.mp3", 4.58, -28, "P1 He turns cruel"),
    ("air-whoosh_short.wav", 7.88, -37, "P2 No empathy"),
    ("air-whoosh_short.wav", 10.66, -37, "P3 Hire on merit"),
    ("air-whoosh_short.wav", 12.50, -37, "P3 Give the rightful"),
    ("air-whoosh_short.wav", 15.13, -37, "P4 Only they feel it"),
    ("air-whoosh_short.wav", 17.00, -37, "P4 who worked for it"),
    ("air-whoosh_short.wav", 19.38, -37, "P5 Business needs a heart"),
    ("air-whoosh_short.wav", 23.63, -37, "P6 Many open"),
    ("cinematic-impact_mixkit-2896.mp3", 24.64, -29, "P6 many shut down"),
    ("air-whoosh_short.wav", 26.40, -37, "P7 Not just profit & loss"),
    ("air-whoosh_short.wav", 28.83, -37, "P8 People's money"),
    ("cinematic-impact_mixkit-2896.mp3", 29.50, -29, "P8 wasted"),
    ("cinematic-impact_mixkit-2896.mp3", 34.04, -26, "P9 Feel the weight"),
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
bake(TRANS, f'{R}/audio/r0534_sfx_transitions_v{VER}.wav')
bake(GFX, f'{R}/audio/r0534_sfx_graphics_v{VER}.wav')
