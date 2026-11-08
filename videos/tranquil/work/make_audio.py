"""Bake SFX gain copies (NO music: the user adds a popular song themselves) for Reel 12 (Tranquil by Felix). Resolve 21.0 can't set clip volume via the API.
SFX rows: name, record time (s), source file, source in (s), duration (s), target peak dBFS.
SFX language = ARCHITECT'S DRAFTING: pencil strokes on every drafted word / sketch / ruler, paper slides on the eraser exits,
soft pops and ticks on plot tiles, floor plans and chart dots, a heavy thud on TOUGH, a stamp hit on INJUSTICE, an arrow thunk on the target.
Clips are packed onto A2 and up so nothing overlaps on a track (work/audio_plan.json)."""
import json, subprocess, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SFX = ROOT / "assets/stock/sfx"
R = ROOT / "videos/tranquil"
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
PEN, PENL, PENX, PAPER = "short-pencil-writing_mixkit-2376.mp3", "writing-pencil_mixkit-3194.mp3", "explainer-pencil-letters_mixkit-3011.mp3", "paper-slide_mixkit-1530.mp3"
SWEEP, SPARK = "magical-light-sweep_mixkit-870.mp3", "sparkle-poof-hit_mixkit-2584.mp3"
sfx = [
    ("t12_hook_pencil", 0.00, PENX, 0.0, 0.9, -20),
    ("t12_hook_whoosh", 0.02, W1, 0.0, 0.6, -22),
    ("t12_felix_pop", 0.62, POP, 0.0, 0.4, -24),
    ("t12_story_sweep", 1.04, SWEEP, 0.0, 0.8, -27),
    ("t12_hook_erase", 2.66, PAPER, 0.0, 0.5, -26),
    ("t12_four_pencil", 3.46, PEN, 0.0, 0.6, -22),
] + [(f"t12_tile{k}", round(3.95 + k * 0.08, 2), TICK, 0.0, 0.2, -24) for k in range(4)] + [
    ("t12_price_land", 5.00, "positive-notification_mixkit-951.mp3", 0.0, 0.7, -23),
    ("t12_broll1", 5.36, W2, 0.30, 0.5, -26),
    ("t12_house_pencil", 10.00, PENL, 0.0, 0.95, -21),
    ("t12_fh_pencil", 10.72, PEN, 0.0, 0.5, -23),
    ("t12_strike", 11.30, PEN, 0.0, 0.25, -19),
    ("t12_s3_erase", 11.64, PAPER, 0.0, 0.4, -27),
    ("t12_inj_hit", 12.94, HIT, 0.0, 0.41, -17),
    ("t12_inj_body", 12.96, IMP, 0.0, 0.6, -21),
    ("t12_div_pencil", 13.84, PEN, 0.0, 0.5, -24),
    ("t12_easy_pencil", 14.68, PENX, 0.0, 0.6, -23),
    ("t12_check", 15.05, "correct-answer-tone_mixkit-2870.mp3", 0.0, 0.7, -24),
    ("t12_tough_drop", 18.00, W6, 0.0, 0.25, -24),
    ("t12_tough_thud", 18.18, "cinematic-impact_mixkit-2896.mp3", 0.0, 0.8, -19),
    ("t12_tough_hit", 18.20, HIT, 0.0, 0.41, -18),
] + [(f"t12_plan{k}", round(19.62 + k * 0.16, 2), POP, 0.0, 0.35, -24) for k in range(3)] + [
    ("t12_dem_whoosh", 20.04, W3, 0.0, 0.4, -24),
    ("t12_broll2", 20.60, W2, 0.30, 0.6, -25),
    ("t12_broll3", 24.20, W5, 0.0, 0.5, -27),
    ("t12_ruler_pencil", 27.20, PEN, 0.0, 0.5, -24),
    ("t12_bar_riser", 27.60, "riser_mixkit-2283.mp3", 0.0, 0.7, -27),
    ("t12_mid_pencil", 28.22, PENX, 0.0, 0.5, -24),
    ("t12_pin_pop", 28.30, POP, 0.0, 0.4, -21),
    ("t12_broll4", 29.35, W5, 0.0, 0.6, -26),
    ("t12_broll5", 32.25, W1, 0.0, 0.5, -27),
    ("t12_inv_pencil", 35.02, PENX, 0.0, 0.7, -24),
    ("t12_chart_pencil", 35.35, PENL, 0.0, 0.7, -24),
] + [(f"t12_dot{k}", round(35.5 + k * 0.15, 2), TICK, 0.0, 0.2, -25) for k in range(3)] + [
    ("t12_mul_hit", 36.10, IMP, 0.0, 0.5, -21),
    ("t12_echo1", 36.30, TICK, 0.0, 0.2, -25),
    ("t12_echo2", 36.42, TICK, 0.0, 0.2, -26),
    ("t12_broll6", 36.75, W4, 0.0, 0.5, -26),
    ("t12_nothing_sweep", 39.80, SWEEP, 0.0, 0.7, -27),
    ("t12_collapse", 40.30, W6, 0.0, 0.3, -24),
    ("t12_dot_pop", 40.50, POP, 0.0, 0.35, -22),
    ("t12_house2_pencil", 40.70, PENL, 0.0, 0.7, -22),
    ("t12_some_spark", 41.45, SPARK, 0.0, 0.7, -21),
    ("t12_some_harp", 41.47, "harp-sweep_mixkit-3062.mp3", 0.0, 1.0, -26),
    ("t12_ch_pencil", 42.60, PENX, 0.0, 0.5, -23),
    ("t12_yours_whoosh", 42.98, W3, 0.0, 0.4, -24),
    ("t12_rings_pencil", 43.40, PEN, 0.0, 0.5, -23),
    ("t12_grow_sweep", 43.90, SWEEP, 0.0, 0.6, -26),
    ("t12_arrow_fly", 44.10, W1, 0.0, 0.3, -21),
    ("t12_arrow_thunk", 44.34, HIT, 0.0, 0.41, -16),
    ("t12_arrow_spark", 44.36, SPARK, 0.0, 0.6, -24),
    ("t12_outro_whoosh", 44.93, W2, 0.30, 1.20, -14),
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
