"""Bake SFX gain copies (NO music: the user adds a popular song themselves) for Reel 10 (rainwater). Resolve 21.0 can't set clip volume via the API.
SFX rows: name, record time (s), source file, source in (s), duration (s), target peak dBFS.
SFX language = WATER: rain beds under the illustrated scenes, pours on the liquid-fill titles, splashes and
drips on the drop animations, an alarm ring on WAKE UP, wood hits on the slams, sweeps on the reveals.
Clips are packed onto A2 and up so nothing overlaps on a track (work/audio_plan.json)."""
import json, subprocess, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SFX = ROOT / "assets/stock/sfx"
R = ROOT / "videos/rainwater"
OUT = R / "audio"
OUT.mkdir(exist_ok=True)

def peak(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.search(r"max_volume: ([-\d.]+)", r.stderr).group(1))

def lufs(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s+([-\d.]+) LUFS", r.stderr)[-1])

RAIN, POUR, SPL, DRIP, BUB = "rain-splashing_mixkit-1263.mp3", "pouring-water-glass_mixkit-2826.mp3", "water-splash_mixkit-1311.mp3", "water-drop-cave_mixkit-3179.mp3", "water-bubble-pop_mixkit-1317.mp3"
HIT, IMP, POP, TWH = "wood-hard-hit_mixkit-2182.mp3", "impact_mixkit-1143.mp3", "long-pop_mixkit-2358.mp3", "tunnel-reverb-whoosh_mixkit-2608.mp3"
sfx = [
    ("r10_hook_rain", 0.00, RAIN, 0.5, 2.3, -27),
    ("r10_hook_pour", 0.10, POUR, 0.48, 1.25, -23),
    ("r10_must_splash", 1.80, SPL, 0.09, 1.0, -16),
    ("r10_must_body", 1.80, IMP, 0.0, 0.6, -23),
    ("r10_monsoon_whoosh", 2.22, "whoosh_mixkit-1489.mp3", 0.0, 0.7, -22),
    ("r10_alarm", 4.74, "classic-alarm_mixkit-995.mp3", 0.0, 0.95, -21),
    ("r10_wake_hit", 5.30, HIT, 0.0, 0.41, -17),
    ("r10_regret_whoosh", 5.66, "whoosh_mixkit-1491.mp3", 0.0, 0.6, -23),
    ("r10_tear_drip", 6.86, DRIP, 0.0, 0.55, -18),
    ("r10_e1_whoosh", 6.98, TWH, 0.0, 1.0, -20),
    ("r10_e1_rain", 7.10, RAIN, 2.0, 4.25, -25),
    ("r10_step_hit", 7.64, HIT, 0.0, 0.41, -17),
    ("r10_feet_hit", 7.86, IMP, 0.0, 0.5, -21),
] + [(f"r10_pit{k}", 7.94 + k * 0.22, BUB, 0.0, 0.42, -22) for k in range(5)] + [
    ("r10_years_hit", 10.05, IMP, 0.0, 0.6, -19),
] + [(f"r10_year{k}", 10.08 + k * 0.22, "tick_mixkit-2568.mp3", 0.0, 0.25, -23) for k in range(5)] + [
    ("r10_tombs_whoosh", 12.33, "whoosh_mixkit-1490.mp3", 0.30, 0.8, -22),
    ("r10_city_sweep", 12.70, "magical-light-sweep_mixkit-870.mp3", 0.0, 1.0, -23),
    ("r10_drop_land1", 13.88, BUB, 0.0, 0.42, -18),
    ("r10_next_sweep", 15.36, "harp-sweep_mixkit-3062.mp3", 0.0, 1.2, -24),
    ("r10_drop_land2", 16.33, "sparkle-poof-hit_mixkit-2584.mp3", 0.0, 0.7, -20),
    ("r10_arid_whoosh", 16.75, "whoosh_mixkit-1714.mp3", 0.0, 0.8, -21),
    ("r10_drain", 17.85, POUR, 2.0, 1.5, -26),
    ("r10_them_hit", 19.92, HIT, 0.0, 0.41, -18),
    ("r10_land_hit", 23.54, HIT, 0.0, 0.41, -17),
    ("r10_badge1", 24.42, POP, 0.0, 0.45, -21),
    ("r10_tree_grow", 25.75, "sparkle-poof-hit_mixkit-2584.mp3", 0.0, 0.7, -22),
    ("r10_badge2", 26.58, POP, 0.0, 0.45, -21),
    ("r10_list_rain", 27.95, RAIN, 5.0, 1.55, -27),
    ("r10_list_pour", 27.95, POUR, 0.48, 1.0, -25),
    ("r10_check", 29.38, "correct-answer-tone_mixkit-2870.mp3", 0.0, 0.8, -21),
    ("r10_e2_whoosh", 29.60, TWH, 0.0, 1.0, -20),
    ("r10_e2_rain", 29.75, RAIN, 8.0, 3.55, -25),
    ("r10_e2_pour", 30.12, POUR, 0.48, 0.9, -24),
    ("r10_pit_fill", 30.90, "filling-sink-water_mixkit-1819.mp3", 1.0, 1.2, -26),
    ("r10_gw_sweep", 32.15, "harp-sweep_mixkit-3062.mp3", 0.0, 1.0, -22),
    ("r10_houses_pop", 33.27, POP, 0.0, 0.45, -23),
    ("r10_hand_hit", 34.08, IMP, 0.0, 0.6, -18),
    ("r10_hand_splash", 34.10, SPL, 0.09, 0.9, -24),
    ("r10_waste_drip", 37.40, DRIP, 0.0, 0.55, -19),
    ("r10_waste_drops", 37.52, "water-drop-splashes_mixkit-2457.mp3", 0.0, 0.6, -24),
    ("r10_answer_hit", 38.54, HIT, 0.0, 0.41, -14),
    ("r10_answer_body", 38.54, IMP, 0.0, 0.8, -21),
    ("r10_you_pop", 38.78, POP, 0.0, 0.45, -22),
    ("r10_outro_whoosh", 39.08, "whoosh_mixkit-1490.mp3", 0.30, 1.20, -14),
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
