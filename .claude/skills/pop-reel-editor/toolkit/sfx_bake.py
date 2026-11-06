"""Bake the reel's audio from reel.json: one gain-adjusted WAV per SFX cue (its transient lands exactly on "hit") and
an optional music bed, plus <audio_dir>/plan.json for build_reel.py / preview_reel.py. Resolve can't set clip volume
via the API, so the level is baked in. Loudness = loudest 100 ms RMS in dBFS; the voice speaks at about -20, so
-38..-41 sits ~18-21 dB under it (the house level: soft, hero moments only).
Run with the whisperx venv python (numpy): $VPY -X utf8 scripts/sfx_bake.py videos/<reel>"""
import json, os, subprocess, sys
import numpy as np
from reel import Reel

SR = 48000


def load(f, a=0, b=None):
    cmd = ["ffmpeg", "-v", "error", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
    return x[int(a * SR): int(b * SR) if b else None]


def save(path, x):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s24le", path],
                   input=np.clip(x, -1, 1).astype(np.float32).tobytes(), check=True)


def rms100(x):
    w = SR // 10; m = len(x) // w * w
    return np.sqrt((x[:m].mean(1).reshape(-1, w) ** 2).mean(1)).max() if m else np.abs(x).max()


def main(reel):
    fps = reel.fps
    os.makedirs(reel.audio_dir, exist_ok=True)
    plan = []
    m = reel.get("music")
    if m:
        # trimmed bed, levelled with loudnorm, faded out over the last 1.5 s of the reel (it runs under the silent end card)
        # optional "rise": {"at": s, "dur": s, "db": dB} = after levelling, ramp the bed up from `at` (e.g. as the end card fades in)
        dur = reel.total / fps
        bed = os.path.join(reel.audio_dir, "music_bed.wav")
        rise = ""
        if m.get("rise"):
            at, d, g = m["rise"]["at"], m["rise"]["dur"], m["rise"]["db"]
            rise = f",volume='if(lt(t,{at}),1,pow(10,{g}/20*min(1,(t-{at})/{d})))':eval=frame"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(m.get("start", 0)), "-t", str(dur), "-i", reel.path(m["file"], "music"),
                        "-af", f"afade=t=in:d=0.15,loudnorm=I={m.get('lufs', -29)}:TP=-2:LRA=11{rise},afade=t=out:st={dur - 1.5}:d=1.5",
                        "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s24le", bed], check=True)
        plan.append({"name": "music_bed", "file": bed.replace("\\", "/"), "record": 0, "frames": reel.total, "track": "Music"})
        print(f"music_bed   {dur:.2f}s at {m.get('lufs', -29)} LUFS")
    for c in reel.get("sfx", []):
        a, b = (c.get("seg") or [0, None])
        x = load(reel.path(c["file"], "sfx"), a, b)
        pk = int(np.abs(x).max(1).argmax())
        # start on a frame boundary so the peak lands on `hit`; pad with silence for the sub-frame remainder
        start_f = int(np.floor((c["hit"] - pk / SR) * fps))
        pad = int(round((c["hit"] - start_f / fps) * SR)) - pk
        x = np.concatenate([np.zeros((max(pad, 0), 2), np.float32), x])
        n = len(x)
        fin = int(c.get("fade_in", 0) * SR)
        if fin: x[:fin] *= np.linspace(0, 1, fin)[:, None]
        fo = min(int(0.25 * SR), n // 3); x[n - fo:] *= np.linspace(1, 0, fo)[:, None]
        x *= 10 ** (c["db"] / 20) / (rms100(x) + 1e-9)
        path = os.path.join(reel.audio_dir, f"{c['name']}.wav")
        save(path, x)
        frames = int(np.ceil(n / SR * fps))
        peak = round(float(20 * np.log10(np.abs(x).max() + 1e-9)), 1)
        plan.append({"name": c["name"], "file": os.path.abspath(path).replace("\\", "/"), "record": start_f, "frames": frames,
                     "rms_db": c["db"], "peak_dbfs": peak})
        print(f"{c['name']:11s} record {start_f:5d} ({start_f / fps:5.2f}s) frames {frames:3d} loudness {c['db']} dB, peak {peak} dBFS")
    json.dump(plan, open(reel.plan_file, "w"), indent=1)
    print("wrote", reel.plan_file)


if __name__ == "__main__":
    main(Reel(sys.argv[1] if len(sys.argv) > 1 else "."))
