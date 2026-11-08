# Reel 12: Tranquil by Felix ("tranquil ki kahani")

- Footage IMG_0004.MOV (md5 in footage/MD5SUMS.txt, untouched). The user cut it in Resolve project "tranquil ki kahani" as Timeline 1 (1356 f, 45.2 s, Smooth Cuts + their adjustment-clip grade). Look: YAVG 157 / SAT 17 / U 122 / V 136 (renders/ref_timeline1.mov), left as is.
- Transcript: transcript/tl_words.json (Whisper) + head_words.json (0-7.5 s: Whisper hid "Tranquil by Felix ... 4 plots, 33.3 lakh" inside one long word) + gap_words.json (31.5-45.2 s, Whisper stopped at 32 s). Price "33.3 lakh" heard identically in 3 passes and confirmed by the user's script (2026-10-23).
- Seated desk shot: face y≈780-1020, gold FELIX sign y 500-700 → pop-ups live in y 290-770 on a dark radial glow (0.88).
- Timeline Tranquil_v1 (Timeline 1 untouched): SRT EN (15 cues, appended first) · V1 Timeline 1 nested (+A1 voice) · V2 B-roll A / V3 B-roll B (work/make_broll_dissolves.py: fields 163, red-earth machinery 620, engineers w/ plans 725 (V3), garden house 880, Indian house construction 967 (V3), aerial site 1102; CDL slope WB on fields / house / construction) · V4 popups_v1.mov (videos/tranquil-popups: ARCHITECT'S BLUEPRINT language: drafted letters, dimension lines, farmhouse sketch, plot tiles, ruler, floor plans, growth chart, target) · V5 logo 0-1348 · V6 outro_fadein_v1 1348-1516 · A2-A5 59 SFX (work/make_audio.py: pencil/paper drafting SFX). No music.

## v2 (2026-10-23, user: use my clips as B-roll, show OUR project on land shots, graphics/outro/thumbnail in the Tranquil logo style)
- User footage IMG_4346 (Abid + team walking the boundary) / IMG_4350 (plot pan, team on site): iPhone HLG 4K portrait → work/make_broll_v2.py (zscale+mobius tonemap + warm/contrast grade). Replaced fields 163 → bx_boundary_v2, machinery 620 → bx_land_pan_v2, engineers 725 (V3) → bx_team_site_v2, aerial site 1102 → bx_trees_v2. Stock house 880 + house construction 967 kept (future home / other buyers, not the land).
- Pop-ups → popups_v2.mov in the TRANQUIL language (videos/tranquil-popups/index.html; blueprint v1 kept in work/index_blueprint_v1.html): Playfair Display caps, italic serif, dot-ended rules, logo lotus/wordmark crops in assets/brand (white + _brown tints).
- Outro → videos/tranquil-outro (outro_tranquil_v1.mov): Felix end card + brown Tranquil logo building above Abid's signature, 8-frame alpha fade-in.
- SFX → audio_v2/t12b_* (work/make_audio_v2.py): chimes, light sweeps, soft whooshes, softened hits; same cue times.
- Cover → videos/tranquil-cover/renders/tranquil_cover_v2_* (Tranquil logo title over the project land, presenter cutout). v1 cover + index kept in work/v1.

## v3 (2026-10-23, user: all earlier B-roll was the wrong place, not Tranquil; use the new site clips, barely graded; make a clip from the house render)
- IMG_4346 / IMG_4350 are NOT Tranquil (wrong place): never use them for this project. All stock + v2 B-roll removed from the timeline and the "Stock B-roll" bin (files kept on disk).
- New Tranquil footage: IMG_6294-6301 = DJI drone exports 832x464 landscape (6297 rotates at 6.3 s), IMG_6439 + WhatsApp 8.10.47 PM = portrait phone clips (pillars/palms, crew on the paver grid). broll/tranquil_house_render.png = the user's house render.
- work/make_broll_v3.py: landscape → sharp 2.3x band (1060 px, feathered) over a gblur'd copy; portrait full frame; light eq only (contrast 1.06, sat 1.10).
  163 land reveal (6301 @1.0) · 620 roadwork (6299 @0.5) · 725 V3 crew on grid (WhatsApp @17.4) · 880 house render pan → door · 967 V3 built farmhouse (6300 @135.4) · 1102 paved grid (6298 @17.5). Bin "Tranquil site B-roll".
- Cover v3: background swapped to an IMG_6298 frame (renders/tranquil_cover_v3_*). v2 used IMG_4350 (wrong place).
