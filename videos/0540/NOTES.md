# Reel 0540 "Sales ki job" (IMG_0540, standing shot by the window, Felix office), 2026-11-12

- Project "0540" (the user's empty project, default Rec.709 managed). Raw clip + post caption only, so the cut is mine.
- User: "do the same thing as the last one (0534), **don't touch the colour grading**, make the motion graphics more cinematic", then
  mid-build: "**the video is supposed to be very tight, zero pauses**".
- NO colour work anywhere: no CDL on footage, Camera or B-roll (0534's cine_look.py was NOT used). The Grade track is empty for the user's own
  Adjustment Clip. Still on, as in 0534's final state: Bottom vignette (v6 picture) and Film grain (Overlay 55) on their own tracks; delete either to drop it.
- Source: IMG_0540.MOV (4K HEVC, Rec.709, untouched) -> work/IMG_0540_cfr30_v1.mov (CFR 30 ProRes LT 2160x3840 + cleaned voice, -14 LUFS).
- Transcript: work/words_raw.json + work/ranges.json (Whisper skipped 24.4-30.6, 38.7-44.6 and 52.8-55.6 s). The clip opens with an English line that
  is not in the post caption ("a good sales executive cannot be a good sales manager, ... a good business owner"): kept. Fluffed take 37.8-44.5 s cut.

## Cut (work/plan.json, work/build_cut.py -> "Timeline 1"): zero pauses
16 pieces, every pause >= 0.23 s removed (2 frames of air left each side); the longest gap left in the speech is under 0.28 s.
1298 f (43.3 s). Cuts at 137 / 213 / 386 / 475 / 518 / 554 / 648 / 790 / 869 / 918 / 979 / 1079 / 1131 / 1161 / 1244.
The last piece runs 12 f past the last word so the outro has something to dissolve over.

## Tracks ("0540 Edit", work/build_0540.py)
Footage (plain pieces) · Camera (work/make_camera.py: slow push per piece about the face; crash zoom + blur through cuts 213, 790, 979; the other
visible cuts 137, 386, 648, 918, 1079, 1244 are hard punch changes 1.0 <-> 1.15) · B-roll A / B (7 new Pexels clips, 8 f dissolves, cuts 475, 518,
554, 869, 1131, 1161 sit inside their opaque stretches; `make_broll.py --check`) · Behind text + Cutout (see below) · Grade (EMPTY) ·
Bottom vignette · Film grain · Pop-ups (popups_v3, 11 clips split at quiet frames) · Logo · Outro 1282-1449 · Safe zone (off).
A1 voice · SFX transitions · SFX graphics (work/sfx_0540.py: air whooshes, low impacts on SALES, "say no?", "Targets", "failure", "Overshoot",
"Sales earns it", "36"). No music (no link supplied). No captions track: every line is carried by a pop-up.

## Graphics (work/gen_gfx.py): the "cinematic" set
- House look unchanged (white Fraunces + black outline, gold italic key words, layered letter shadow, no plate).
- New motion: per-word focus pull (blur -> sharp, staggered), slow push-in drift on every hold, anamorphic gold streak on hero beats,
  one glint on the gold line, blur-out exits. No bounces.
- Depth: giant "SALES" (frames 6-110) and giant "36" (1244-end) sit BEHIND him. `Behind text` track = renders/behind_v4.mov, `Cutout` track =
  him cut out of the same Camera clip (work/make_cutout.py, hyperframes remove-background). If a Camera clip is changed, redo its cutout.
- Pop-up band y 246-560 (hair starts y ~620-690). Type may move on the cuts hidden under B-roll; never within 6 f of a visible cut.

## Deliverables
- QA render: work/resolve_check_v2.mp4 (-13.9 LUFS). Cover: cover_v2_1080x1920.png + cover_v2_grid_1080x1440.png (work/cover.py = 0534's final
  cover design; master frame 1690; Roman Urdu headline "Sales ki job kyun nahi karte?"). Post caption: post_caption.txt (medium form).
- Salary B-roll (8134703) shows dollar notes: Pexels had no unused rupee clip. Swap it if that bothers the client.

## After the first look (user, 2026-11-12)
- The user is editing "0540 Edit" themselves: 13 frames trimmed around frame 376 (everything after shifted, outro now at 1269, footage ends 1285),
  their own Adjustment Clip on "Video 3", the Bottom vignette / Grade / Safe zone tracks and the handshake B-roll removed.
  Do NOT re-run build_0540.py; patch by track name (work/add_music.py is the pattern).
- Music: "check my music library, add whatever you think is best, keep the voices in the songs to zero". Library = the Windows Music folder.
  Picked Flawed Mangoes "Dramamine" (fully instrumental guitar build; Hans Zimmer "Time" was already used on 0534). Track "Music" =
  audio/r0540_music_v2.wav (work/music_0540.py): song 102.4-150.3 s, -31 LUFS under the voice, 0.9 s swell to -15 LUFS as the outro dissolves in
  (42.6 s), fade-out with the end card. Mix check work/resolve_check_v4.mp4: spoken part -13.7 LUFS, outro -15.8 LUFS, peak -0.9 dBFS.
- Music v3 (user: "use something else, something to hook the people, and fast"): ATC "All Around the World" instrumental, beat drops on frame 0
  (audio/r0540_music_v3.wav). The swap replaced the user's two split Dramamine pieces, and my check render interrupted their session
  ("bruh wait wtf", render cancelled at 50 %): ASK before rendering or replacing clips while the user is working in Resolve.
- Cover v3 (user: "use the new color grading for the cover"): cover_v3_*.png = cover v2 with the user's grade on the picture. The grade was
  measured without touching Resolve (work/grade_fit.py: graded check render vs the ungraded Camera clip, frames 112-130, cubic RGB fit,
  RMS error ~1.5/255; it darkens the picture by ~34/255). Re-run grade_fit.py on a fresh render if the user changes the grade again.
