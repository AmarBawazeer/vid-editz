import subprocess, sys, numpy as np
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-ac", "1", "-ar", "8000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32); n = len(x) // 8000
db = [10 * np.log10(np.mean(x[i * 8000:(i + 1) * 8000] ** 2) + 1e-12) for i in range(n)]
for i in range(0, n, 10):
    print(f"{i:4d}s", " ".join(f"{v:5.1f}" for v in db[i:i + 10]))
