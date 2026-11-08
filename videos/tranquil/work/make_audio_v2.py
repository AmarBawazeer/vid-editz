"""Bake SFX gain copies (NO music: the user adds a popular song themselves) for Reel 12 (Tranquil by Felix). Resolve 21.0 can't set clip volume via the API.
SFX rows: name, record time (s), source file, source in (s), duration (s), target peak dBFS.
v2 SFX language = TRANQUIL (matches the lotus / fine-line pop-ups): a crystal chime on the lotus blooms and settling headlines,
soft light sweeps on every fine line that draws, gentle whooshes on exits and B-roll, bell/wind chimes on the price and SOMETHING,
softened low hits on INJUSTICE / TOUGH / the arrow. Same cue times as v1; new t12b_ names (Resolve locks imported WAVs).
Clips are packed onto A2 and up so nothing overlaps on a track (work/audio_plan.json)."""
import json, subprocess, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SFX = ROOT / "assets/stock/sfx"
R = ROOT / "videos/tranquil"
OUT = R / "audio_v2"
OUT.mkdir(exist_ok=True)

def peak(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.search(r"max_volume: ([-\d.]+)", r.stderr).group(1))

def lufs(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s+([-\d.]+) LUFS", r.stderr)[-1])

W1, W2, W3, W4, W5, W6 = "whoosh_mixkit-1489.mp3", "whoosh_mixkit-1490.mp3", "whoosh_mixkit-1491.mp3", "whoosh_mixkit-1492.mp3", "whoosh_mixkit-1714.mp3", "whoosh_mixkit-1485.mp3"
HIT, IMP, POP, TICK, TWH = "wood-hard-hit_mixkit-2182.mp3", "impact_mixkit-1143.mp3", "long-pop_mixkit-2358.mp3", "tick_mixkit-2568.mp3", "tunnel-reverb-whoosh_mixkit-2608.mp3"
PEN, PENL, PENX, PAPER = "magical-light-sweep_mixkit-870.mp3", "magical-light-sweep_mixkit-870.mp3", "crystal-chime_mixkit-3108.mp3", "whoosh_mixkit-1491.mp3"
BELL, WIND = "relaxing-bell-chime_mixkit-3109.mp3", "wind-chimes_mixkit-2014.mp3"
SWEEP, SPARK = "magical-light-sweep_mixkit-870.mp3", "crystal-chime_mixkit-3108.mp3"
sfx = [
    ("t12b_hook_pencil", 0.00, PENX, 0.0, 0.9, -20),
    ("t12b_hook_whoosh", 0.02, W1, 0.0, 0.6, -22),
    ("t12b_felix_pop", 0.62, POP, 0.0, 0.4, -24),
    ("t12b_story_sweep", 1.04, SWEEP, 0.0, 0.8, -27),
    ("t12b_hook_erase", 2.66, PAPER, 0.0, 0.5, -26),
    ("t12b_four_pencil", 3.46, PEN, 0.0, 0.6, -22),
] + [(f"t12b_tile{k}", round(3.95 + k * 0.08, 2), TICK, 0.0, 0.2, -24) for k in range(4)] + [
    ("t12b_price_land", 5.00, BELL, 0.0, 0.9, -24),
    ("t12b_broll1", 5.36, W2, 0.30, 0.5, -26),
    ("t12b_house_pencil", 10.00, PENL, 0.0, 0.95, -21),
    ("t12b_fh_pencil", 10.72, PEN, 0.0, 0.5, -23),
    ("t12b_strike", 11.30, W6, 0.0, 0.3, -25),
    ("t12b_s3_erase", 11.64, PAPER, 0.0, 0.4, -27),
    ("t12b_inj_hit", 12.94, IMP, 0.0, 0.5, -24),
    ("t12b_inj_body", 12.96, PENX, 0.0, 0.9, -26),
    ("t12b_div_pencil", 13.84, PEN, 0.0, 0.5, -24),
    ("t12b_easy_pencil", 14.68, PENX, 0.0, 0.6, -23),
    ("t12b_check", 15.05, BELL, 0.0, 0.7, -27),
    ("t12b_tough_drop", 18.00, W6, 0.0, 0.25, -24),
    ("t12b_tough_thud", 18.18, "cinematic-impact_mixkit-2896.mp3", 0.0, 0.8, -22),
    ("t12b_tough_hit", 18.20, HIT, 0.0, 0.41, -24),
] + [(f"t12b_plan{k}", round(19.62 + k * 0.16, 2), POP, 0.0, 0.35, -24) for k in range(3)] + [
    ("t12b_dem_whoosh", 20.04, W3, 0.0, 0.4, -24),
    ("t12b_broll2", 20.60, W2, 0.30, 0.6, -25),
    ("t12b_broll3", 24.20, W5, 0.0, 0.5, -27),
    ("t12b_ruler_pencil", 27.20, PEN, 0.0, 0.5, -24),
    ("t12b_bar_riser", 27.60, "riser_mixkit-2283.mp3", 0.0, 0.7, -27),
    ("t12b_mid_pencil", 28.22, PENX, 0.0, 0.5, -24),
    ("t12b_pin_pop", 28.30, POP, 0.0, 0.4, -21),
    ("t12b_broll4", 29.35, W5, 0.0, 0.6, -26),
    ("t12b_broll5", 32.25, W1, 0.0, 0.5, -27),
    ("t12b_inv_pencil", 35.02, PENX, 0.0, 0.7, -24),
    ("t12b_chart_pencil", 35.35, PENL, 0.0, 0.7, -24),
] + [(f"t12b_dot{k}", round(35.5 + k * 0.15, 2), TICK, 0.0, 0.2, -25) for k in range(3)] + [
    ("t12b_mul_hit", 36.10, PENX, 0.0, 0.7, -24),
    ("t12b_echo1", 36.30, TICK, 0.0, 0.2, -25),
    ("t12b_echo2", 36.42, TICK, 0.0, 0.2, -26),
    ("t12b_broll6", 36.75, W4, 0.0, 0.5, -26),
    ("t12b_nothing_sweep", 39.80, SWEEP, 0.0, 0.7, -27),
    ("t12b_collapse", 40.30, W6, 0.0, 0.3, -24),
    ("t12b_dot_pop", 40.50, POP, 0.0, 0.35, -22),
    ("t12b_house2_pencil", 40.70, PENL, 0.0, 0.7, -22),
    ("t12b_some_spark", 41.45, WIND, 0.0, 1.0, -24),
    ("t12b_some_harp", 41.47, "harp-sweep_mixkit-3062.mp3", 0.0, 1.0, -26),
    ("t12b_ch_pencil", 42.60, PENX, 0.0, 0.5, -23),
    ("t12b_yours_whoosh", 42.98, W3, 0.0, 0.4, -24),
    ("t12b_rings_pencil", 43.40, PEN, 0.0, 0.5, -23),
    ("t12b_grow_sweep", 43.90, SWEEP, 0.0, 0.6, -26),
    ("t12b_arrow_fly", 44.10, W1, 0.0, 0.3, -21),
    ("t12b_arrow_thunk", 44.34, HIT, 0.0, 0.41, -21),
    ("t12b_arrow_spark", 44.36, WIND, 0.0, 0.8, -27),
    ("t12b_outro_whoosh", 44.93, W2, 0.30, 1.20, -14),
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

json.dump(plan, open(R / "work/audio_plan_v2.json", "w"), indent=1)
