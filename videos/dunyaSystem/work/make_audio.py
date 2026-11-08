"""Bake SFX gain copies (NO music: the user adds a popular song themselves) for Reel 13 (Duniya ka system). Resolve 21.0 can't set clip volume via the API.
SFX rows: name, record time (s), source file, source in (s), duration (s), target peak dBFS.
SFX language = THE CLIMB: soft footsteps under the walking dot, coin clinks on every price-tag roll, a balloon on INFLATION,
wood-hit landings on the stair hops and the stamps, ticks on the month odometer, pencil strokes for the pen and the ✕ marks,
light whooshes on the B-roll cuts, the reverb whoosh into the Felix outro.
Clips are packed onto A2 and up so nothing overlaps on a track (work/audio_plan.json)."""
import json, subprocess, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SFX = ROOT / "assets/stock/sfx"
R = ROOT / "videos/dunyaSystem"
OUT = R / "audio"
OUT.mkdir(exist_ok=True)

def peak(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.search(r"max_volume: ([-\d.]+)", r.stderr).group(1))

W1, W2, W3, W5 = "whoosh_mixkit-1489.mp3", "whoosh_mixkit-1490.mp3", "whoosh_mixkit-1491.mp3", "whoosh_mixkit-1714.mp3"
HIT, IMP, CIMP, POP, TICK, TWH = "wood-hard-hit_mixkit-2182.mp3", "impact_mixkit-1143.mp3", "cinematic-impact_mixkit-2896.mp3", "long-pop_mixkit-2358.mp3", "tick_mixkit-2568.mp3", "tunnel-reverb-whoosh_mixkit-2608.mp3"
PEN, PAPER, COIN, STEPS = "short-pencil-writing_mixkit-2376.mp3", "paper-slide_mixkit-1530.mp3", "clinking-coins_mixkit-1993.mp3", "footsteps-heels-pavement_mixkit-542.mp3"
BALLOON, SWEEP, RISER, FAIL = "balloon-blows-up_mixkit-3071.mp3", "magical-light-sweep_mixkit-870.mp3", "riser_mixkit-2283.mp3", "wrong-answer-fail_mixkit-946.mp3"
sfx = [
    # P0 hook: dream, the walk, the price rolls, COSTS MORE
    ("d13_hook_whoosh", 0.00, W1, 0.0, 0.6, -22),
    ("d13_dot_pop", 0.45, POP, 0.0, 0.35, -24),
    ("d13_house_pop", 0.55, POP, 0.0, 0.35, -23),
    ("d13_walk", 1.00, STEPS, 0.3, 3.9, -30),
    ("d13_coin1", 1.60, COIN, 0.0, 0.6, -24),
    ("d13_coin2", 3.22, COIN, 0.0, 0.6, -23),
    ("d13_reach_whoosh", 3.48, W3, 0.0, 0.4, -27),
    ("d13_coin3", 4.95, COIN, 0.0, 0.7, -21),
    ("d13_costs_hit", 5.12, HIT, 0.0, 0.41, -17),
    ("d13_costs_body", 5.14, IMP, 0.0, 0.6, -22),
    ("d13_broll1", 4.47, W2, 0.30, 0.5, -27),
    # P1 INFLATION
    ("d13_p1_whoosh", 6.38, W5, 0.0, 0.45, -26),
    ("d13_broll2", 7.27, W2, 0.30, 0.5, -28),
    ("d13_balloon", 7.33, BALLOON, 0.0, 0.9, -21),
    ("d13_inf_sweep", 7.75, SWEEP, 0.0, 0.8, -28),
    # P2 the staircase
    ("d13_stairs_pencil", 10.25, PEN, 0.0, 0.7, -25),
    ("d13_broll3", 10.27, W1, 0.0, 0.5, -28),
    ("d13_hop1", 10.98, TICK, 0.0, 0.2, -22),
    ("d13_hop2", 11.76, HIT, 0.0, 0.3, -24),
    ("d13_hop3", 13.02, HIT, 0.0, 0.3, -22),
    ("d13_up_tone", 12.95, "positive-notification_mixkit-951.mp3", 0.0, 0.7, -24),
    # P3 24 months, no growth?
    ("d13_broll4", 14.07, W3, 0.0, 0.45, -28),
] + [(f"d13_month{k}", round(14.1 + 1.45 * (k / 9) ** 0.8, 2), TICK, 0.0, 0.18, -25 - (k % 2)) for k in range(10)] + [
    ("d13_nogrowth", 15.70, FAIL, 0.0, 0.8, -26),
    ("d13_ng_hit", 15.95, HIT, 0.0, 0.3, -24),
    # P4 change the job -> RIGHT
    ("d13_change_whoosh", 16.60, W1, 0.0, 0.5, -23),
    ("d13_kink_riser", 16.85, RISER, 0.0, 0.5, -27),
    ("d13_head_pop", 17.35, POP, 0.0, 0.3, -24),
    ("d13_right_hit", 18.24, HIT, 0.0, 0.41, -16),
    ("d13_right_body", 18.25, CIMP, 0.0, 0.8, -21),
    # P5 fate / own hands
    ("d13_fate_slide", 19.68, PAPER, 0.0, 0.5, -27),
    ("d13_broll5", 21.87, W5, 0.0, 0.45, -28),
    ("d13_pen_write", 22.00, PEN, 0.0, 1.0, -20),
    # P6 checklist -> fix yourself first
    ("d13_p6_slide", 24.25, PAPER, 0.0, 0.5, -27),
    ("d13_row1", 26.70, W3, 0.0, 0.4, -27),
    ("d13_broll6", 26.97, W2, 0.30, 0.5, -28),
    ("d13_x1", 27.99, PEN, 0.0, 0.3, -19),
    ("d13_row2", 28.60, W3, 0.0, 0.4, -27),
    ("d13_x2", 30.89, PEN, 0.0, 0.3, -19),
    ("d13_broll7", 31.37, W1, 0.0, 0.5, -28),
    ("d13_badge1", 31.73, HIT, 0.0, 0.35, -21),
    ("d13_first_hit", 32.40, HIT, 0.0, 0.41, -17),
    ("d13_first_body", 32.42, IMP, 0.0, 0.6, -22),
    ("d13_badge2", 33.48, POP, 0.0, 0.3, -23),
    ("d13_outro_whoosh", 34.27, TWH, 0.0, 1.6, -15),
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
