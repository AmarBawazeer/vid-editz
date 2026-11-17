"""Reel 0565 music bed (user, 2026-11-15: "add a good song from my library"). C418 "Aria Math" from the user's Windows Music folder
(instrumental, not used on an earlier reel: 0534 had "Time", 0540 "Dramamine"/ATC). Song 114.1-167.9 s: it thins out (150-160 s) under
"take care of your hero product" and comes back in at 162.6 s, which lands at frame 1455 as the Felix outro dissolves in (1447).
Bed at UNDER LUFS under the -14 LUFS voice, 0.9 s swell to OUTRO LUFS on the return, 0.6 s fade-in, fade-out with the end card.
Gain baked into the WAV (Resolve 21.0 can't set clip volume). Run from the repo root: python -X utf8 videos/0565/work/music_0565.py"""
import re, subprocess, numpy as np
SRC = r"C:\Users\user\Music\C418 - Aria Math.mp3"
SR, LEN, HIT, SONG_HIT = 48000, 1614 / 30, 1455 / 30, 162.6      # outro dissolves in from 1447; the song's return lands at 1455
UNDER, OUTRO, VER = -31.0, -17.0, 1      # outro -17 (not -15): -15 peaked at -0.2 dBFS
T0 = SONG_HIT - HIT
OUT = f"videos/0565/audio/r0565_music_v{VER}.wav"


def lufs(a, b):
    log = subprocess.run(["ffmpeg", "-hide_banner", "-ss", f"{a}", "-t", f"{b - a}", "-i", SRC, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1])


l_under, l_out = lufs(T0, SONG_HIT - 0.5), lufs(SONG_HIT, T0 + LEN)
g_lo, g_hi = UNDER - l_under, OUTRO - l_out
print(f"song {T0:.2f}-{T0 + LEN:.2f}s  under {l_under} LUFS -> {g_lo:+.1f} dB   outro {l_out} LUFS -> {g_hi:+.1f} dB")
raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{T0}", "-t", f"{LEN}", "-i", SRC, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
n = int(LEN * SR); x = np.vstack([x, np.zeros((max(0, n - len(x)), 2), np.float32)])[:n]
t = np.arange(n) / SR
u = np.clip((t - (HIT - 0.9)) / 0.9, 0, 1); u = u * u * (3 - 2 * u)            # swell over the 0.9 s before the return
g = g_lo + (g_hi - g_lo) * u
env = 10 ** (g / 20) * np.clip(t / 0.6, 0, 1) * np.clip((LEN - t) / 1.6, 0, 1) ** 1.5   # 0.6 s fade-in, 1.6 s fade-out
y = x * env[:, None]
print("peak", round(20 * np.log10(np.abs(y).max()), 1), "dBFS")
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", OUT], stdin=subprocess.PIPE)
p.stdin.write(y.astype(np.float32).tobytes()); p.stdin.close(); p.wait()
print("wrote", OUT)
