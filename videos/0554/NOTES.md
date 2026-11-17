# Reel 0554 "Himmat nahi haarna" (IMG_0554, seated on the sofa, Felix office), 2026-11-14

- Project "0554" (created by me: nothing existed). Raw clip only, so the cut, the look and the post caption are mine.
- Brief (user, 2026-11-14, now the standing brief in REEL_WORKFLOW.md section 0a): tight cut with zero pauses; catchy; professional,
  cinematic graphics; real still photos instead of emojis; 2-3 "3D" words behind the presenter at the start, no more; the grade on an
  Adjustment Clip the user can edit, original clip colours untouched; zoom-in/out transitions over the cuts; face circle on the B-roll.
- Source: IMG_0554.MOV (4K HEVC, Rec.709, untouched) -> work/IMG_0554_cfr30_v1.mov (CFR 30 ProRes LT 2160x3840 + cleaned voice, -14 LUFS).
- Transcript: work/words_raw.json + work/ranges.json. Whisper skipped 17.7-21.3 s ("... chhota reward milta, bade museebat aaye to phir
  bade reward ke liye tayyar ho jana"), recovered by range. Fluffed take 48.96-54.58 s dropped (he restarts the line at 59.5 s).

## Cut (work/make_plan.py -> plan.json, work/build_cut.py -> "Timeline 1"): zero pauses
15 pieces, every pause >= 0.23 s removed (2 frames of air each side; gaps of 4 frames or less are left in rather than jump-cut).
1407 f (46.9 s) from 71.8 s raw. Cuts at 66 / 203 / 317 / 376 / 542 / 645 / 754 / 786 / 850 / 939 / 1058 / 1114 / 1222 / 1304.

## Tracks ("0554 Edit", work/build_0554.py), bottom to top
Footage (plain pieces + voice) · Camera (work/make_camera.py) · B-roll A · Face circle · Behind text · Cutout ·
**GRADE (Adjustment Clip: edit me)** · Bottom vignette · Film grain (Overlay 55) · Pop-ups (popups_v2, 16 clips) · Logo · Outro 1388-1555 · Safe zone (off).
A1 Voice · SFX transitions · SFX graphics (work/sfx_0554.py: air whooshes; low impacts on PARESHAN?, TARAQQI, "Bigger reward", "keep working",
"blessing", "your time", "Bright."). No music (none asked for). No captions track: every line is carried by a pop-up.

- **Grade:** a real Adjustment Clip, 1407 f. The API can't create one, so "0554 Edit" is born from a .drt that holds one blank Adjustment Clip
  with its length patched in (`scripts/adjustment_clip_drt.py`, template `assets/brand/adjustment_clip_blank_1003f.drt`). My look is ONE CDL on its
  node 1: slope 1.03/1.005/0.975, offset -0.022/-0.020/-0.014, power 1.08, sat 1.07 (mid-frame luma 129 -> 121, shadows 58 -> 48). No other clip
  carries any colour work. Change or reset it in the Color page; delete the clip to see the footage ungraded.
- **Camera:** the crop follows his face (work/face_track.py -> face.json, YuNet, smoothed), wide ~1.27 / punch ~1.46 with a slow push per piece.
  A second man sits at the right edge of the raw frame: the crop never goes right of 0.795 (before 18 s) / 0.835 of the raw width, so he is out.
  Crash zooms through cuts 66, 542, 939, 1114; hard punch changes at 203, 317, 754, 786, 1058, 1222; cuts 376, 645, 850, 1304 sit inside
  opaque B-roll (`make_broll.py --check` prints OK).
- **B-roll:** 6 new Pexels clips (6263477 gold melted with a torch, 8558445 man head in hands, 35332006 man working, 11272939 man at sunrise,
  15357599 man making dua, 30704433 city skyline), 8 f dissolves, slow push-in. Logged in SOURCES.tsv.
- **Face circle** (work/make_circle.py): his live face in a gold-ringed disc at (222, 1300), d 340, on every B-roll, cut from the RAW source so it
  sits under the grade. Where a jump cut falls under the B-roll the two pieces dissolve inside the disc over 6 frames.
- **Behind words** (gfx/behind -> behind_v3, cutouts from the Camera clips with work/make_cutout.py): PARESHAN? (2-26) and HIMMAT (35-54) in the
  hook, TARAQQI (252-298). Three only, as asked. If a Camera clip is re-rendered, redo its cutout.
- **Pop-ups** (work/gen_gfx.py -> popups_v2): house look, cinematic focus-pull set from 0540. Real-photo stills (Pexels photos, rembg cut-outs in
  gfx/stills, originals in assets/stock/images): gold bangle on "design", medals on "small reward", gold trophy on "Bigger reward".
  Text band y 290-600 (hair starts y ~690 wide / ~650 punch).

## Deliverables
- QA render: work/resolve_check_v2.mp4 (51.8 s, -14.0 LUFS). The final export is the user's, from Resolve.
- Cover: cover_v1_1080x1920.png + cover_v1_grid_1080x1440.png (work/cover.py; master frame 2040, "Pareshan ho? Himmat mat haarna.").
- Post caption: post_caption.txt (medium form, written from the script: the user supplied no caption text).

## Not done / open
- The cover does not carry the reel's grade (ungraded frame + its own contrast). Re-fit it if the user regrades (0540's grade_fit.py is the pattern).
- No music: add an instrumental from the Music folder only if asked.

## After the first look (user, 2026-11-14)
- "Only put the bottom scrim/vignette on the main reel and not on B-rolls and stuff, and lessen the intensity by only a little."
  Bottom vignette track = renders/bottom_vignette_1407f_v2.mov (work/make_vignette.py): 0.87 of the old strength, and its opacity follows the
  B-roll dissolves, so it is fully off while a B-roll and its face circle are up. Swapped by track name; nothing else touched. No Resolve check
  render was made for this change (the alpha file was measured instead: full on him, zero under B-roll).
