# Reel 0424 "paddy" (IMG_0424, outdoor at a paddy-drying yard), 2026-11-06

- User's project "0424", their cut = Timeline 1 (2 pieces, 1227 f @30, untouched). Built on the new timeline **0424 Edit**.
- Brief: "professional, minimalistic, quick, simple"; then mid-build "add some brolls and motion graphics".
- Look left as shot (SDR bt709, YAVG ~131, SAT 18-24). Transcript: work/words.json + work/ranges*.json (Whisper skipped 15.9-23.3 s and mangled 26-30 s).

## Timeline 0424 Edit
- Subtitle `0424_EN.srt` (18 cues imported, 11 removed under the pop-ups → 7 left). Style it once in the Inspector (Geist, ivory, light outline).
- V1 Timeline 1 (nested) · V2/V3 B-roll A/B (work/make_broll.py, 8-f alpha dissolves + 1.07→1.0 settle):
  harvest drum-threshing 232 · mill machinery 503 · white rice falling 567 (V3) · rice cooker 695 (V3) · grain sacks 786 (V2, slowed 1.2x, v2) · farmer in harvested field 966 (V3, hides the jump cut at 985).
- V4 popups_v2.mov (videos/0424-popups, work/make_popups.py, editorial kit, sky band y 350-760):
  "Field notes / I love farming too, / but this sun…" 0.2-5.5 · "After the harvest / Dried. Milled. Husked. Stored." 15.3-22.9 synced to speech ·
  "Before it's ready to cook / 6 months / of storage." 26.1-32.6 · "Only those who farm / really know." 38.9→ outro.
- V5 Felix logo bug 0-1214 (Zoom 0.3 / Pan 150 / Tilt 760) · V6 outro_fadein_v1.mov 1206-1373.
- A1 voice · A2 outro whoosh 1200 · A3 r0424_popup_sfx.wav (one bed: whoosh, paper slide, 3 soft clicks, light sweep, slide, whoosh; peak -18.7 dBFS). No music.
- Cover: cover_1080x1920.png + cover_grid_1080x1440.png (work/cover.py, frame at 3.6 s). Post caption: post_caption.txt.
- Music (user, after the first build): "Acoustic Pop Folk" by SoundHills (https://youtu.be/82vEdgMZBJY, Pro Tunes copyright-safe), A4 `r0424_music_bed_v2.wav`, from 0 s, -27 dB (~15 dB under the voice at -24 LUFS), 0.6 s fade-in, 1.5 s fade-out to 40.9 s.
- The user then edited the timeline in Resolve themselves: blade at 875 on all tracks, trimmed harvest / pop-ups / SFX, removed the cooker B-roll, the Felix outro and the whoosh. The music was re-cut to their 1227-frame end. Don't undo their edits.
