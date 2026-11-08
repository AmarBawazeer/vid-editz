import sys, json, wave, numpy as np, os
from faster_whisper import WhisperModel
wav, out = sys.argv[1], sys.argv[2]; R = sys.argv[3:]
snap = os.path.expanduser("~/.cache/huggingface/hub/models--Systran--faster-whisper-large-v3/snapshots/edaa852ec7e145841d8ffdb056a99866b5f0a478")
wf = wave.open(wav); a = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
m = WhisperModel(snap, device="cpu", compute_type="int8")
res = {}
for r in R:
    s, e = map(float, r.split('-'))
    segs, _ = m.transcribe(a[int(s*16000):int(e*16000)], language="ur", word_timestamps=True, beam_size=5, condition_on_previous_text=False)
    W = []
    for sg in segs:
        print(f"[{r}] {sg.start+s:6.2f}-{sg.end+s:6.2f} {sg.text.strip()}", flush=True)
        W += [{"word": w.word.strip(), "start": round(w.start+s, 3), "end": round(w.end+s, 3)} for w in sg.words]
    res[r] = W
json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
