"""Transcribe one 16 kHz WAV with WhisperX large-v3 + word alignment: transcribe_file.py <in.wav> <out.json> [lang].
Skips if <out.json> exists (never transcribe the same footage twice)."""
import json, os, sys
os.environ.setdefault("PYTHONUTF8", "1"); os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS", "1")
wav, out = sys.argv[1], sys.argv[2]
lang = sys.argv[3] if len(sys.argv) > 3 else None
if os.path.exists(out):
    sys.exit(f"{out} exists; not transcribing again")
import whisperx
dev, ct = "cpu", "int8"
snap = os.path.expanduser("~/.cache/huggingface/hub/models--Systran--faster-whisper-large-v3/snapshots/edaa852ec7e145841d8ffdb056a99866b5f0a478")
audio = whisperx.load_audio(wav)
model = whisperx.load_model(snap if os.path.exists(os.path.join(snap, "model.bin")) else "large-v3", dev, compute_type=ct, language=lang)
res = model.transcribe(audio, batch_size=8)
lang = res["language"]; print("language:", lang)
am, meta = whisperx.load_align_model(language_code=lang, device=dev)
res = whisperx.align(res["segments"], am, meta, audio, dev, return_char_alignments=False)
words = [w for s in res["segments"] for w in s.get("words", [])]
json.dump({"language": lang, "segments": [{k: s[k] for k in ("start", "end", "text")} for s in res["segments"]],
           "words": words}, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print("segments:", len(res["segments"]), "words:", len(words))
