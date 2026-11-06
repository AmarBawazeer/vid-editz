"""Usage: envelope.py <in16k.wav> <out_env.npy> [threshold_dB]
Saves a 10 ms RMS envelope (dB) and lists pauses >= 0.25 s below the threshold.
Pick the threshold from the printed percentiles (room noise differs per shoot)."""
import numpy as np, wave, sys
w = wave.open(sys.argv[1]); n = w.getnframes()
x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
frames = x[: len(x) // 160 * 160].reshape(-1, 160)
db = 20 * np.log10(np.sqrt((frames ** 2).mean(1)) + 1e-9)
np.save(sys.argv[2], db)
print("frames", len(db), "pct5/25/50/75/95:", np.percentile(db, [5, 25, 50, 75, 95]).round(1))
thr = float(sys.argv[3]) if len(sys.argv) > 3 else -40
q = db < thr; i = 0; out = []
while i < len(q):
    if q[i]:
        j = i
        while j < len(q) and q[j]: j += 1
        if j - i >= 25: out.append((i / 100, j / 100))
        i = j
    else: i += 1
print("pauses >=0.25s below", thr, "dB:", len(out))
for a, b in out: print(f"{a:6.2f}-{b:6.2f} ({b-a:.2f})")
