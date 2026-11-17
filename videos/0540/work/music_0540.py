"""Reel 0540 music bed v3 (user: "use something else, something to hook the people, and fast"; rule: no voices in the song):
ATC "All Around the World" INSTRUMENTAL from the user's Windows Music folder (Whisper found no words in it) -> audio/r0540_music_v3.wav
(48 kHz stereo, gain baked: Resolve 21.0 can't set clip volume). The beat drops at 22.0 s in the song and lands on the first frame of the
reel (song 21.95-69.8 s, no fade-in). Under the voice (-14 LUFS) the bed sits at UNDER LUFS; it swells as the Felix outro dissolves in
(42.57 s, the user's trimmed timeline: outro at 1269, end 1436) and fades with the end card. v1/v2 were Flawed Mangoes "Dramamine".
Run from the repo root: python -X utf8 videos/0540/work/music_0540.py"""
import re, subprocess, numpy as np
SRC = r"C:\Users\user\Music\ATC - All Around the World (Instrumental).mp3"
SR, LEN, HIT, SONG_HIT = 48000, 1436 / 30, 42.57, 21.95 + 42.57   # user trimmed 13 f at 376: outro now at 1269, timeline ends 1436
UNDER, OUTRO, VER = -30.0, -15.0, 3
T0 = SONG_HIT - HIT
OUT = f"videos/0540/audio/r0540_music_v{VER}.wav"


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
u = np.clip((t - (HIT - 0.9)) / 0.9, 0, 1); u = u * u * (3 - 2 * u)            # swell over the 0.9 s before the hit
g = g_lo + (g_hi - g_lo) * u
env = 10 ** (g / 20) * np.clip(t / 0.03, 0, 1) * np.clip((LEN - t) / 1.6, 0, 1) ** 1.5   # no fade-in (the drop is the hook), 1.6 s fade-out
y = x * env[:, None]
print("peak", round(20 * np.log10(np.abs(y).max()), 1), "dBFS")
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", OUT], stdin=subprocess.PIPE)
p.stdin.write(y.astype(np.float32).tobytes()); p.stdin.close(); p.wait()
print("wrote", OUT)
