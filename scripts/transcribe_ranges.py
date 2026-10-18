"""Re-transcribe ranges Whisper skipped: transcribe_ranges.py <in16k.wav> <out.json> <lang> a-b [a-b ...]
(a, b in seconds). Whisper large-v3 drops whole stretches on some clips: compare the speech envelope
(scripts/envelope.py) with the transcript coverage and pass the gaps here. Word times are absolute."""
import json, os, sys
wav, out, lang, ranges = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
import whisperx
snap = os.path.expanduser("~/.cache/huggingface/hub/models--Systran--faster-whisper-large-v3/snapshots/edaa852ec7e145841d8ffdb056a99866b5f0a478")
audio = whisperx.load_audio(wav)
model = whisperx.load_model(snap, "cpu", compute_type="int8", language=lang)
am, meta = whisperx.load_align_model(language_code=lang, device="cpu")
res = {}
for r in ranges:
    a, b = map(float, r.split("-"))
    seg = audio[int(a * 16000): int(b * 16000)]
    t = model.transcribe(seg, batch_size=8, language=lang)
    t = whisperx.align(t["segments"], am, meta, seg, "cpu", return_char_alignments=False)
    ws = [dict(w, start=round(w["start"] + a, 3), end=round(w["end"] + a, 3)) for s in t["segments"] for w in s.get("words", []) if "start" in w]
    res[r] = {"text": " ".join(s["text"].strip() for s in t["segments"]), "words": ws}
    print(r, res[r]["text"], flush=True)
json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
