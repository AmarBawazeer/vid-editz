"""Bake SFX gain copies (NO music: the user adds a popular song themselves) for Reel 14 (Barkat). Resolve 21.0 can't set clip volume via the API.
SFX rows: name, record time (s), source file, source in (s), duration (s), target peak dBFS.
SFX language = THE LEDGER, kept sparse to match the minimal graphics: soft whooshes on word reveals and B-roll cuts, an app-style
message pop on every status pill, a pencil stroke on the strike-through, wood-hit stamps on NOT NEEDED / TAKE ADVANTAGE / the
HYPOCRISY lock, paper slides when the queue moves, coins on PAID FIRST, a light sweep on the gold shines, the reverb whoosh into the outro.
Clips are packed onto A2 and up so nothing overlaps on a track (work/audio_plan.json)."""
import json, subprocess, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SFX = ROOT / "assets/stock/sfx"
R = ROOT / "videos/barkat"
OUT = R / "audio"
OUT.mkdir(exist_ok=True)

def peak(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.search(r"max_volume: ([-\d.]+)", r.stderr).group(1))

W1, W2, W3, W5 = "whoosh_mixkit-1489.mp3", "whoosh_mixkit-1490.mp3", "whoosh_mixkit-1491.mp3", "whoosh_mixkit-1714.mp3"
HIT, IMP, CIMP, POP, TICK, TWH = "wood-hard-hit_mixkit-2182.mp3", "impact_mixkit-1143.mp3", "cinematic-impact_mixkit-2896.mp3", "long-pop_mixkit-2358.mp3", "tick_mixkit-2568.mp3", "tunnel-reverb-whoosh_mixkit-2608.mp3"
PEN, PAPER, COIN, STEPS = "short-pencil-writing_mixkit-2376.mp3", "paper-slide_mixkit-1530.mp3", "clinking-coins_mixkit-1993.mp3", "footsteps-heels-pavement_mixkit-542.mp3"
BALLOON, SWEEP, RISER, FAIL = "balloon-blows-up_mixkit-3071.mp3", "magical-light-sweep_mixkit-870.mp3", "riser_mixkit-2283.mp3", "wrong-answer-fail_mixkit-946.mp3"
MSG, CLICK, SLIDE, SPARK = "message-pop-alert_mixkit-2354.mp3", "click_mixkit-1133.mp3", "paper-slide_mixkit-1530.mp3", "magical-light-sweep_mixkit-870.mp3"
sfx = [
    # P0 hook: BARAKAH (shine) -> keep your dealings CLEAN (tick)
    ("b14_hook_whoosh", 0.00, W1, 0.0, 0.6, -24),
    ("b14_bar_whoosh", 1.02, W3, 0.0, 0.45, -26),
    ("b14_bar_shine", 1.55, SPARK, 0.0, 0.9, -28),
    ("b14_clean_whoosh", 3.78, W3, 0.0, 0.45, -26),
    ("b14_clean_tick", 4.18, "positive-notification_mixkit-951.mp3", 0.0, 0.6, -26),
    # P1 NEVER + [PAYMENT ON HOLD] struck through
    ("b14_never_hit", 5.22, IMP, 0.0, 0.5, -25),
    ("b14_broll1", 5.43, W2, 0.30, 0.5, -29),
    ("b14_pill1", 6.10, MSG, 0.0, 0.5, -24),
    ("b14_strike", 6.64, PEN, 0.0, 0.3, -21),
    # P2 INVESTMENT -> NOT NEEDED stamp
    ("b14_inv_whoosh", 10.38, W5, 0.0, 0.45, -27),
    ("b14_nn_hit", 11.75, HIT, 0.0, 0.41, -18),
    ("b14_nn_body", 11.76, IMP, 0.0, 0.5, -24),
    # P3 GROWS (line draws, shine)
    ("b14_broll2", 12.13, W1, 0.0, 0.5, -28),
    ("b14_grows_sweep", 12.95, SPARK, 0.0, 0.8, -29),
    # P4 STAFF SALARIES + [ON HOLD]
    ("b14_rule_slide", 16.55, SLIDE, 0.0, 0.5, -30),
    ("b14_staff_whoosh", 17.95, W2, 0.30, 0.5, -26),
    ("b14_pill2", 18.65, MSG, 0.0, 0.5, -24),
    # P5 HELPLESS -> TAKE ADVANTAGE
    ("b14_broll4", 19.85, W5, 0.0, 0.45, -29),
    ("b14_help_hit", 20.14, IMP, 0.0, 0.5, -25),
    ("b14_adv_whoosh", 22.62, W3, 0.0, 0.4, -28),
    ("b14_adv_hit", 23.30, HIT, 0.0, 0.41, -21),
    # P6 the queue
    ("b14_q_slide", 24.48, SLIDE, 0.0, 0.5, -28),
    ("b14_broll5", 25.15, W2, 0.30, 0.5, -29),
    ("b14_rowA", 25.28, CLICK, 0.0, 0.25, -24),
    ("b14_drop_slide", 28.33, SLIDE, 0.0, 0.5, -26),
    ("b14_pill_last", 28.78, MSG, 0.0, 0.5, -25),
    ("b14_broll6", 29.55, W1, 0.0, 0.5, -29),
    ("b14_rowB", 29.73, W5, 0.0, 0.45, -25),
    ("b14_pill_first", 32.08, MSG, 0.0, 0.5, -24),
    ("b14_coins", 32.15, COIN, 0.0, 0.6, -24),
    # P7 HYPOCRISY halves lock, RISE drops
    ("b14_hyp_whoosh", 33.12, W3, 0.0, 0.45, -26),
    ("b14_hyp_lock", 33.66, HIT, 0.0, 0.41, -20),
    ("b14_rise_pop", 34.95, POP, 0.0, 0.3, -25),
    ("b14_rise_drop", 35.45, HIT, 0.0, 0.3, -26),
    ("b14_outro_whoosh", 35.55, TWH, 0.0, 1.6, -15),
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
