"""Reel 0554 SFX -> two gain-baked 48 kHz stereo WAV beds (Resolve 21.0 can't set clip volume via the API):
  audio/r0554_sfx_transitions_vN.wav  zoom-throughs, B-roll entries, outro
  audio/r0554_sfx_graphics_vN.wav     pop-up reveals, low cinematic impacts on the key lines
Each effect's loudest point lands on `hit` (seconds); `pk` = its peak level in dBFS (voice sits at -14 LUFS).
Every whoosh is the toneless synthesized air whoosh (scripts/air_whoosh.py). Run from the repo root."""
import subprocess, numpy as np, os
SR = 48000; R = 'videos/0554'; S = 'assets/stock/sfx/'; VER = 1
LEN = (1388 + 167) / 30                                # = timeline end (outro 1388 + 167)


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S + f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


TRANS = [  # file, hit s, peak dBFS, why
    ("air-whoosh_short.wav", 66 / 30, -29, "crash zoom 66 (hook -> the gold story)"),
    ("air-whoosh_short.wav", 100 / 30, -32, "gold-melting B-roll lands"),
    ("air-whoosh_short.wav", 334 / 30, -33, "hardship B-roll lands"),
    ("air-whoosh_short.wav", 542 / 30, -29, "crash zoom 542"),
    ("air-whoosh_short.wav", 593 / 30, -32, "work B-roll lands"),
    ("air-whoosh_short.wav", 798 / 30, -33, "dream B-roll lands"),
    ("air-whoosh_short.wav", 939 / 30, -29, "crash zoom 939"),
    ("air-whoosh_short.wav", 963 / 30, -33, "dua B-roll lands"),
    ("air-whoosh_short.wav", 1114 / 30, -29, "crash zoom 1114"),
    ("air-whoosh_short.wav", 1294 / 30, -32, "city B-roll lands"),
    ("air-whoosh_long.wav", 1398 / 30, -28, "Felix outro fades in"),
]
GFX = [
    ("cinematic-impact_mixkit-2896.mp3", 6 / 30, -26, "hook: PARESHAN? behind him"),
    ("air-whoosh_short.wav", 40 / 30, -36, "HIMMAT behind him"),
    ("air-whoosh_short.wav", 98 / 30, -37, "P2 Gold has to burn"),
    ("air-whoosh_short.wav", 116 / 30, -37, "P2 in the fire"),
    ("air-whoosh_short.wav", 161 / 30, -37, "P3 bangle + design"),
    ("air-whoosh_short.wav", 214 / 30, -37, "P4 The more success"),
    ("cinematic-impact_mixkit-2896.mp3", 256 / 30, -28, "TARAQQI behind him"),
    ("air-whoosh_short.wav", 328 / 30, -37, "P5 the more hardship"),
    ("air-whoosh_short.wav", 348 / 30, -37, "P5 you must face"),
    ("air-whoosh_short.wav", 402 / 30, -37, "P6 Small trouble"),
    ("air-whoosh_short.wav", 428 / 30, -37, "P6 small reward"),
    ("air-whoosh_short.wav", 463 / 30, -37, "P7 Big trouble?"),
    ("cinematic-impact_mixkit-2896.mp3", 496 / 30, -28, "P7 Bigger reward"),
    ("air-whoosh_short.wav", 556 / 30, -37, "P8 In hard times"),
    ("air-whoosh_short.wav", 598 / 30, -37, "P8 head down. Just work."),
    ("air-whoosh_short.wav", 672 / 30, -37, "P9 One year or ten"),
    ("cinematic-impact_mixkit-2896.mp3", 716 / 30, -29, "P9 keep working"),
    ("air-whoosh_short.wav", 765 / 30, -37, "P10 Keep the faith"),
    ("air-whoosh_short.wav", 798 / 30, -37, "P10 Keep dreaming"),
    ("air-whoosh_short.wav", 872 / 30, -37, "P11 When hardship comes"),
    ("cinematic-impact_mixkit-2896.mp3", 913 / 30, -27, "P11 it is a blessing"),
    ("air-whoosh_short.wav", 968 / 30, -37, "P12 Allah is making you"),
    ("air-whoosh_short.wav", 982 / 30, -37, "P12 something better"),
    ("air-whoosh_short.wav", 1020 / 30, -37, "P13 so He tests you"),
    ("air-whoosh_short.wav", 1070 / 30, -37, "P13 are you worthy"),
    ("air-whoosh_short.wav", 1172 / 30, -37, "P14 Wait for"),
    ("cinematic-impact_mixkit-2896.mp3", 1188 / 30, -28, "P14 your time"),
    ("air-whoosh_short.wav", 1233 / 30, -37, "P15 Be good to everyone"),
    ("air-whoosh_short.wav", 1274 / 30, -37, "P15 Keep working"),
    ("cinematic-impact_mixkit-2896.mp3", 1344 / 30, -26, "close: Bright."),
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
bake(TRANS, f'{R}/audio/r0554_sfx_transitions_v{VER}.wav')
bake(GFX, f'{R}/audio/r0554_sfx_graphics_v{VER}.wav')
