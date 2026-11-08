"""Bake SFX gain copies (NO music: the user adds a popular song themselves) for Reel 15 (husain, generosity). Resolve 21.0 can't set clip volume via the API.
SFX rows: name, record time (s), source file, source in (s), duration (s), target peak dBFS.
SFX language = EMOTIONAL and sparse: a soft heartbeat under the viral hook, a harp sweep on the scooter reveal, quiet whooshes on the
B-roll cuts, coins on "paison se", wind chimes on the hand-on-heart, a light sweep on GREATEST SUCCESS, the reverb whoosh into the outro.
Also the viral hook's own sound (two pieces, music only, no speech) as one quiet WAV for its own track.
Clips are packed onto A3 and up so nothing overlaps on a track (work/audio_plan.json); A2 = viral hook audio."""
import json, subprocess, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SFX = ROOT / "assets/stock/sfx"
VIRAL = ROOT / "assets/stock/video/viral_husain_toycar_mX_njzl0CRQ.mp4"
R = ROOT / "videos/husain"
OUT = R / "audio"
OUT.mkdir(exist_ok=True)

def peak(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "volumedetect", "-vn", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.search(r"max_volume: ([-\d.]+)", r.stderr).group(1))

W1, W2, W5, TWH = "whoosh_mixkit-1489.mp3", "whoosh_mixkit-1490.mp3", "whoosh_mixkit-1714.mp3", "tunnel-reverb-whoosh_mixkit-2608.mp3"
sfx = [
    ("h15_hook_heart", 0.00, "heartbeat_mixkit-497.mp3", 0.0, 2.9, -24),
    ("h15_hook_cut", 1.40, W1, 0.0, 0.5, -30),
    ("h15_reveal_harp", 3.02, "harp-sweep_mixkit-3062.mp3", 0.0, 1.8, -25),
    ("h15_hug_cut", 5.02, W2, 0.30, 0.5, -31),
    ("h15_cycle_cut", 8.40, W5, 0.0, 0.45, -31),
    # v3 animated pop-ups: one lub-dub (file 0.2-0.75 s) under each heart-word pulse (beat() peaks at +0.09 / +0.29 s),
    # the chime moved onto the DO IT bloom, a light sweep on the 148 MILLION shine
    ("h15_hook_shine", 1.80, "magical-light-sweep_mixkit-870.mp3", 0.0, 0.8, -31),
    ("h15_beat_p1", 4.15, "heartbeat_mixkit-497.mp3", 0.2, 0.55, -23),
    ("h15_beat_p2", 11.85, "heartbeat_mixkit-497.mp3", 0.2, 0.55, -23),
    ("h15_doit_chime", 12.95, "crystal-chime_mixkit-3108.mp3", 0.0, 1.3, -29),
    ("h15_beat_p6", 32.35, "heartbeat_mixkit-497.mp3", 0.2, 0.55, -25),
    ("h15_husain_cut", 14.55, W1, 0.0, 0.5, -30),
    ("h15_onlyone_bell", 16.69, "relaxing-bell-chime_mixkit-3109.mp3", 0.0, 1.4, -30),
    ("h15_coins", 21.70, "clinking-coins_mixkit-1993.mp3", 0.0, 0.7, -29),
    ("h15_tears_cut", 26.90, W2, 0.30, 0.5, -31),
    ("h15_heart_chimes", 29.05, "wind-chimes_mixkit-2014.mp3", 0.0, 2.0, -29),
    ("h15_success_sweep", 31.03, "magical-light-sweep_mixkit-870.mp3", 0.0, 1.0, -27),
    ("h15_outro_whoosh", 32.87, TWH, 0.0, 1.6, -15),
]
plan = {"viral": {"name": "h15_viral_hook_audio_v2", "record_s": 0.0, "track": 2}, "sfx": []}

# viral hook sound: the two picture pieces (57.90 s for 1.5 s, 50.55 s for 1.6 s), 4-frame crossfade, peak -30 dBFS under the voice
tmp = [OUT / "_v1.wav", OUT / "_v2.wav"]
for p, (ss, d) in zip(tmp, [(57.90, 1.5), (50.55, 1.6 + 4 / 30)]):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ss), "-t", str(d), "-i", str(VIRAL), "-vn", "-ar", "48000", "-ac", "2", str(p)], check=True)
mix = OUT / "_vmix.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(tmp[0]), "-i", str(tmp[1]), "-filter_complex", f"acrossfade=d={4 / 30:.4f}", str(mix)], check=True)
g = -30 - peak(["-i", str(mix)])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mix), "-af", f"volume={g:.2f}dB,afade=t=out:st=2.75:d=0.35", "-t", "3.10",
                "-c:a", "pcm_s16le", str(OUT / "h15_viral_hook_audio_v2.wav")], check=True)
for p in [*tmp, mix]:
    p.unlink()
print(f"h15_viral_hook_audio @ 0s A2: gain {g:+.1f} dB")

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
