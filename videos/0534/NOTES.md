# Reel 0534 "Merit / business needs a heart" (IMG_0534, Felix office sofa shot), 2026-11-12

- Project "0534" (the user's empty project, default Rec.709 managed, no Adjustment Clip). Raw clip + script only, so the cut is mine.
- User asked mid-build: "keep the edit cinematic like Higgsfield vids". That is what the Camera / Cine tracks and the CDL look are for.
- Source: IMG_0534.MOV (4K HEVC, VFR, untouched) -> work/IMG_0534_cfr30_v1.mov (CFR 30 ProRes LT 2160x3840 + cleaned voice, -14 LUFS).
- Transcript: work/words_raw.json (Whisper skipped 19-24 s and 38-44 s) + work/ranges.json (every phrase by range; matches the script).

## Cut (work/plan.json, work/build_cut.py -> "Timeline 1")
8 pieces, source frames @30: A 106-330 · B 339-415 · C 431-570 · D 581-712 · E 723-811 · F 826-1021 · G 1031-1186 · H 1203-1323.
Footage 1128 f (37.6 s). Cuts at 224 / 300 / 439 / 570 / 658 / 853 / 1008. Pauses >= 0.47 s removed.

## Tracks ("0534 Edit", work/build_0534.py)
Footage (plain pieces) · Camera (work/make_camera.py: one clip per piece cut from the 4K master, slow dolly push z0->z1 about the face,
crash zoom + radial blur through cuts 224, 300, 439, 570, 1008; delete a Camera clip to fall back to the plain piece) ·
B-roll A (boss 62-170, interview handshake 318-398, grinder 500-563, bike workshop 644-742, rupees 839-915) · B-roll B (shut outlet 730-790) ·
Grade (EMPTY: an Adjustment Clip goes here) · Cine vignette (cine_vignette_v2, alpha) · Film grain (120 f loop x10, Composite = Overlay, opacity 55) ·
Pop-ups (popups_v2, 9 clips; the rise now also racks focus blur -> sharp) · Captions (4 cues) · Logo (1128 f) · Outro 1112-1279 · Safe zone (off).
A1 voice · SFX transitions · SFX graphics (work/sfx_0534.py: air whooshes + low cinematic impacts on the hook, "cruel", "shut down", "wasted", close). No music.
- Cuts 658 and 853 sit inside opaque B-roll (bike workshop, rupees); `make_broll.py --check` prints OK.
- B-roll: 6 new Pexels clips (7640080, 5438947, 39909407, 34953288, 7320657, 15534764), logged in SOURCES.tsv, 8 f dissolves, linear push-in 1.0 -> 1.10.
  Pexels has no real Indian EV-scooter showroom clip (only kick scooters): the motorcycle workshop stands in for "EV bike companies".
- Look (work/cine_look.py, CDL on node 1 of every Footage / Camera / B-roll clip; `reset` undoes it): slope 1.04/1.01/0.98,
  offset -0.060/-0.056/-0.046, power 1.14, sat 1.06. The dark bike workshop clip got a lighter CDL by hand.
- QA: work/resolve_check_v2.mp4 (rendered before the workshop clip was lightened). Cover: work/cover_v3.py -> cover_v3_*.png (master frame 1100, presenter at 0.8 scale over an extended blurred wall: v1 was "too zoomed in on his face"). Post caption is the SHORT form (user rule 2026-11-12). Post caption: post_caption.txt.

## Changes after the first look (user, 2026-11-12)
- "Don't vignette it, just bottom scrim it so the belly is hidden", for the whole edit AND the cover: the Cine vignette track is now
  "Bottom scrim" (renders/bottom_scrim_v4.mov: clear above y 1190, 0.93 black from y 1570 down; work/swap_scrim.py). Cover = cover_v4_*.png
  (work/cover_v4.py: no vignette, scrim from y 1230). QA: work/resolve_check_v3.mp4.
- The user is editing "0534 Edit" themselves: a new "Video 3" track with one clip sits above Camera, and the empty Grade and Safe zone tracks
  are gone. Do NOT re-run build_0534.py (it finds tracks by name and would add them back on top); patch by track name like swap_scrim.py.
- Later the same day: "the bottom scrim is a bit too much, I liked the vignette for the bottom half, just don't do it to the top" -> the track is
  now "Bottom vignette" (renders/bottom_vignette_v5.mov = the v2 vignette faded out above y 900-1280; `swap_scrim.py <file> "<track name>"`). QA: work/resolve_check_v4.mp4.
- Cover is now cover_v5_*.png (work/cover_v5.py): the user wanted plain English ("Business needs a heart" -> "Do business with heart."), NO bottom
  scrim on the cover, and a different, sharper picture: master frame 566 used whole, as shot (no cutout, blur, vignette or scrim).
- FINAL cover = cover_v7_*.png (work/cover_v7.py). v5 (plain uncut frame, English headline) was wrong: the user wanted the designed cover kept
  (cutout over the darkened wall WITH its vignette, label + tagline) and only (a) the headline in Hindi/Urdu, in Roman letters, their words:
  "Business dil se karo.", (b) no bottom scrim, (c) a sharper picture (master frame 566, used at its native size).
- Last round: "add more vignette in the video ... in the bottom" + "add a little subtle bottom scrim to the video and cover":
  video track "Bottom vignette" = renders/bottom_vignette_v6.mov (stronger, still nothing above y 860, extra weight along the bottom edge;
  QA work/resolve_check_v5.mp4). FINAL cover = cover_v8_*.png (work/cover_v8.py = v7 + a light bottom scrim, max 59 % from y 1380 down).
- Music (user supplied the file): Hans Zimmer "Time" on audio track "Music" (audio/r0534_music_v1.wav, work/music_0534.py + add_music.py).
  Song 145.70-188.33 s; its big hit at 183.15 s lands at 37.45 s as the outro dissolves in. Under the voice the bed is at -31 LUFS
  (17 dB under), it swells over 0.9 s to -15 LUFS for the outro and fades out over the last 1.6 s. Mix check (work/resolve_check_v6.mp4):
  spoken part -13.9 LUFS (was -14.0 without music), outro -15.9 LUFS, peak -1.0 dBFS.
