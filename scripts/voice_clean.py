"""Clean + level a talking-head voice: voice_clean.py <source.mov> <plan.json> <out.wav>
Chain: highpass, light denoise, small EQ, gentle compression. Gain is set so the KEPT pieces
(plan["pieces"], source frames at plan["fps"]) hit -14 LUFS, then a limiter. Output is the full-length
file (48 kHz, 24-bit) so Resolve cuts it with the same source frames as the video."""
import json, re, subprocess, sys
src, plan_path, out = sys.argv[1:4]
plan = json.load(open(plan_path)); fps = plan["fps"]
chain = ("highpass=f=75,afftdn=nr=10:nf=-50:tn=1,equalizer=f=250:t=q:w=1.2:g=-1.5,"
         "equalizer=f=4000:t=q:w=1.5:g=1.5,acompressor=threshold=-20dB:ratio=2.5:attack=15:release=160:makeup=1")
tmp = out + ".pre.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vn", "-af", chain + ",aresample=48000", "-ac", "2", "-c:a", "pcm_f32le", tmp], check=True)
P = plan["pieces"]
fc = "".join(f"[0:a]atrim={p['src_in']/fps}:{p['src_out']/fps},asetpts=N/SR/TB[a{i}];" for i, p in enumerate(P))
fc += "".join(f"[a{i}]" for i in range(len(P))) + f"concat=n={len(P)}:v=0:a=1,ebur128=peak=true"
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-filter_complex", fc, "-f", "null", "-"], capture_output=True, text=True).stderr
I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", log)[-1]); gain = -14.0 - I
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"volume={gain:.2f}dB,alimiter=limit=0.84:attack=3:release=60:level=disabled",
                "-c:a", "pcm_s24le", out], check=True)
import os; os.remove(tmp)
print(f"kept speech {I:.1f} LUFS -> gain {gain:+.2f} dB -> {out}")
