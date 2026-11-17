# Reel 0569 "Everyone has a duty" (IMG_0569, seated on the sofa, Felix office), 2026-11-16

- Project "0569". Built like 0565 (standing brief, REEL_WORKFLOW.md section 0a; magazine editorial text look). Scripts in `work/`, copied from 0565.
- Source: IMG_0569.MOV (4K HEVC, Rec.709, untouched). Work copy: work/IMG_0569_cfr30_v2.mov (1080x1920 H.264 CFR 30 + cleaned voice, -14 LUFS).
- Transcript: work/words_raw.json + work/ranges.json. Whisper skipped 19.5-31 s (journalists) and 43.5-54.5 s (parents); both recovered by range. First 9 s checked by range.

## Cut
- I made a zero-pause "Timeline 1" (17 pieces), then **the user edited it** (dropped "kya hai wo ilaaj karna", re-used "Doctors ka kaam" before "marij ko bolna", trimmed the end).
  work/plan.json is now READ FROM the user's Timeline 1 (plan_auto.json = my original). 1522 f (50.7 s).
  Cuts: 112 139 172 220 329 362 403 581 605 657 799 830 985 1082 1198 1276 1448.

## Tracks ("0569 Edit", build_0569.py), bottom to top
Footage · Cut FX · B-roll A · B-roll B · Face circle · Magazine text · Cutout · **GRADE (Adjustment Clip: edit me)** · Film grain · Captions · Logo · Outro 1512-1679 · Safe zone (off).
Audio: Voice · SFX transitions · SFX graphics. No music. No Backdrop track (the user turned it off on 0565).

- Cut FX (push in at a cut, pull out at the next): 220->329 (out unseen under B2), 403->581 (out unseen under B3), 1198->1276, 1448->end.
- B-roll (Pexels, logged in SOURCES.tsv), every cut under one is >= 6 f inside its opaque hold (make_broll.py --check):
  b1 7579843 doctor + x-ray (96-190) · b2 6693622 report + money handed over (315-376) · b3 12345283 newsstand (560-672) ·
  b4 40122915 Indian teacher in a classroom (780-848) · b5 31296661 aerial residential plots (968-1072) · b6 8122640 family reading (1062-1124, B-roll B).
  Face circle on every B-roll stretch.
- Magazine text (gen_ed.py -> gfx/ed-text -> renders/ed_text_v3.mov): two **depth titles** behind him (Cutout track): "Doctors" (0-100), "Journalists" (405-560).
  Pop-ups above his head (y 296-720): Read the scan · Never force extra *fees* · Report the news, tell people · Teachers teach *well*, next generation ·
  Real estate: good *development* · Parents raise them *well* · So they never *hurt* others · Do your work *right* · The world gives you *respect* · Many people from the heart *respect* you.
- Captions (gfx/ed-caps -> ed_caps_v1.mov) only where no pop-up is on screen, y 1404.
- Brand layers rebuilt (the 0565 renders were gone): work/make_brand.py -> logo_only_shadow_1522f.mov, outro_fadein_v1.mov (12 f alpha fade), cine_grain_120f_v1.mov.
- SFX: sfx_0569.py, toneless air whooshes only.
- QA render: work/resolve_check_v1.mp4 (-14.0 LUFS).

## Deliverables
- Cover: cover_v1_1080x1920.png + cover_v1_grid_1080x1440.png (source frame 1820, pointing at the viewer; "Do your work / right.").
- Post caption: post_caption.txt (English only).

## Housekeeping
- C: had 4.8 GB free; with the user's OK, the video files in renders/ and work/ of 0435, 0554, 0562 were deleted (their Resolve projects now show media offline).

## After the user's own cut fix (2026-11-16, polish_v3.py)
- The user re-cut the opening in "0569 Edit" (new cut at 99, src 252-325), removed b6 and both SFX tracks, extended b5 with freeze frames,
  added a Cross Dissolve at 1082 and moved the two Parents captions. work/plan.json now reads FROM "0569 Edit".
- Circle b1 re-made from the user's cut (v3; the old disc showed the deleted "Doctors ka kaam" repeat). b1 starts at 84 so cut 99 sits in its opaque hold.
  b3 558-672 (cut 657 covered). b5 one clip 968-1076 with a fade-out + its own circle (v3). Hook cutout trimmed to 0-86 (it showed him over the B-roll).
- Text rechecked against the Hindi (ed_text_v5 / ed_caps_v3): "Teachers teach well, for the next generation." · "Real estate: give clients great ventures." ·
  "them well," (after the captions "Parents' job / is to raise") · "The world will surely respect you." ·
  "Think of the people you respect." (was a mistranslation: "kai logon ko dil se AAP izzat karte hain" = YOU respect them).
  Captions: "and treat it." · "Taking sides / isn't their job" · "through you" · dropped the duplicate "great ventures".
- SFX v2 beds are baked (audio/r0569_sfx_*_v2.wav) but NOT on the timeline: the user deleted the SFX tracks.
- QA render: work/resolve_check_v3.mp4.
- Parents segment (user: "liked the magazine style that was there before"): pop f is the full magazine pop-up again, record 1085-1193
  ("Parents:" 1086 · "raise them" 1122 · "well," 1159), ed_text_v6. The user's two Parents caption clips (1085-1158) were removed: they sat under it.
  QA render: work/resolve_check_v5.mp4.
- Music (user: "just use prayer instrumental i have"): "Prayer (Instrumental)" from ~/Music, work/music_0569.py -> audio/r0569_music_v2.wav on its own
  "Music" track (add_music.py; no other track changed). Song 75.5-131.5 s so its natural ending falls under the end card. -31 LUFS under the voice
  (about 17 dB down), swell to -18 LUFS as the outro dissolves in at 1512, fades with the end card. Whisper found no vocals in that stretch.
  QA render: work/resolve_check_v6.mp4 (-14.2 LUFS overall).
- Cover v2, magazine style (user: "make the cover more fancy with the magazine style text"): work/cover_mag.py -> cover_v2_1080x1920.png +
  cover_v2_grid_1080x1440.png. "Do your work *right,*" (Pinyon D, yellow italic accent + underline) / giant "Respect" behind his head (depth word) /
  "follows." / yellow rule + DOCTORS · TEACHERS · PARENTS. Same type as the pop-ups. v1 (Fraunces) kept for comparison.
