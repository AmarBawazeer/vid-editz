# Reel 0565 "Hero product, hero employee" (IMG_0565, seated on the sofa, Felix office, map on the wall), 2026-11-15

- Project "0565" (created by me: nothing existed). Raw clip only. Standing brief (REEL_WORKFLOW.md section 0a), scripts copied from 0562,
  with ONE change from the user: pop-ups and captions use the **magazine editorial** text look (copied from videos/0562/gfx/editorial-test),
  not the heavy black-outlined look.
- Source: IMG_0565.MOV (4K HEVC, Rec.709, untouched). Work copy: work/IMG_0565_cfr30_v2.mov (1080x1920 H.264, CFR 30, cleaned voice -14 LUFS).
  The first work copy was 4K ProRes (3 GB); the C: drive filled up (1 GB free), so it was replaced by v2 and relinked in Resolve (swap_source.py).
  Zoom clips and the first cut-outs were rendered from the 4K copy before the swap.
- Transcript: work/words_raw.json + work/ranges.json. Whisper skipped 39.7-53.9 s (the Saudi story + "apna hero product aur hero employee
  ka khayal rakhiye"), recovered by range. First 7 s checked by range (matches).

## Cut (make_plan.py -> plan.json, build_cut.py -> "Timeline 1"): zero pauses
21 pieces, 1463 f (48.8 s) from 63.5 s raw. Cuts at 117 212 248 271 308 355 435 466 508 563 667 711 787 949 1049 1070 1176 1276 1315 1353.

## Tracks ("0565 Edit", build_0565.py), bottom to top
Footage · Cut FX (push in through one cut, hold, pull out through the next) · B-roll A · B-roll B · Face circle · Backdrop ·
Magazine text · Cutout · Magazine text (front) · **GRADE (Adjustment Clip: edit me)** · Film grain · Captions · Logo · Outro 1447-1614 · Safe zone (off).
Audio: Voice · SFX transitions · SFX graphics. No music.

- Cut FX close stretches: 117-248, 271-308, 355-435, 466-508, 711-787, 1176-1276, 1315-1353. Cuts 212, 563, 667, 949, 1049, 1070 sit inside opaque B-roll.
- B-roll (Pexels, logged in SOURCES.tsv): 40033587 factory line, 6913282 team celebrating, 9365579 man leaving with his box,
  35626508 Saudi tower + flag, 8347248 boss on the phone. Face circle on every B-roll stretch (lower left, y 1170).
- **Magazine text** (work/gen_ed.py -> gfx/ed-text): Instrument Serif, letter-spacing -0.035em, scaleY 1.12; Pinyon Script capital at 2x opening
  each pop-up; zigzag lines; numbers "1" and "2x" blown up; ONE accent word per pop-up in #FFD60A italic with a 9 px underline that draws in;
  white type + layered soft shadows, no stroke, no plate. Each word lands on its spoken word (opacity + rise + blur).
  Seven pop-ups: A "Every company has 1 hero product" · B "Do you have one? If not, build it." · C "Every company has a superstar performer" ·
  D "Never lose that person." · E "Later they offer 2x to call them back." · F "Take care of your hero product & hero employee." ·
  G "Or be so strong you stay the hero who makes a new hero."
- Behind-person: the text layer sits under the Cutout (hyperframes remove-background on base_v1.mp4, the flat cut with the zooms,
  same frames as the timeline). Backdrop (make_backdrop.py v2) darkens the frame under the text (black at 45 %, alpha fades) so white type reads. v1 was a blurred, dimmed copy of the footage; the user found it glitchy (2026-11-15): darkening only now.
  Stretches: hook 0-110, ask 254-522, double 717-802, care 1182-1463.
- **Captions** (gfx/ed-caps): same family, Instrument Serif 112 px, white, soft shadow (tight dark halo + layered drop), key word yellow italic,
  2-3 words, static, y 1404. Only on lines no pop-up carries (523-705 and 803-1170).
- SFX: sfx_0565.py, toneless air whooshes only.

- Front text: the last line "a new hero." (pop-up G) is on its own track ABOVE the Cutout (gfx/ed-front, clip 1380-1463), because his hand
  rises over it at ~1430 and it is the closing message. Everything else sits behind him.
- Layout fixes after the check render: hook "1" moved off "company"; "2x" shrunk and lowered off "they offer"; "& hero employee." and
  "who makes a new hero." split onto two lines (they ran off the right edge); "build it." and "a new hero." pulled in from the edge.
- QA render: work/resolve_check_v3.mp4 (with the v2 backdrop) (53.8 s incl. outro, -14.1 LUFS).

## Deliverables
- Cover: cover_v1_1080x1920.png + cover_v1_grid_1080x1440.png (work/cover.py; frame 1627, "Apne hero ko / mat khoiye.").
- Post caption: post_caption.txt (English only, medium).
- Check sheets: work/check_popups.png (every pop-up on its real frame), work/check_captions.png.

## After the user's look (2026-11-15)
- The user regraded the Adjustment Clip and switched the Backdrop track OFF ("it's glitchy, let's just not do that"). It stays on the timeline, hidden.
- Instead, the letter shadows on the pop-ups and captions are a little darker (gen_ed.py: each shadow layer ~25 % stronger + a faint tight halo;
  no stroke, no plate) -> ed_text_v3, ed_front_v3, ed_caps_v2, swapped in place by work/swap_text.py (same record frames and in-points).
- QA render: work/resolve_check_v4.mp4.
- Music (user: "add a good song from my library"): C418 "Aria Math" (instrumental) from ~/Music, work/music_0565.py -> audio/r0565_music_v1.wav
  on its own "Music" audio track (work/add_music.py; no other track changed). Song 114.1-167.9 s: about -31 LUFS under the -14 LUFS voice,
  it thins out under the closing lines (-38) and its return at 162.6 s lands at frame 1455 as the outro dissolves in (-16.4 LUFS), fades with the end card.
