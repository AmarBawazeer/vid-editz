"""Bake SFX gain copies (NO music: the user adds a popular song themselves) for Reel 16 (school). Resolve 21.0 can't set clip volume via the API.
SFX rows: name, record time (s), source file, source in (s), duration (s), target peak dBFS.
SFX language = TEACHER'S RED PEN, sparse: a gavel-like wood knock on the courtroom hook, marker scribbles under the red-pen marks
(circle, grade, underline, strike), coins on LAKHS, a soft tone on the circled SKILL, quiet whooshes on the B-roll cuts,
the reverb whoosh into the outro. Also the viral hook's own sound as one quiet WAV for its own track (A2).
Clips are packed onto A3 and up so nothing overlaps on a track (work/audio_plan.json)."""
import json, subprocess, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SFX = ROOT / "assets/stock/sfx"
VIRAL = ROOT / "assets/stock/video/viral_school_dqTTojTija8.mp4"
R = ROOT / "videos/school"
OUT = R / "audio"
OUT.mkdir(exist_ok=True)

def peak(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.search(r"max_volume: ([-\d.]+)", r.stderr).group(1))

W1, W2, W5, TWH = "whoosh_mixkit-1489.mp3", "whoosh_mixkit-1490.mp3", "whoosh_mixkit-1714.mp3", "tunnel-reverb-whoosh_mixkit-2608.mp3"
PEN, PEN2 = "short-pencil-writing_mixkit-2376.mp3", "writing-pencil_mixkit-3194.mp3"
sfx = [
    ("s16_hook_knock", 0.00, "wood-hard-hit_mixkit-2182.mp3", 0.0, 0.6, -20),
    ("s16_hook_cut", 1.38, W1, 0.0, 0.5, -30),
    ("s16_fees_circle", 2.45, PEN, 0.0, 0.4, -27),
    ("s16_grade_pen", 5.00, PEN2, 0.0, 0.45, -27),
    ("s16_parent_cut", 5.40, W2, 0.30, 0.45, -31),
    ("s16_parent_line", 8.40, PEN, 0.0, 0.4, -27),
    ("s16_copydad_cut", 10.80, W5, 0.0, 0.45, -31),
    ("s16_march_cut", 16.78, W1, 0.0, 0.5, -31),
    ("s16_job_cut", 23.22, W2, 0.30, 0.45, -31),
    ("s16_job_lines", 24.05, PEN2, 0.0, 0.45, -27),
    ("s16_revisit_circle", 28.22, PEN, 0.0, 0.35, -27),
    ("s16_rupees_cut", 30.80, W5, 0.0, 0.45, -31),
    ("s16_lakhs_coins", 32.31, "clinking-coins_mixkit-1993.mp3", 0.0, 0.7, -28),
    ("s16_skill_cut", 34.25, W1, 0.0, 0.5, -31),
    ("s16_lakhs_strike", 36.00, PEN2, 0.0, 0.3, -27),
    ("s16_skill_tone", 36.30, "correct-answer-tone_mixkit-2870.mp3", 0.0, 0.9, -31),
    ("s16_sadboy_cut", 52.35, W2, 0.30, 0.45, -31),
    ("s16_home_line", 54.80, PEN, 0.0, 0.4, -27),
    ("s16_capital_zigzag", 57.90, PEN2, 0.0, 0.45, -27),
    ("s16_ourselves_line", 62.10, PEN, 0.0, 0.35, -28),
    ("s16_outro_whoosh", 62.60, TWH, 0.0, 1.6, -15),
]
plan = {"viral": {"name": "s16_viral_hook_audio_v1", "record_s": 0.0, "track": 2}, "sfx": []}

# viral hook sound: the picture piece (8.30 s for 1.5 s + the 4-frame dissolve tail), peak -32 dBFS under the voice
d = 1.5 + 4 / 30
src = ["-ss", "8.30", "-t", f"{d:.3f}", "-i", str(VIRAL)]
g = -32 - peak(src)
subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-af", f"volume={g:.2f}dB,afade=t=out:st={d - 0.3:.3f}:d=0.3",
                "-vn", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(OUT / "s16_viral_hook_audio_v1.wav")], check=True)
print(f"s16_viral_hook_audio @ 0s A2: gain {g:+.1f} dB")

ends = {t: 0.0 for t in range(3, 9)}  # A3-A8 occupancy (record seconds), lowest free track wins
for name, rec, f, ss, dur, tgt in sfx:
    src = ["-ss", str(ss), "-t", str(dur), "-i", str(SFX / f)]
    g = tgt - peak(src)
    fo = min(0.4, dur / 3)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-af",
                    f"volume={g:.2f}dB,afade=t=in:d=0.01,afade=t=out:st={dur - fo:.3f}:d={fo:.3f}",
                    "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(OUT / f"{name}.wav")], check=True)
    trk = next(t for t in sorted(ends) if ends[t] <= rec + 1e-6)
    ends[trk] = rec + dur + 0.05
    plan["sfx"].append({"name": name, "record_s": rec, "track": trk})
    print(f"{name} @ {rec}s A{trk}: gain {g:+.1f} dB")

json.dump(plan, open(R / "work/audio_plan.json", "w"), indent=1)
