"""Reel 0562 SFX -> two gain-baked 48 kHz stereo WAV beds (Resolve 21.0 can't set clip volume via the API):
  audio/r0562_sfx_transitions_vN.wav  zoom-throughs, B-roll entries, outro
  audio/r0562_sfx_graphics_vN.wav     pop-up reveals, low cinematic impacts on the key lines
Each effect's loudest point lands on `hit` (seconds); `pk` = its peak level in dBFS (voice sits at -14 LUFS).
Every whoosh is the toneless synthesized air whoosh (scripts/air_whoosh.py). Run from the repo root."""
import subprocess, numpy as np, os
SR = 48000; R = 'videos/0562'; S = 'assets/stock/sfx/'; VER = 3
LEN = (1362 + 167) / 30                                # = timeline end (outro 1388 + 167)


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", S + f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2)


TRANS = [  # file, hit s, peak dBFS, why
    ("air-whoosh_short.wav", 21 / 30, -31, "crash zoom 21"),
    ("air-whoosh_short.wav", 57 / 30, -31, "crash zoom 57"),
    ("air-whoosh_short.wav", 169 / 30, -29, "crash zoom 169"),
    ("air-whoosh_short.wav", 296 / 30, -29, "crash zoom 296"),
    ("air-whoosh_short.wav", 497 / 30, -29, "crash zoom 497"),
    ("air-whoosh_short.wav", 692 / 30, -29, "crash zoom 692"),
    ("air-whoosh_short.wav", 851 / 30, -29, "crash zoom 851"),
    ("air-whoosh_short.wav", 1094 / 30, -29, "crash zoom 1094"),
    ("air-whoosh_short.wav", 1147 / 30, -29, "crash zoom 1147"),
    ("air-whoosh_short.wav", 318 / 30, -32, "gym B-roll lands"),
    ("air-whoosh_short.wav", 614 / 30, -33, "wake-up B-roll lands"),
    ("air-whoosh_short.wav", 896 / 30, -33, "crowd B-roll lands"),
    ("air-whoosh_short.wav", 950 / 30, -33, "study B-roll lands"),
    ("air-whoosh_short.wav", 1204 / 30, -32, "path B-roll lands"),
    ("air-whoosh_long.wav", 1372 / 30, -28, "Felix outro fades in"),
]
IMP = "cinematic-impact_mixkit-2896.mp3"; W = "air-whoosh_short.wav"
# user, 2026-11-15: "there are too many explosion sound effects" -> NO impact hits at all ("keep it subtle");
# every other key line gets the soft air whoosh instead.
GFX = [
    (W, 5 / 30, -35, "hook: AAM? behind him"),
    (W, 33 / 30, -36, "KHAAS behind him"),
    (W, 72 / 30, -37, "P2 I'm tired today"),
    (W, 96 / 30, -37, "P2 I'll do it tomorrow"),
    (W, 130 / 30, -35, "P2 strike-through"),
    (W, 181 / 30, -35, "GOALS behind him"),
    (W, 234 / 30, -37, "P3 if you keep feeling"),
    (W, 259 / 30, -35, "P3 sorry for yourself"),
    (W, 330 / 30, -37, "P4 A set of ten"),
    (W, 375 / 30, -36, "P4 Nothing left?"),
    (W, 427 / 30, -35, "P5 2-3 more"),
    (W, 442 / 30, -37, "P5 dumbbell"),
    (W, 509 / 30, -37, "P6 Life is the same"),
    (W, 551 / 30, -35, "P6 tired? Work more."),
    (W, 608 / 30, -37, "P7 No sleep?"),
    (W, 650 / 30, -35, "P7 Get up. Work."),
    (W, 703 / 30, -37, "P8 clock + Average people"),
    (W, 734 / 30, -37, "P8 bar 8 hrs"),
    (W, 801 / 30, -35, "P8 12-15 hours"),
    (W, 804 / 30, -35, "P8 bar 12-15 hrs"),
    (W, 863 / 30, -37, "P9 That's how results come"),
    (W, 900 / 30, -37, "P9 Or stay average"),
    (W, 964 / 30, -37, "P10 Studying?"),
    (W, 989 / 30, -36, "P10 Same formula"),
    (W, 1038 / 30, -37, "P11 Until you become"),
    (W, 1105 / 30, -37, "P12 being tired is"),
    (W, 1118 / 30, -35, "P12 not allowed (hero)"),
    (W, 1172 / 30, -37, "P13 Success is"),
    (W, 1181 / 30, -35, "P13 no joke"),
    (W, 1220 / 30, -37, "P14 Choose the right path"),
    (W, 1254 / 30, -37, "P14 Then walk it"),
    (W, 1304 / 30, -37, "P15 This takes you to"),
    (W, 1325 / 30, -35, "P15 your destination"),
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
bake(TRANS, f'{R}/audio/r0562_sfx_transitions_v{VER}.wav')
bake(GFX, f'{R}/audio/r0562_sfx_graphics_v{VER}.wav')
