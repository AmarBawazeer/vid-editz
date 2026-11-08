# Reel 0435 "money is for living" (IMG_0435, Felix office corridor walk-and-talk), 2026-11-07

- User's project "0435", their cut = Timeline 1 (15 pieces + Adjustment Clip, untouched). Built on the duplicate **0435 Edit** (work/build_0435.py; `build_0435.py <section>` refills one section: base | behind | popups | circle | captions).
- Brief: high quality; face circle over B-roll; words behind him; motion graphics; captions 2-3 words, white, black OUTER stroke; logo = Felix Only Logo + soft shadow (0424 look); hide every jump cut, transitions never straddling a cut.
- Transcript: work/ranges.json -> words_merged.json (Whisper skipped 29.6-42.1 s in the full pass).

## Every cut and how it is hidden (work/plan.py)
66 zoom-through · 109, 216 Hyderabad B-roll (Charminar, old-city arch) · 379 punch-in 1.12 · 484 zoom-through · 653/717/762/817 B-roll run (coins, father+son, old man leaves, papers) · 1004 punch-in 1.12 · 1075 zoom-through · 1181 B-roll (shared meal) · 1256 zoom-through · 1378 punch-in 1.15.
B-roll dissolves end >= 6 f before / start >= 6 f after each cut (`make_broll.py --check`). Zoom-throughs (make_zoomcut.py) peak on the cut.

## Tracks (0435 Edit)
V1 footage · V2 Adjustment Clip · V3 Cut FX · V4 Behind (LIVE 434-478, SPEND 1262-1326) · V5 Cutout (same zoom as the piece) · V6/V7 B-roll A/B · V8 Pop-ups (7 clips, gfx/popups) · V9 Face circle (work/circle_render.py) · V10 Captions (27 clips, gfx/captions) · V11 Logo (renders/logo_only_shadow_1442f.mov) · V12 Outro 1430-1597 · V13 Safe zone (off).
A1 voice (user) · A2 SFX transitions · A3 SFX graphics (work/sfx_0435.py, v2 = exact timeline length). No music.
- Caption wording/timing lives in work/gen_gfx.py CUES; change, re-run gen_gfx.py, render gfx/captions to captions_v2.mov, then `build_0435.py captions`.
- Post caption: post_caption.txt. No cover yet.

## Pass 2 (user regraded the Adjustment Clip in 0435 Edit; "graphics aren't visible", "don't add a bg")
- Track order now: V1 footage (user's Smooth Cut at 63-69 replaces my zoom-through at 66) · Cut FX · Behind · Cutout · B-roll A · B-roll B · Face circle · **Grade (Adjustment Clip)** · Pop-ups · Captions · Logo · Outro. Everything that shows footage is graded by the user's clip.
- Sources from work/raw_v1.mov (V1 only, punch-ins reset): zc_*_v2, cutout_live_v2 / cutout_spend_v2 (raw frames 430.. / 1258..), circle_v4 (bigger, bolder tag). graded_v2.mov = the user's grade, for review.
- Pop-ups popups_v3: bold white Fraunces + Felix-gold italic, layered drop shadow on the letters only, labels 38 px; "Hyderabad." block in navy (bright skies). Behind words behind_v2: navy weight 720 + stronger shadow.
