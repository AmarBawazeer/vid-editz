# Reel 0562 "Thakna mana hai" (IMG_0562, seated at the desk, Felix office), 2026-11-15

- Project "0562" (created by me: nothing existed). Raw clip only, standing brief (REEL_WORKFLOW.md section 0a), scripts copied from 0554.
- User notes for this reel (2026-11-15):
  1. "You are zooming in on Abid too much, I was only asking you to cover up the cuts but the entire reel is zoomed in."
     -> the footage stays at NATIVE framing (scale 1.0) for the whole reel. No Camera track, no punch-ins, no slow pushes.
     The only zoom is an 11-frame crash zoom through each uncovered cut (peak 1.14, back to 1.0).
  2. "There is space below the person too, add motion graphics above Abid and below him too." -> two bands: TOP y 262-560, DESK y 1340-1600.
  3. "Try to be dynamic while staying professional." -> slams on hero lines, side-ins on the desk, strike-through, gold rules, growing bars.
  4. "No need for a vignette." -> no Bottom vignette track.
- Source: IMG_0562.MOV (4K HEVC, Rec.709, untouched) -> work/IMG_0562_cfr30_v1.mov (CFR 30 ProRes LT 2160x3840 + cleaned voice, -14 LUFS).
- Transcript: work/words_raw.json + work/ranges.json. Whisper skipped 31.5-39.9 s ("... 8 ghante kaam kar rahe hain to aap daily 12-15 ghante
  kaam karna, to results waise aate hain, warna average hi reh jaate hain zindagi bhar"), recovered by range. No fluffed takes.

## Cut (work/make_plan.py -> plan.json, work/build_cut.py -> "Timeline 1"): zero pauses
16 pieces, 1384 f (46.1 s) from 58.4 s raw. Cuts at 21 / 57 / 169 / 296 / 400 / 413 / 497 / 692 / 851 / 957 / 1023 / 1094 / 1147 / 1212 / 1279.

## Tracks ("0562 Edit", work/build_0562.py), bottom to top
Footage (plain pieces + voice) · Cut FX (work/make_zoomcut.py) · B-roll A · Face circle · Behind text · Cutout ·
**GRADE (Adjustment Clip: edit me)** · Film grain (Overlay 55) · Pop-ups (popups_v1, 15 clips) · Logo · Outro 1362-1529 · Safe zone (off).
A1 Voice · SFX transitions · SFX graphics (work/sfx_0562.py). No music, no captions track (every line is carried by a pop-up), no vignette.

- **Grade:** one CDL on the Adjustment Clip only: slope 1.02/1.0/0.985, offset -0.020/-0.019/-0.015, power 1.06, sat 1.05.
- **Cut FX:** crash zooms through cuts 21, 57, 169, 296, 497, 692, 851, 1094, 1147 (clips at cut - 5, zoom centred on his face from work/face.json).
  Cuts 400, 413 / 957, 1023 / 1212, 1279 sit inside opaque B-roll (`make_broll.py --check` prints OK).
- **B-roll:** 5 new Pexels clips (39058442 gym dumbbells, 7641378 man getting out of bed, 39514424 crowd on a crosswalk, 29582652 student under
  a lamp, 18089046 man walking a path into the sun), 8 f dissolves, slow push-in. Logged in SOURCES.tsv. Face circle on each.
- **Behind words** (gfx/behind -> behind_v1; cutouts from work/base_v1.mov, the flat cut with the zooms, a work file only): AAM? (2-27), KHAAS (29-45), GOALS (177-220).
- **Pop-ups** (work/gen_gfx.py -> popups_v1): house look. Real-photo stills: dumbbell on the desk ("2-3 more"), wall clock ("8 hours a day").
  Desk band carries the hook lines, "It looks like a small thing", "You won't reach your goals", the 8 h / 12-15 h bars, THAKNA MANA HAI, ONE DAY.

## Deliverables
- QA render: work/resolve_check_v1.mp4 (51.0 s, -14.1 LUFS). The final export is the user's, from Resolve.
- Cover: cover_v1_1080x1920.png + cover_v1_grid_1080x1440.png (work/cover.py; master frame 1010, "Aam ya khaas? Thakna mana hai.").
- Post caption: post_caption.txt (medium form, written from the script: the user supplied no caption text).

## Not done / open
- The cover does not carry the reel's grade (ungraded frame + its own contrast).
- No music: add an instrumental only if asked.

## After the first look (user, 2026-11-15)
- "I don't like the colors of the graphics, you only use white and yellow; you can use different colors like red for some captions."
  -> popups_v2: gold = the hero / the goal, RED (#FF4438) = the excuse or the warning ("Ordinary?", "I'll do it tomorrow", "sorry for yourself",
  "Nothing left?", "8 hours a day", "average for life", "not allowed", MANA), GREEN (#4BE08A) = the action ("Work more.", "Get up. Work.",
  "12-15 hours", "Then walk it."). Bars: red 8 h, green 12-15 h. Markers in gen_gfx.py: *gold* !red! +green+, or a line class "rd" / "gn".
- "When doing the word behind the person, dim the background a little or blur it." -> new **Backdrop** track under Behind text
  (work/make_backdrop.py: the same frames, blur 9 + dimmed, alpha ease in/out). He stays sharp (Cutout v2).
- "The zoom effect looks random and weird, he is just popping in and out. Zoom in before a clip then zoom out after that, don't zoom in and
  out on the same thing." -> make_zoomcut.py v2: each uncovered cut carries ONE move in ONE direction. Push in through a cut (1.0 -> 1.15),
  the next piece plays close, pull out through the following cut. Close stretches: 21-57, 169-296, 497-692, 851-1094, 1147-1240 (the last one
  ends unseen under the path B-roll). Cut FX track = punch_<start>_v2.mov. My reading of "clip" = the next piece of him; if the user meant
  "zoom in before a B-roll, out after it", move the CLOSE list to the B-roll edges.
- QA render: work/resolve_check_v2.mp4. Timeline rebuilt in place by track name; the CDL on the Adjustment Clip was not re-set.
- A second session relayed a "magazine editorial text" trial (gfx/editorial-test). NOT applied here: it is white + one yellow word, the opposite of
  the colour note above. Waiting for the user to say which they want.
