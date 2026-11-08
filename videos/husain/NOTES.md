# Reel 15 "Husain" (generosity, IMG_0081), 2026-10-26

- The user cut IMG_0081 (48.6 s, HLG portrait, standing full-length in the Felix office) into compound `husain` on Timeline 1
  (994 f, 33.13 s @30) in their own project "husain". Timeline 1 untouched. Head y ≈ 410-660, shirt y ≈ 680-1180.
  Look as delivered: YAVG ~143 / YLOW ~61 / SAT ~13, left as is (work/compound_v1.mov).
- User brief: emotional, theme = generosity / Hussain Mansuri. B-roll ONLY from the supplied `husainbroll.mp4` (Hussain Mansuri
  gifting a scooter to a delivery rider on a bicycle) + a viral Hussain Mansuri video as the hook, plus graphics. Add virality.
- Transcript: work/words.json + work/ranges.json (Whisper skipped 15.9-27.0 s; re-transcribed by overlapping ranges).

## Script → English
1. (English) I am so impressed with Hussain Mansuri's social work.
2. He helps people from the heart, that's why his videos touch hearts.
3. Every person is different, and everyone has their own responsibilities.
4. So whatever you do, do it from the heart. That's how you succeed.
5. I can't become Hussain Mansuri, and neither can you. There's only one of him.
6. But if you become yourself, that's enough.
7. Never weigh success in money. Keep money secondary, and money comes to you.
8. Let's all do something that touches people's hearts. That's a person's greatest success.

## Timeline Husain_v1
- Subtitle `EN` (husain_EN.srt, 18 captions, 2-3 words, only where no pop-up is up). Style it once in the Inspector (TikTok Sans look).
- V1 compound in 7 pieces (same source, back to back): punch-ins 1.15 (AnchorPointY 420) on 312-440, 528-612, 711-810.
- V2/V3 B-roll (work/make_broll_dissolves.py, 8-f alpha dissolves + settle zoom, gamma 1.15 lift on the overcast scooter video):
  hook = viral Short mX_njzl0CRQ (148M views): baby laughing with the toy car 57.9 s → Husain cups the baby's face 50.55 s;
  then scooter video: unveiled 63.2 · hug 76.6 · rider cycling with his delivery bag 8.5 · Husain's hand on his shoulder 84.0 ·
  tears 80.0 · hand on heart 125.0 (top cropped: billboard slogan). Chained clips: the LOWER clip must not fade in where the clip
  above fades out (bx_reveal_v1 showed the presenter through the dissolve; v2 fixed).
- V4 popups_v3.mov (videos/husain-popups). v2 was STATIC per the 2026-10-26 rule; the user found it "very plain" and asked for animation. v3 language = WARM LIGHT / HEARTBEAT: words rise out of a blur with the speech, 148 MILLION counts up, heart words beat lub-dub (A5 heartbeat SFX on the pulses), gold light sweeps on key words, a gold brush underline draws under "from the heart", letter-by-letter YOURSELF / GREATEST, SUCCESS tips like a scale pan on "never weigh", exits drift up into a blur. Text: WHY DID 148 MILLION people watch
  this? (+ credit video: @hussainmansuri777) · He helps people from the heart · So whatever you do, DO IT from the heart ·
  I can't be him. Neither can you. ONLY ONE Hussain Mansuri · But if you become YOURSELF that's enough · Never weigh SUCCESS in
  money · That's a person's GREATEST SUCCESS.
- V5 Felix logo bug 0-986 (Zoom 0.3, Pan 150, Tilt 760) · V6 outro_fadein_v1.mov 986-1154 (8 f before the last word ends).
- A5 SFX 3 (pop-up beats): light sweep 1.8, lub-dub 4.15 / 11.85 / 32.35, chime on DO IT 12.95 (the 10.43 chime was removed). Deleting the old chime also silently removed 4 A3 SFX (reported unlinked!); re-added. Recount every track after any delete.
- A1 voice (compound) · A2 viral hook audio (music only, peak -30 dBFS; mute/delete when the song goes on) · A3/A4 13 SFX
  (work/make_audio.py: heartbeat under the hook, harp on the reveal, chimes on the heart lines, coins on "paison", light sweep on
  GREATEST SUCCESS, reverb whoosh into the outro). Unlinked. No music.
- Check render: renders/husain_v1_check.mov (pre-fix hook; the hook fix was verified with a frame capture). Integrated loudness
  of the whole render -23.6 LUFS (voice as the user mixed it; not normalised).
- Post caption: post_caption.txt.
