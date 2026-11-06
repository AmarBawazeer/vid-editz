"""Final deliverable, only when the user asks for an export: render the reel's built timeline as it stands (every enabled
track; the Safe zone track stays off) to videos/<reel>/export/<name>.mp4 (H.264 1080x1920 30 fps ~22 Mbps + AAC 320k),
then a "_loud" copy with the video stream copied and the audio normalised to -14 LUFS / -1 dBTP (two-pass loudnorm).
Reels voice sits around -21 LUFS on the timeline, which plays quiet on Instagram; send the _loud copy.
python -X utf8 scripts/export_reel.py videos/<reel> [name]          (Resolve open on the project)"""
import json, os, re, subprocess, sys, time
from reel import Reel
from resolve_api import connect, timelines

reel = Reel(sys.argv[1])
name = sys.argv[2] if len(sys.argv) > 2 else reel["timeline"] + "_final"
out_dir = reel.path("export")
os.makedirs(out_dir, exist_ok=True)
mp4 = os.path.join(out_dir, name + ".mp4")
if os.path.exists(mp4):
    sys.exit(f"{mp4} exists: pass a new name (e.g. {name}_v2)")
r, p, _ = connect(reel["project"])
tl = timelines(p)[reel["timeline"]]
p.SetCurrentTimeline(tl)
p.SetCurrentRenderFormatAndCodec("mp4", "H264")
p.SetRenderSettings({"SelectAllFrames": True, "TargetDir": out_dir, "CustomName": name, "ExportVideo": True, "ExportAudio": True,
                     "FormatWidth": 1080, "FormatHeight": 1920, "FrameRate": reel.fps})
job = p.AddRenderJob()
t0 = time.time()
p.StartRendering(job)
while p.IsRenderingInProgress():
    time.sleep(3)
print("render", p.GetRenderJobStatus(job), f"{time.time() - t0:.0f}s")
p.DeleteRenderJob(job)

# louder copy: measure, then a linear second pass (loudnorm falls back to light limiting if the peaks need it)
log = subprocess.run(["ffmpeg", "-hide_banner", "-i", mp4, "-af", "loudnorm=I=-14:TP=-1:LRA=11:print_format=json", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
m = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", log).group(0))
af = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:"
      f"measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,aresample=48000")
loud = os.path.join(out_dir, name + "_loud.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-map", "0:v:0", "-map", "0:a:0", "-c:v", "copy", "-af", af,
                "-c:a", "aac", "-b:a", "320k", "-movflags", "+faststart", loud], check=True)
print(f"wrote {mp4} (voice {m['input_i']} LUFS) and {loud} (-14 LUFS)")
