"""Bake music + SFX gain copies for Reel 08 (genz). Resolve 21.0 can't set clip volume via the API.
SFX rows: name, record time (s), source file, source in (s), duration (s), target peak dBFS.
Music: "It's A Cool Thing" (Mixkit 1164) in two clips: A stops dead on "nahi" (NOPE + vinyl scratch),
B picks up from the same song position when the meter shoots back to "useful again" and runs under the outro."""
import json, subprocess, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SFX = ROOT / "assets/stock/sfx"
R = ROOT / "videos/genz"
OUT = R / "audio"
OUT.mkdir(exist_ok=True)

def peak(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.search(r"max_volume: ([-\d.]+)", r.stderr).group(1))

def lufs(args):
    r = subprocess.run(["ffmpeg", "-v", "info", *args, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s+([-\d.]+) LUFS", r.stderr)[-1])

sfx = [
    ("g08_genz_pop", 0.04, "explainer-pops-whoosh_mixkit-3005.mp3", 0.0, 0.6, -14),
    ("g08_india_pop", 1.48, "message-pop-alert_mixkit-2354.mp3", 0.0, 0.4, -16),
    ("g08_genz2_pop", 2.98, "long-pop_mixkit-2358.mp3", 0.0, 0.5, -16),
    ("g08_home_pop", 3.70, "message-pop-alert_mixkit-2354.mp3", 0.0, 0.4, -15),
    ("g08_office_pop", 4.50, "message-pop-alert_mixkit-2354.mp3", 0.0, 0.4, -15),
    ("g08_full_ding", 6.78, "positive-notification_mixkit-951.mp3", 0.0, 1.0, -15),
    ("g08_nope_scratch", 8.56, "vinyl-stop-scratch_mixkit-704.mp3", 0.0, 1.0, -12),
    ("g08_nope_glitch", 8.76, "virtual-quick-glitch_mixkit-2946.mp3", 0.0, 0.5, -17),
    ("g08_again_tone", 10.20, "correct-answer-tone_mixkit-2870.mp3", 0.0, 1.0, -15),
    ("g08_confetti", 10.52, "cartoon-bubbles-pop_mixkit-729.mp3", 0.0, 0.8, -18),
    ("g08_q_pop", 12.02, "long-pop_mixkit-2358.mp3", 0.0, 0.5, -17),
    ("g08_typing", 12.38, "typing-smartphone_mixkit-1395.mp3", 0.0, 0.65, -18),
    ("g08_send_pop", 12.98, "message-pop-alert_mixkit-2354.mp3", 0.0, 0.4, -16),
    ("g08_outro_whoosh", 13.10, "whoosh_mixkit-1490.mp3", 0.30, 1.20, -14),
]
plan = {"sfx": []}
for name, rec, f, ss, dur, tgt in sfx:
    src = ["-ss", str(ss), "-t", str(dur), "-i", str(SFX / f)]
    g = tgt - peak(src)
    fo = min(0.4, dur / 3)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *src, "-af",
                    f"volume={g:.2f}dB,afade=t=in:d=0.01,afade=t=out:st={dur - fo:.3f}:d={fo:.3f}",
                    "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(OUT / f"{name}.wav")], check=True)
    plan["sfx"].append({"name": name, "record_s": rec})
    print(f"{name} @ {rec}s: gain {g:+.1f} dB")

VOICE = lufs(["-i", str(R / "renders/ref_compound.mp4"), "-vn"])
MUS = ROOT / "assets/stock/music/its-a-cool-thing_mixkit-1164.mp3"
A_END, B_START, OUTRO_IN, END = 8.62, 10.22, 13.40, 565 / 30  # record seconds; outro card ends at frame 565
m = lufs(["-t", "18", "-i", str(MUS)])
g = (VOICE - 15) - m
lift = 8  # no voice under the Felix outro, so the bed comes up
# A: 0 -> 8.62, a 40 ms stop right on the scratch
subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", f"{A_END:.3f}", "-i", str(MUS), "-af",
                f"volume={g:.2f}dB,afade=t=in:d=0.05,afade=t=out:st={A_END - 0.04:.3f}:d=0.04",
                "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(OUT / "g08_music_a.wav")], check=True)
# B: resumes from the song position where A stopped, kicks in hard, lifts under the outro, fades out
bdur = END - B_START
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{A_END:.3f}", "-t", f"{bdur:.3f}", "-i", str(MUS), "-af",
                f"volume={g:.2f}dB,volume='if(gte(t,{OUTRO_IN - B_START:.3f}),{10 ** (lift / 20):.3f},1)':eval=frame,"
                f"afade=t=in:d=0.02,afade=t=out:st={bdur - 1.2:.3f}:d=1.2",
                "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(OUT / "g08_music_b.wav")], check=True)
plan["music"] = [{"name": "g08_music_a", "record_s": 0.0}, {"name": "g08_music_b", "record_s": B_START}]
json.dump(plan, open(R / "work/audio_plan.json", "w"), indent=1)
print(f"voice {VOICE} LUFS, music {m} LUFS -> gain {g:+.1f} dB (outro +{lift} dB)")
