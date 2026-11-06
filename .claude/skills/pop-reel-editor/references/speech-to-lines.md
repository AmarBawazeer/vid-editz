# Speech to on-screen lines

Use when the speech is not in the language of the on-screen text. The notes below are for Hindi, Urdu and Hinglish to English; the method works for any pair.

1. **Transcribe with timings:** `transcribe_file.py <wav> <out.json> hi`. Force `hi` for Urdu speakers too: spoken Hindi and Urdu are close to the same language, and only the script differs. The transcript is only a timing guide; nobody sees it. Don't use Whisper's `translate` task: it loses word timings and translates woodenly.
2. **Translate phrase by phrase yourself:** natural, punchy English, not literal. Keep the meaning, the energy and the speaker's tone.
3. **Keep the terms the audience knows:** lakh, crore, local units, place names, project names. Write "₹25 lakh", not "2.5 million rupees". English words spoken in Hinglish stay as they are.
4. **Numbers and names must match the audio exactly.** If something is unclear, mark it `[??]` and ask. Whisper hides stutters and mishears numbers, and if a script and Whisper disagree, the script wins on wording.
5. **Check meaning against the transcript in context**, not word by word. If a sentence depends on what came before ("after that, the price..."), put the condition on screen too, or the number alone misleads.
6. **If you infer something the speaker didn't say** (a unit, say), tell the user.

Plain captions (an SRT subtitle track) are only for lines no pop-up covers. Never show a caption and a pop-up for the same line. 3-5 words per caption, one line, 0.7-2.5 s each, no full stop at the end.
