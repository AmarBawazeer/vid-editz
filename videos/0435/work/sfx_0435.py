"""Reel 0435 SFX -> two gain-baked 48 kHz stereo WAV beds (Resolve 21.0 can't set clip volume via the API):
  audio/r0435_sfx_transitions_v2.wav  zoom-throughs, punch-ins, B-roll entries, coins, outro
  audio/r0435_sfx_graphics_v2.wav     pop-up reveals, list clicks, behind-word whooshes
Each effect's loudest point lands on `hit` (seconds); `pk` = its peak level in dBFS (voice sits at -22.5 LUFS, peaks -2)."""
import subprocess, numpy as np, os
SR = 48000; R = 'videos/0435'; S = 'assets/stock/sfx/'
LEN = 1597 / 30                               # = timeline end (outro 1430 + 167)


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S + f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


TRANS = [  # file, hit s, peak dBFS, why
    ("whoosh_mixkit-1491.mp3", 66 / 30, -26, "zoom-through 66"),
    ("whoosh_mixkit-1491.mp3", 484 / 30, -26, "zoom-through 484"),
    ("whoosh_mixkit-1491.mp3", 1075 / 30, -26, "zoom-through 1075"),
    ("whoosh_mixkit-1491.mp3", 1256 / 30, -26, "zoom-through 1256"),
    ("whoosh_mixkit-1489.mp3", 379 / 30, -31, "punch-in 379"),
    ("whoosh_mixkit-1489.mp3", 1004 / 30, -31, "punch-in 1004"),
    ("whoosh_mixkit-1489.mp3", 1378 / 30, -31, "punch-in 1378"),
    ("whoosh_mixkit-1490.mp3", 101 / 30, -28, "B-roll run 1 lands (Charminar)"),
    ("whoosh_mixkit-1490.mp3", 644 / 30, -28, "B-roll run 2 lands (coins)"),
    ("clinking-coins_mixkit-1993.mp3", 652 / 30, -30, "coins on screen"),
    ("whoosh_mixkit-1490.mp3", 1166 / 30, -28, "B-roll run 3 lands (shared meal)"),
    ("whoosh_mixkit-1492.mp3", 1440 / 30, -24, "Felix outro fades in"),
]
GFX = [
    ("whoosh_mixkit-1485.mp3", 0.45, -30, "P1 Far from India"),
    ("whoosh_mixkit-1485.mp3", 2.52, -30, "P1 the heart stays home"),
    ("magical-light-sweep_mixkit-870.mp3", 5.85, -29, "P2 Hyderabad."),
    ("tunnel-reverb-whoosh_mixkit-2608.mp3", 14.70, -27, "behind word LIVE"),
    ("whoosh_mixkit-1485.mp3", 18.72, -30, "P3 Too much money"),
    ("whoosh_mixkit-1485.mp3", 26.48, -30, "P4 The property?"),
    ("whoosh_mixkit-1485.mp3", 28.97, -30, "P5 Look after"),
    ("click_mixkit-1133.mp3", 31.55, -29, "P5 list 1"),
    ("click_mixkit-1133.mp3", 32.50, -29, "P5 list 2"),
    ("click_mixkit-1133.mp3", 33.73, -29, "P5 list 3"),
    ("whoosh_mixkit-1485.mp3", 39.52, -30, "P6 Do you pass it on?"),
    ("tunnel-reverb-whoosh_mixkit-2608.mp3", 42.30, -27, "behind word SPEND"),
    ("whoosh_mixkit-1485.mp3", 46.30, -30, "P7 It only shrinks"),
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
bake(TRANS, f'{R}/audio/r0435_sfx_transitions_v2.wav')
bake(GFX, f'{R}/audio/r0435_sfx_graphics_v2.wav')
