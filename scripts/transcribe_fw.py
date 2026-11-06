"""Fallback when Smart App Control blocks pandas (WhisperX align): faster-whisper large-v3 with word timestamps, no alignment model.
transcribe_fw.py <in.wav> <out.json> [lang]. Same output layout as transcribe_file.py. Run with the signed python.org Python:
PYTHONPATH=~/.cache/video-editor/whisperx-venv/Lib/site-packages ~/AppData/Local/Programs/Python/Python312/python.exe -X utf8 ..."""
import json, os, sys
wav, out = sys.argv[1], sys.argv[2]
lang = sys.argv[3] if len(sys.argv) > 3 else None
if os.path.exists(out):
    sys.exit(f"{out} exists; not transcribing again")
from faster_whisper import WhisperModel
snap = os.path.expanduser("~/.cache/huggingface/hub/models--Systran--faster-whisper-large-v3/snapshots/edaa852ec7e145841d8ffdb056a99866b5f0a478")
import wave, numpy as np
wf = wave.open(wav); audio = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32768
m = WhisperModel(snap, device="cpu", compute_type="int8")
segs, info = m.transcribe(audio, language=lang, word_timestamps=True, beam_size=5, vad_filter=False, condition_on_previous_text=False)
S, W = [], []
for s in segs:
    S.append({"start": round(s.start, 3), "end": round(s.end, 3), "text": s.text.strip()})
    W += [{"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3), "score": round(w.probability, 3)} for w in s.words]
    print(f"{s.start:6.2f}-{s.end:6.2f} {s.text.strip()}", flush=True)
json.dump({"language": info.language, "segments": S, "words": W}, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("segments:", len(S), "words:", len(W))
