# Reel 0533 "Help yourself first / draw the line" (IMG_0533, Felix office desk shot), 2026-11-12

- Project "0533" (the user's empty project, default Rec.709 managed, no Adjustment Clip). The user gave only the raw clip + script
  ("cut out silences, smooth the edits with transitions and zoom effects"), so the cut is mine.
- Source: IMG_0533.MOV (4K HEVC, 29.97, untouched) -> work/IMG_0533_cfr30_v1.mov (CFR 30 ProRes LT + cleaned voice, -14 LUFS, audio/voice_clean_v1.wav).
- Transcript: work/words_raw.json + work/ranges.json (Whisper skipped 20-31 s; filled by range).

## Cut (work/plan.json, work/build_cut.py -> "Timeline 1")
5 pieces, source frames @30: A 82-358 · B 376-606 (zoom 1.15) · C 620-748 · D 760-878 · E 896-1047 (zoom 1.18). Footage 903 f.
Pauses > 0.5 s removed; breaths of 0.26-0.42 s kept. Cuts at 276 / 506 / 634 / 752.
- 276, 506, 752: zoom-throughs (renders/zc, from work/graded.mov) into / out of the punch-ins.
- 634: under the regret B-roll (opaque 626-684).

## Tracks ("0533 Edit", work/build_0533.py)
Footage · Cut FX · B-roll A (family 66-150, worker 291-357, idle phone 394-446, empty wallet 584-634) · B-roll B (regret 618-692) ·
Grade (EMPTY: drop an Adjustment Clip here to grade everything alike) · Pop-ups (popups_v1, 7 clips) · Captions (5 cues) ·
Logo (903 f) · Outro 879-1046 (alpha fade-in) · Safe zone (off). A1 voice · SFX transitions · SFX graphics (work/sfx_0533.py). No music.
- B-roll: 5 new Pexels clips (9346273, 26288499, 7326698, 7924953, 8555702), logged in SOURCES.tsv, 8 f dissolves (work/make_broll.py).
- Pop-ups: Secure yourself & your family · Help the hardworking · Won't even work? Your help is wasted · Help others, ruin themselves ·
  They realise too late / Then only regret · Draw the line (gold stroke draws itself) · First, yourself. Then others.
- No viral hook clip on this one (text hook from frame 4 instead).
- QA: work/resolve_check.mp4. Cover: work/cover.py (frame 800, "FIRST" behind him). Post caption: post_caption.txt.
