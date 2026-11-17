---
name: felix-reel-resolve-build
description: Build a finished Felix Real Estate reel in DaVinci Resolve Studio as an editable layered timeline (user's cut kept untouched, footage under the user's grade, B-roll with dissolves, zoom-throughs over jump cuts, HyperFrames pop-ups and captions on their own tracks, logo, outro, toneless air whooshes, cover). Use for any new Felix reel, or when the user asks to "do this again" for another reel. Includes borrowed news footage with blurred main-subject faces and no source credit. Full recipe, fonts, motion specs and gotchas live in REEL_WORKFLOW.md at the repo root.
---

# Felix reel build in Resolve

Read `REEL_WORKFLOW.md` (repo root) first. It has the exact steps, the files and the gotchas. This skill is the checklist to run it.

## Hard rules (user, 2026-10 to 2026-11)
1. The deliverable is an editable Resolve timeline. Never burn graphics or captions into footage. Only the final render is flat, and only when asked.
2. Never touch the user's `Timeline 1`. Build on a duplicate named `<reel> Edit`.
3. The user's Adjustment Clip (grade) stays. Footage-type layers go under it; pop-ups, captions, logo and outro go above.
4. Every jump cut is covered (B-roll, zoom-through or punch-in). The cut sits inside a fully opaque stretch, at least 6 frames from any dissolve.
5. Captions: English, 2-3 words per cue, white with a black OUTER stroke. Never plain SRT. Never under a pop-up.
6. Pop-ups: bold white serif with a black outline, gold italic key words, layered shadow on the letters. No plate, scrim or glow box.
7. Logo: `assets/brand/Felix Only Logo.png` with soft shadow, top right, full length.
8. No music bed unless the user supplies a link. Sound is the synthesized air whoosh (`scripts/air_whoosh.py`). Never the sharp sword swish or the whistling mixkit whooshes.
9. Borrowed footage: blur ONLY main subjects' faces, never credit the source, show 16:9 footage whole.
10. One GPU-heavy render at a time.
11. Post caption: ENGLISH ONLY (user rule 2026-11-15), medium length (rule 2026-11-12): about three short paragraphs and 4-5 hashtags. No Hinglish block. Not the full script plus a full translation, and not a single line.

12. Standing brief (user, 2026-11-14, reel 0554; names and build steps in REEL_WORKFLOW.md section 0a). When the user gives only a raw clip: tight cut with zero pauses; a hook; 2-3 depth titles (giant word behind the presenter) in the opening part, never more; cinematic pop-ups; real-photo stills, never emojis or icons; the grade on ONE editable Adjustment Clip (`scripts/adjustment_clip_drt.py`), no colour work on any other clip; crash zooms over the cuts; a face circle on every B-roll. Copy the scripts from `videos/0562/work/`.

13. Zoom (user, 2026-11-15): the footage stays at native framing for the whole reel. Zoom only as a short crash zoom through a cut, back to 1.0. No punch-ins, no held or slow zooms. On a desk shot, put graphics both above his head and on the desk below him; motion dynamic but professional; no vignette unless asked.

## Checklist
1. Transcribe the rendered cut (Hindi/Urdu, `hi`). Check coverage by range, especially the first 7 seconds.
2. `render_src.py`: graded + raw V1 sources from Resolve.
3. Borrowed footage (if needed): yt-dlp, log in SOURCES.tsv, `make_broll.py` with YuNet blur (score >= 0.75, MANUAL tracks, `--debug` checks), no credit.
4. Zoom-throughs: `make_zoomcut.py` on the raw render, placed at `cut - 5`.
5. Pop-ups and captions: `gen_gfx.py` (house look, fonts and motion from REEL_WORKFLOW.md sections 6a and 6b), each rendered with `hyperframes@0.8.160 render --format mov` to a NEW name.
6. Logo: loop a still of the Only Logo + shadow to the exact length. Outro: alpha fade-in.
7. SFX: `air_whoosh.py`, then `sfx_<reel>.py` bakes the two beds (pop-ups quiet, transitions a little louder).
8. `build_<reel>.py`: builds the timeline by name, prints every track. Count them after any delete.
9. `render_check.py`, look at each cut and pop-up. Nothing "Media Offline", no visible face.
10. `tidy_pool.py`, `project_manager save`.
11. Cover: `cover.py` with a presenter cutout (`hyperframes remove-background`), both 1080x1920 and 1080x1440.
12. Post caption, NOTES.md, then tell the user what changed.

## Gotchas
- Re-renders always get a new file name (`_vN`). Resolve keeps offline or stale copies of a same-name file.
- A dissolve must never straddle a cut. Move the dissolve.
- Use a temporary duplicate, not SetTrackEnable, for clean renders.
- Resolve API cannot trim clips, set volume or set subtitle style. Bake gains into WAVs and make captions overlay clips.
- A label over busy footage is unreadable. Move it under the footage window.
