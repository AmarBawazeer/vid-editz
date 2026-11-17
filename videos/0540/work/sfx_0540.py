"""Reel 0540 SFX -> two gain-baked 48 kHz stereo WAV beds (Resolve 21.0 can't set clip volume via the API):
  audio/r0540_sfx_transitions_v1.wav  zoom-throughs, B-roll entries, outro
  audio/r0540_sfx_graphics_v1.wav     pop-up reveals, low cinematic impacts on the key lines
Each effect's loudest point lands on `hit` (seconds); `pk` = its peak level in dBFS (voice sits at -14 LUFS).
Every whoosh is the toneless synthesized air whoosh (scripts/air_whoosh.py). Run from the repo root."""
import subprocess, numpy as np, os
SR = 48000; R = 'videos/0540'; S = 'assets/stock/sfx/'; VER = 2
LEN = (1282 + 167) / 30                                # = timeline end (outro 1282 + 167)


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S + f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


TRANS = [  # file, hit s, peak dBFS, why
    ("air-whoosh_short.wav", 213 / 30, -29, "crash zoom 213 (English line -> the question)"),
    ("air-whoosh_short.wav", 236 / 30, -33, "sales pitch B-roll lands"),
    ("air-whoosh_short.wav", 433 / 30, -32, "targets graph B-roll lands"),
    ("air-whoosh_short.wav", 498 / 30, -33, "worried man B-roll lands"),
    ("air-whoosh_short.wav", 712 / 30, -32, "management B-roll lands"),
    ("air-whoosh_short.wav", 790 / 30, -29, "crash zoom 790"),
    ("air-whoosh_short.wav", 854 / 30, -33, "handshake B-roll lands"),
    ("air-whoosh_short.wav", 979 / 30, -29, "crash zoom 979"),
    ("air-whoosh_short.wav", 1098 / 30, -32, "salary B-roll lands"),
    ("air-whoosh_short.wav", 1183 / 30, -33, "accounts B-roll lands"),
    ("air-whoosh_long.wav", 1292 / 30, -28, "Felix outro fades in"),
]
GFX = [
    ("cinematic-impact_mixkit-2896.mp3", 0.50, -26, "hook: SALES behind him"),
    ("air-whoosh_short.wav", 1.90, -37, "P1 isn't a good manager"),
    ("air-whoosh_short.wav", 4.86, -37, "P2 A good sales manager"),
    ("air-whoosh_short.wav", 5.80, -37, "P2 isn't a good owner"),
    ("air-whoosh_short.wav", 7.93, -37, "P3 Offered a sales job"),
    ("cinematic-impact_mixkit-2896.mp3", 9.13, -29, "P3 how many say no?"),
    ("air-whoosh_short.wav", 11.98, -37, "P4 Patience"),
    ("air-whoosh_short.wav", 13.18, -37, "P4 Accountability"),
    ("cinematic-impact_mixkit-2896.mp3", 14.53, -28, "P4 Targets"),
    ("air-whoosh_short.wav", 16.08, -37, "P5 The first few years"),
    ("cinematic-impact_mixkit-2896.mp3", 17.38, -29, "P5 feel like failure"),
    ("air-whoosh_short.wav", 18.98, -37, "P6 Full effort"),
    ("air-whoosh_short.wav", 20.08, -37, "P6 Target still missed"),
    ("air-whoosh_short.wav", 22.33, -37, "P7 Still, you show up"),
    ("air-whoosh_short.wav", 23.68, -37, "P7 and face management"),
    ("air-whoosh_short.wav", 26.78, -37, "P8 Get through all this"),
    ("air-whoosh_short.wav", 28.68, -37, "P8 and sales come easy"),
    ("cinematic-impact_mixkit-2896.mp3", 31.26, -27, "P9 Overshoot"),
    ("air-whoosh_short.wav", 33.03, -37, "P10 To avoid all this"),
    ("air-whoosh_short.wav", 34.68, -37, "P10 most pick other jobs"),
    ("air-whoosh_short.wav", 36.73, -37, "P11 But the bigger money?"),
    ("cinematic-impact_mixkit-2896.mp3", 37.88, -28, "P11 Sales earns it"),
    ("cinematic-impact_mixkit-2896.mp3", 41.76, -26, "close: giant 36"),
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
bake(TRANS, f'{R}/audio/r0540_sfx_transitions_v{VER}.wav')
bake(GFX, f'{R}/audio/r0540_sfx_graphics_v{VER}.wav')
