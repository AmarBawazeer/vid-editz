"""Bake music + SFX gain copies for Reel 09 (mohalla). Resolve 21.0 can't set clip volume via the API.
SFX rows: name, record time (s), source file, source in (s), duration (s), target peak dBFS.
SFX language = PASSPORT x FLIGHT MAP: typewriter lines, rubber-stamp thuds, pin drops, plane whooshes,
a seatbelt chime on the plane-window shot, a sweep as the world map draws, ticks as each city lands.
Clips are packed onto A3-A5 so nothing overlaps on a track (work/audio_plan.json)."""
import json, subprocess, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SFX = ROOT / "assets/stock/sfx"
R = ROOT / "videos/mohalla"
OUT = R / "audio"
OUT.mkdir(exist_ok=True)

def peak(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.search(r"max_volume: ([-\d.]+)", r.stderr).group(1))

def lufs(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s+([-\d.]+) LUFS", r.stderr)[-1])

TW, HIT, POP, IMP = "electric-typewriter_mixkit-1377.mp3", "wood-hard-hit_mixkit-2182.mp3", "long-pop_mixkit-2358.mp3", "impact_mixkit-1143.mp3"
sfx = [
    ("m09_type_are", 0.03, TW, 0.2, 0.40, -24),
    ("m09_pin_hook", 0.26, POP, 0.0, 0.45, -18),
    ("m09_hop_whoosh", 1.40, "whoosh_mixkit-1491.mp3", 0.0, 0.9, -21),
    ("m09_seatbelt", 2.18, "airplane-seatbelt-tone_mixkit-1585.mp3", 0.0, 1.1, -18),
    ("m09_now_hit", 3.22, HIT, 0.0, 0.41, -17),
    ("m09_type_famous", 4.02, TW, 1.0, 0.80, -24),
    ("m09_mohalla_whoosh", 5.00, "whoosh_mixkit-1489.mp3", 0.0, 0.7, -21),
    ("m09_mohalla_pins", 5.28, POP, 0.0, 0.40, -22),
    ("m09_type_write", 5.44, TW, 2.2, 0.62, -24),
    ("m09_bell", 6.04, "typewriter-bell_mixkit-1368.mp3", 0.0, 1.0, -21),
    ("m09_type_like", 6.32, TW, 3.0, 0.30, -24),
    ("m09_london_hit", 6.76, HIT, 0.0, 0.41, -13),
    ("m09_london_body", 6.76, IMP, 0.0, 0.8, -22),
    ("m09_type_dots", 7.16, TW, 3.6, 1.40, -26),
    ("m09_tooting_hit", 9.21, HIT, 0.0, 0.41, -12),
    ("m09_tooting_body", 9.21, IMP, 0.0, 0.8, -20),
    ("m09_type_or", 10.27, TW, 0.6, 0.22, -24),
    ("m09_hk_hit", 10.50, HIT, 0.0, 0.41, -13),
    ("m09_nathan_hit", 11.06, HIT, 0.0, 0.41, -12),
    ("m09_nathan_body", 11.06, IMP, 0.0, 0.8, -20),
    ("m09_pin_where", 12.56, POP, 0.0, 0.45, -18),
    ("m09_that_hit", 14.30, HIT, 0.0, 0.41, -17),
    ("m09_share_whoosh", 15.50, "whoosh_mixkit-1490.mp3", 0.30, 0.9, -19),
    ("m09_plane_whoosh", 16.05, "whoosh_mixkit-1714.mp3", 0.0, 0.8, -19),
    ("m09_map_sweep", 16.85, "magical-light-sweep_mixkit-870.mp3", 0.0, 1.4, -21),
    ("m09_pin_hyd", 17.24, POP, 0.0, 0.45, -18),
] + [(f"m09_city{k}", t + 0.38, "tick_mixkit-2568.mp3", 0.0, 0.25, -21) for k, t in enumerate([18.3, 18.52, 18.74, 18.96, 19.18, 19.36, 19.56, 19.76])] + [
    ("m09_outro_whoosh", 20.05, "whoosh_mixkit-1490.mp3", 0.30, 1.20, -14),
]
plan = {"sfx": []}
ends = {3: 0.0, 4: 0.0, 5: 0.0}  # A3-A5 occupancy (record seconds)
for name, rec, f, ss, dur, tgt in sfx:
    src = ["-ss", str(ss), "-t", str(dur), "-i", str(SFX / f)]
    g = tgt - peak(src)
    fo = min(0.4, dur / 3)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-af",
                    f"volume={g:.2f}dB,afade=t=in:d=0.01,afade=t=out:st={dur - fo:.3f}:d={fo:.3f}",
                    "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(OUT / f"{name}.wav")], check=True)
    trk = next(t for t in (3, 4, 5) if ends[t] <= rec + 1e-6)
    ends[trk] = rec + dur + 0.05
    plan["sfx"].append({"name": name, "record_s": rec, "track": trk})
    print(f"{name} @ {rec}s A{trk}: gain {g:+.1f} dB")

VOICE = lufs(["-i", str(R / "renders/ref_compound.mov"), "-vn"])
MUS = ROOT / "assets/stock/music/just-keep-walking_mixkit-963.mp3"
SONG_IN, OUTRO_IN, END = 5.0, 20.40, 775 / 30  # song offset (s); record seconds; outro card ends at frame 775
m = lufs(["-ss", str(SONG_IN), "-t", "26", "-i", str(MUS)])
g = (VOICE - 15) - m
lift = 8  # no voice under the Felix outro, so the bed comes up
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(SONG_IN), "-t", f"{END:.3f}", "-i", str(MUS), "-af",
                f"volume={g:.2f}dB,volume='if(gte(t,{OUTRO_IN:.3f}),{10 ** (lift / 20):.3f},1)':eval=frame,"
                f"afade=t=in:d=0.3,afade=t=out:st={END - 1.4:.3f}:d=1.4",
                "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(OUT / "m09_music.wav")], check=True)
plan["music"] = [{"name": "m09_music", "record_s": 0.0}]
json.dump(plan, open(R / "work/audio_plan.json", "w"), indent=1)
print(f"voice {VOICE} LUFS, music {m} LUFS -> gain {g:+.1f} dB (outro +{lift} dB)")
