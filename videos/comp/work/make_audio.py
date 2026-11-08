"""Bake SFX gain copies (NO music: the user adds a popular song themselves) for Reel 11 (competition). Resolve 21.0 can't set clip volume via the API.
SFX rows: name, record time (s), source file, source in (s), duration (s), target peak dBFS.
SFX language = RACE / LEADERBOARD: whooshes on the racing letters and B-roll entries, pops and ticks on the rank tags
and stars, a correct tone on the check, a vinyl stop on TAKE IT EASY, a fail tone as the rank slides, riser + thud + impact on the crash.
Clips are packed onto A2 and up so nothing overlaps on a track (work/audio_plan.json)."""
import json, subprocess, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SFX = ROOT / "assets/stock/sfx"
R = ROOT / "videos/comp"
OUT = R / "audio"
OUT.mkdir(exist_ok=True)

def peak(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.search(r"max_volume: ([-\d.]+)", r.stderr).group(1))

def lufs(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s+([-\d.]+) LUFS", r.stderr)[-1])

W1, W2, W3, W4, W5, W6 = "whoosh_mixkit-1489.mp3", "whoosh_mixkit-1490.mp3", "whoosh_mixkit-1491.mp3", "whoosh_mixkit-1492.mp3", "whoosh_mixkit-1714.mp3", "whoosh_mixkit-1485.mp3"
HIT, IMP, POP, TICK, TWH = "wood-hard-hit_mixkit-2182.mp3", "impact_mixkit-1143.mp3", "long-pop_mixkit-2358.mp3", "tick_mixkit-2568.mp3", "tunnel-reverb-whoosh_mixkit-2608.mp3"
sfx = [
    ("c11_hook_race", 0.00, W1, 0.0, 0.7, -18),
    ("c11_hook_streak", 0.05, TWH, 0.0, 0.9, -24),
    ("c11_broll1", 0.85, W2, 0.30, 0.7, -25),
    ("c11_fierce_hit", 1.11, HIT, 0.0, 0.41, -18),
    ("c11_heard_sweep", 1.50, "magical-light-sweep_mixkit-870.mp3", 0.0, 0.8, -25),
    ("c11_every_whoosh", 3.20, W3, 0.0, 0.6, -22),
] + [(f"c11_tag{k}", round(3.05 + k * 0.12, 2), POP if k % 2 == 0 else TICK, 0.0, 0.35 if k % 2 == 0 else 0.25, -24) for k in range(8)] + [
    ("c11_study_whoosh", 5.20, W5, 0.0, 0.7, -23),
    ("c11_np_hit", 6.50, IMP, 0.0, 0.6, -19),
    ("c11_check", 6.85, "correct-answer-tone_mixkit-2870.mp3", 0.0, 0.8, -21),
    ("c11_business", 7.90, W4, 0.0, 0.6, -23),
    ("c11_medal_drop", 8.72, W6, 0.0, 0.4, -23),
    ("c11_medal_land", 9.10, "sparkle-poof-hit_mixkit-2584.mp3", 0.0, 0.7, -19),
    ("c11_medal_harp", 9.12, "harp-sweep_mixkit-3062.mp3", 0.0, 1.0, -25),
    ("c11_give_whoosh", 9.86, W2, 0.30, 0.6, -23),
] + [(f"c11_star{k}", round(10.72 + k * 0.12, 2), TICK, 0.0, 0.25, -23) for k in range(4)] + [
    ("c11_star_done", 11.20, "positive-notification_mixkit-951.mp3", 0.0, 0.7, -22),
    ("c11_sunrise_sweep", 11.55, "magical-light-sweep_mixkit-870.mp3", 0.0, 0.9, -26),
    ("c11_shrink", 13.25, TWH, 0.0, 0.9, -22),
    ("c11_small_pop", 13.60, POP, 0.0, 0.45, -22),
    ("c11_easy_stop", 15.50, "vinyl-stop-scratch_mixkit-704.mp3", 0.0, 0.9, -21),
    ("c11_rank_in", 16.35, POP, 0.0, 0.45, -22),
] + [(f"c11_rank{k}", round(16.6 + k * 0.13, 2), TICK, 0.0, 0.2, -21) for k in range(4)] + [
    ("c11_rank_fail", 16.78, "wrong-answer-fail_mixkit-946.mp3", 0.0, 0.8, -22),
    ("c11_fall_in", 17.12, W1, 0.0, 0.6, -23),
    ("c11_riser", 17.95, "riser_mixkit-2283.mp3", 0.0, 0.7, -27),
    ("c11_crash_thud", 18.64, "glass-break-thud_mixkit-2826.mp3", 0.0, 0.9, -16),
    ("c11_crash_body", 18.64, "cinematic-impact_mixkit-2896.mp3", 0.0, 1.0, -18),
    ("c11_crash_hit", 18.66, HIT, 0.0, 0.41, -17),
    ("c11_back_whoosh", 19.58, W3, 0.0, 0.6, -23),
] + [(f"c11_queue{k}", round(20.15 + k * 0.1, 2), TICK, 0.0, 0.2, -27) for k in range(4)] + [
    ("c11_you_pop", 20.95, POP, 0.0, 0.45, -20),
    ("c11_outro_whoosh", 21.38, W2, 0.30, 1.20, -14),
]
plan = {"sfx": []}
ends = {t: 0.0 for t in range(2, 9)}  # A2-A8 occupancy (record seconds), lowest free track wins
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
