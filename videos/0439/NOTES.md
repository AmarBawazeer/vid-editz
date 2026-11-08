# Reel 0439 "Chabutra mission" (IMG_0439, Felix office desk shot), 2026-11-08

- Project "chabutramission", the user's cut = Timeline 1 (7 pieces + Adjustment Clip, untouched). Built on the duplicate **0439 Edit** (work/build_0439.py).
- Brief: he talks about Hyderabad Police's Mission/Operation Chabutra -> add real footage of it, **every face blurred**.
- Transcript: work/ranges.json (per-piece; the full pass stopped at 14 s). Lines: ignore parents + roam at night -> "ऐसा डंडे" (lathi) · sleep at night, work by day · only way · "ऐसा सड़क पे बेइज्जत" our own kids · 12 AM discussion · become like your company · choose friends wisely.

## Chabutra footage (work/make_broll.py)
Source: youtube.com/watch?v=vUfOrdbPUHo (assets/stock/video/chabutra_dl, logged in SOURCES.tsv). NOT credited (user: faces are blurred, so no tag); channel logo cropped off, watermark inpainted.
v3 layout (user: v1 "too zoomed in"): the whole 16:9 frame fitted to 1080 wide (y 656-1264) over a blurred, darkened fill.
Faces: only MAIN SUBJECTS (user: "the blur is going out of control"): YuNet score >= 0.75, 26-175 px, persistent 5/11 frames, top-2 per frame, plus MANUAL tracks (both runners in c1, both held youths in c2 after the camera whip); c3 has no auto blur (only a poster face was found). `--debug` draws the ellipses. Checked frame by frame at full size.
- c1 chase + lathi 70-182 (covers cut 160; lathi swing lands on "डंडे" ~136) · c2 youths held on the road 367-472 (cut 381) · c3 group on shop steps 627-665 (cut 643).

## Cuts
160 / 381 / 643 Chabutra B-roll (opaque ≥ 6 f each side) · 311, 491 zoom-throughs (renders/zc, from work/raw_v1.mov) · 745 punch-in 1.15.

## Tracks (0439 Edit)
V1 footage · Cut FX · B-roll · **Grade (Adjustment Clip)** · Pop-ups (popups_v1, 7 clips) · Captions (4 cues, captions_v1) · Logo (logo_only_shadow_803f) · Outro 791-958 (alpha fade-in) · Safe zone (off).
A1 voice · SFX transitions · SFX graphics (work/sfx_0439.py; lathi wood-hit, 12 AM impact). No music.
- Graphics source: work/gen_gfx.py -> gfx/popups, gfx/captions (render with `npx --yes hyperframes@0.8.160 render --format mov -o ../../renders/<name>_v2.mov .`, new name each time, then swap in build_0439.py).
- QA: work/resolve_check.mp4 (Resolve render). Cover: work/cover.py -> cover_1080x1920.png + cover_grid_1080x1440.png (graded frame 760, cutout work/cover/cut760.mov, '12 AM' behind him).
- SFX: every whoosh is the synthesized toneless air whoosh (scripts/air_whoosh.py); beds v4.
