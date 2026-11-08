"""Flatten the footage of a Resolve timeline into a preview reference: the source range of every clip on one video track,
concatenated at the timeline fps (gaps become black/silence), 1080x1920. Writes <out_dir>/ref_full.mp4 (for
preview_reel.py and frame grabs, ungraded) and <out_dir>/ref16k.wav (for transcribe_file.py: Whisper word times are
then timeline times). python -X utf8 scripts/resolve_ref.py <out_dir> [timeline] [track name]
Default: the current timeline and its lowest video track that has clips."""
import os, subprocess, sys
from resolve_api import connect, timelines

r, p, _ = connect()
out_dir = sys.argv[1]
tl = timelines(p)[sys.argv[2]] if len(sys.argv) > 2 else p.GetCurrentTimeline()
fps = round(float(p.GetSetting("timelineFrameRate")))
names = {tl.GetTrackName("video", i): i for i in range(1, tl.GetTrackCount("video") + 1)}
if len(sys.argv) > 3:
    ti = names[sys.argv[3]]
else:
    ti = next(i for i in range(1, tl.GetTrackCount("video") + 1) if tl.GetItemListInTrack("video", i))
t0 = tl.GetStartFrame()
os.makedirs(out_dir, exist_ok=True)

ins, parts, pos = [], [], 0      # parts: (video input index, audio input index) per piece


def add(*args):
    ins.extend(args)
    return ins.count("-i") - 1


for x in sorted(tl.GetItemListInTrack("video", ti), key=lambda x: x.GetStart()):
    mpi = x.GetMediaPoolItem()
    if mpi is None:            # compound/adjustment clips have no file
        print("skipping", x.GetName()); continue
    start, n = x.GetStart() - t0, x.GetDuration()
    if start > pos:
        gap = f"{(start - pos) / fps:.4f}"
        parts.append((add("-f", "lavfi", "-t", gap, "-i", f"color=black:s=1080x1920:r={fps}"),
                      add("-f", "lavfi", "-t", gap, "-i", "anullsrc=r=48000:cl=stereo")))
    src_fps = float(mpi.GetClipProperty("FPS") or fps)
    k = add("-ss", f"{x.GetLeftOffset() / src_fps:.4f}", "-t", f"{n / fps:.4f}", "-i", mpi.GetClipProperty("File Path"))
    parts.append((k, k))
    print(f"{start:6d} +{n:5d}  {x.GetName()}  src {x.GetLeftOffset()}")
    pos = start + n

fc = []
for j, (v, a) in enumerate(parts):
    fc.append(f"[{v}:v]scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:-1:-1,fps={fps},setsar=1,format=yuv420p[v{j}]")
    fc.append(f"[{a}:a]aresample=48000,aformat=channel_layouts=stereo[a{j}]")
fc.append("".join(f"[v{j}][a{j}]" for j in range(len(parts))) + f"concat=n={len(parts)}:v=1:a=1[v][a]")
fcf = os.path.join(out_dir, "ref_fc.txt")
open(fcf, "w").write(";\n".join(fc))
ref = os.path.join(out_dir, "ref_full.mp4")
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-/filter_complex", fcf, "-map", "[v]", "-map", "[a]", "-c:v", "libx264",
                "-crf", "20", "-preset", "veryfast", "-c:a", "aac", "-b:a", "192k", ref], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", ref, "-ac", "1", "-ar", "16000", os.path.join(out_dir, "ref16k.wav")], check=True)
print(f"wrote {ref} ({pos} frames) + ref16k.wav")
