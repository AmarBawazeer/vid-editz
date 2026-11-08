"""Synthesize toneless 'air' whooshes from filtered noise (no stock whoosh: they whistle; user 2026-11-08).
A noise burst whose low-pass cutoff swells lo -> hi -> lo with a smooth envelope; 3-pole so there's no resonance.
python -X utf8 scripts/air_whoosh.py  -> assets/stock/sfx/air-whoosh_short.wav (0.7 s) / air-whoosh_long.wav (1.4 s)"""
import subprocess, numpy as np
SR = 48000
rng = np.random.default_rng(7)


def whoosh(dur, peak_at, lo=250, hi=1300):
    n = int(dur * SR); t = np.arange(n) / SR
    u = np.where(t < peak_at, t / peak_at, 1 - (t - peak_at) / (dur - peak_at))      # 0 -> 1 -> 0
    env = np.sin(np.clip(u, 0, 1) * np.pi / 2) ** 2.2
    cut = lo + (hi - lo) * env
    out = np.zeros((n, 2), np.float32)
    for ch in range(2):                                   # decorrelated stereo
        x = rng.standard_normal(n)
        b = np.cumsum(x); b -= np.convolve(b, np.ones(2400) / 2400, "same"); x = x * .6 + b / np.abs(b).max() * .4   # pinker
        a = np.exp(-2 * np.pi * cut / SR); y1 = y2 = y3 = 0.0; y = np.empty(n)
        for i in range(n):                                # three cascaded one-pole low-passes (no resonance, no tone)
            y1 = (1 - a[i]) * x[i] + a[i] * y1; y2 = (1 - a[i]) * y1 + a[i] * y2; y3 = (1 - a[i]) * y2 + a[i] * y3; y[i] = y3
        y = y - np.convolve(y, np.ones(480) / 480, "same")   # remove rumble below ~100 Hz
        out[:, ch] = y * env
    return out / np.abs(out).max() * 0.9


for name, d, pk in [("short", 0.7, 0.32), ("long", 1.4, 0.75)]:
    w = whoosh(d, pk)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le",
                          f"assets/stock/sfx/air-whoosh_{name}.wav"], stdin=subprocess.PIPE)
    p.stdin.write(w.astype(np.float32).tobytes()); p.stdin.close(); p.wait()
    print("wrote", name, d)
