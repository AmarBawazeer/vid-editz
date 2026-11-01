"""Stop a dark chair flickering in and out of the cutout: u2net keeps a black office chair in only some frames, so it flickers
over anything placed behind the speaker. Inside the zone you mark, everything dark counts as foreground: alpha = max(u2net, luma key).
Measure the zone on a gridded frame first.
$VPY -X utf8 scripts/chair_fix.py work/graded.mov renders/cutout_v1.mov renders/cutout_v2.mov '[[150,1560],[150,960],[230,905],[520,895],[520,1560]]' [dark=70] [wall=95]
Pixels with luma <= dark are always kept, >= wall never added. Several polygons: pass more JSON lists before the numbers."""
import json, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

graded, cutout, out = sys.argv[1:4]
polys = [json.loads(a) for a in sys.argv[4:] if a.startswith("[")]
nums = [float(a) for a in sys.argv[4:] if not a.startswith("[")]
dark, wall = (nums + [70, 95][len(nums):])[:2]
W, H = 1080, 1920
zone = Image.new("L", (W, H), 0)
d = ImageDraw.Draw(zone)
for p in polys:
    d.polygon([tuple(q) for q in p], fill=255)
zone = np.asarray(zone.filter(ImageFilter.GaussianBlur(12)), np.float32) / 255

rgb = subprocess.Popen(["ffmpeg", "-v", "error", "-i", graded, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
alp = subprocess.Popen(["ffmpeg", "-v", "error", "-i", cutout, "-vf", "alphaextract", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", "30", "-i", "-",
                        "-c:v", "prores_ks", "-profile:v", "4444", "-pix_fmt", "yuva444p10le", out], stdin=subprocess.PIPE)
n = 0
while True:
    f = rgb.stdout.read(W * H * 3); a = alp.stdout.read(W * H)
    if len(f) < W * H * 3 or len(a) < W * H:
        break
    f = np.frombuffer(f, np.uint8).reshape(H, W, 3); a = np.frombuffer(a, np.uint8).reshape(H, W).astype(np.float32) / 255
    luma = f @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    key = np.clip((wall - luma) / (wall - dark), 0, 1)
    key = np.asarray(Image.fromarray((key * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255
    a2 = np.maximum(a, key * zone)
    enc.stdin.write(np.dstack([f, (a2 * 255 + .5).astype(np.uint8)]).tobytes())
    n += 1
enc.stdin.close(); enc.wait()
print("frames", n, "->", out)
