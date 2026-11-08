---
name: lumen-editing
description: How to run the Felix / pop-reel editing workflow in the Lumen desktop video editor (Mas-Inx, AI-native editor, v1.6.2) instead of DaVinci Resolve, through Lumen's MCP server. Maps every Resolve step to its Lumen tool: project setup, cuts, tracks, grade, B-roll, HyperFrames pop-ups, captions, cutouts, sound, logo, outro, checks and export. Use for any video edit on this machine, together with land-marketing-video and instagram-reels-editing (and pop-reel-editor for the pop-reel look).
---

> **NOT IN USE (user, 2026-11-06): "forget about lumen lets just use davinci".** Edit in DaVinci Resolve; keep this file only as history.

# Editing in Lumen

**The editing method has not changed, only the app.** Story, house style, pacing, captions, B-roll rules, track layout, checks and client rules all stay as written in `CLAUDE.md`, `land-marketing-video`, `instagram-reels-editing`, `pop-reel-editor` and `stock-broll-sourcing`. Wherever those say Resolve, use the mapping below. Nothing here was tested on a real reel yet: facts come from the Lumen 1.6.2 source and `docs/AI-TOOLS.md`. Replace anything marked **(test)** with the result once it has been tried. Reel IMG_0268 (2026-11-02) was the first real build, and its results are in *Tested on Reel IMG_0268*, which overrides anything below.

## Tested on Reel IMG_0268
- **Calling tools:** `scripts/lumen_call.py <tool> @args.json [--out image.png]` works from any session without loading the MCP. For a build, import `rpc` and `call` from it in a Python script and send everything through `batch_edit`. PowerShell 5.1 mangles inline JSON, so pass JSON by file. The step scripts in `videos/img0268/work/` (`plan.py`, `step1_import.py` to `step7_cover.py`) are the template for the next reel.
- **Check before writing:** ids change when a timeline is duplicated. The user may be editing too, and Lumen's **Tighten** button and Copilot also appear in `get_history` as `ai`. Read `get_history` and `get_project` immediately before a build, and ask the user to stay out of the timeline until it's done.
- **Always cut from an H.264 CFR copy, never the iPhone HEVC original.** Make it before building: `fps=30,scale=1620:2880,format=yuv420p`, `libx264 -crf 16 -g 15`. On IMG_0268 Lumen's GPU process dropped mid-session (`graphics_report`: `disabled_software`). There is no software HEVC decoder, so `get_frame` and sheets silently showed a stale early frame or black while `get_clips_at` still looked right. If it happens, `clip_update` can't change `assetId` (it silently ignores it): `clip_delete` plus `clip_paste` of get_clip output with `assetId` swapped keeps keyframes, transitions and masks.
- **Review the whole reel last.** Single frames can pass while the rest is broken: finish with `get_contact_sheet` across the full length, after the final change.
- **Footage:** this iPhone clip was Rec.709 (`ffprobe color_transfer`), so HLG is still untested. `inPoint` is in project frames. `clip_update` transform scale 1 = fit, x/y = px from centre. Punch-in that keeps the face in place: `x = (540-faceX)*(s-1)`, `y = (960-faceY)*(s-1)`.
- **Voice:** `scripts/voice_clean.py` output goes on Voice with the same cuts as the footage, and footage clips stay at -60 dB. Music at clip volume -11 sat ~15.5 dB under the voice for `night-sky-hip-hop`; measure with `analyze_audio per_track`. `mix_update master` limiter ceiling -1 holds the peak. Check SFX file lengths first (`riser_mixkit-632` is 31 s).
- **Logo:** `assets/brand/Felix REALESTATE GOLD BLACK.png` at scale 0.33, x 315, y -800 sits top-right.
- **Pop-ups:** `render_hyperframes_html` worked with fonts inline as base64 and Lucida Fax from `videos/dilse-popups/assets/fonts/`. Set `window.__timelines = window.__timelines || {}` first, and use `.clip { visibility: hidden }`. `place: false`, then `clip_add` by the `asset_ids` from `get_job`. A re-render makes a new asset with the same name: delete the old clip, then `asset_remove`. Sources are saved in `videos/<reel>/popups/`.
- **Captions:** `import_subtitles` lands at y 691 with a box, which is under the Instagram UI. Restyle every clip: y 235, font `archivo`, size 62, weight 800, `background: transparent`, `outline {color #0b0b0b, width 0.13}`, `shadow 0.25`.
- **Cover:** a `Cover` timeline in the project keeps it editable. `get_frame` at width 1080 saves the PNG with no Save dialog; crop `1080:1440:0:240` for the grid.
- **B-roll:** Python requests to Pexels get 403 quickly. `scripts/pexels_search.sh` with curl works. Pexels "Charminar" results included Lucknow, so check the location. `get_media_frames` at full width before use caught a RYANAIR winglet that a thumbnail hid.
- **Saving:** a never-saved project needs the user at the Save dialog.

## Tested on Reel IMG_0332 (2026-11-03)
- Step scripts in `videos/img0332/work/` (`plan.py`, `step1_import.py` … `step7_cover.py`) are the newest template: whole reel built in 7 scripts.
- `save_project` on a new project saved straight to `Documents\Lumen\<project name>.lumen` with no dialog once `project_update` had named it.
- `get_project` clips carry no `assetId`; use `get_clip` for that. Text `letterSpacing` is in em (≥ -0.5), not px.
- `detect_beats` on an `asset_id` is a quick way to choose music without listening (prefer confidence ≥ 0.5); on the placed clip it gives timeline beats for snapping pop-up hits.
- HyperFrames pop-ups render in ~6 s each. Odometer digits (a 0-9 strip per digit, animated `y`) are seek-safe; avoid `onUpdate` counters.
- Text-behind failed on this outdoor handheld street shot: the hair matte went blotchy where it crossed the letters. Dropped it and used a top-layer wordmark above the head instead.

## Tested on Reel IMG_0336 (2026-11-03)
- Step scripts in `videos/img0336/work/` are the newest template (weather topic: frost/thaw, thermometer, sun, stitch helpers in `step3_popups.py`).
- `scripts/env.sh` sets `$W` (WinGet folder): never use `W` as your own shell variable after sourcing it. Add `-nostdin` to ffmpeg inside `while read` loops.
- `pexels_search.sh` only returns results for one-word queries now (multi-word pages come back empty). Use single words ("fog", "chai", "sweater"), and don't probe the site with extra requests.
- HyperFrames: a global `const top` (or `name`, `parent`…) clashes with `window` and kills the whole script silently: the pop-up renders static. Cloning a word that has a GSAP `rise()` copies its start transform; reset `style.transform` on the clone. Don't clone odometers (the strips show 0); tween the colour instead.
- Text-behind failed again on the seated office shot: grey hair against the light wood wall left holes in the matte. Dropped it and put the hook word in front with a frost effect.
- `save_project` on a fresh project opened the Save dialog this time (it didn't on IMG_0332).

## Tested on Reel IMG_0359 (2026-11-04)
- Step scripts in `videos/img0359/work/` are the newest template (paper-collage pop-ups: `paper()`, `tape()`, `scrib()` with feTurbulence boil, stepped `slap()`, `tear()` in `step3_popups.py`; `look.py <tag> t…` tiles timeline frames).
- Text-behind (ATTITUDE, glass door) passed my 5-frame check but the user found it "messed up" in playback and had it removed: check it **playing**, not on stills, or skip it. Soft grey hair left a semi-transparent smudge over the letters: a **second copy of the cutout clip on a "Cutout 2" track** doubles the matte alpha and fixes it. Copy it with `clip_paste` of the full `get_clip` output (fields `look`/`transitionIn` must be present even if null, plus top-level `at`); the matte comes along. Give the cutouts the footage clip's colour and the same push/pull keyframes.
- `get_project` clip `start`/`duration` are frames; a text-behind span from source seconds may be 1 frame off the footage clip, so look the clip up by containment.
- After `sequence_open` back from the Cover timeline, the first `get_contact_sheet` came back black up to ~21 s; single `get_frame`s were fine and a second sheet was correct. Re-run before believing it.
- Another Claude session may be waiting for Lumen (one project at a time): tell it an ETA and message it after `save_project`.

## Tested on Reel IMG_0357 editorial (2026-11-04, the style change)
- The user's cut stayed untouched: `sequence_duplicate` of the reel timeline → "Felix Reel IMG_0357 editorial", old Pop-ups / Circle ring / SFX clips deleted on the copy only, `get_frame` backgrounds for layout, then the editorial kit (`videos/img0357/work/ed1_dup.py` … `ed4_cover.py`). Both timelines live in the same `.lumen` file; the user deletes whichever they don't want.
- Offline check first: `ed2_popups.py --snap` (hyperframes snapshot via `C:/Program Files/nodejs/npx.cmd`, composited over the background frames) found the contrast problems (gold on the gold wall sign, a faint chart on the sunset) before any Lumen render.
- Lumen titles take `font: "fraunces"`, captions `font: "sans"`; outline width 0 removes the stroke. `get_contact_sheet` from a direct `call()` returns "running" without the image: use `scripts/lumen_call.py … --out` (it polls).
- Editing in a project that another session built: its session may not be reachable by message; the duplicate timeline keeps the two sets of work apart.

## Tested on Reel IMG_0357 (2026-11-04)
- **Smart App Control now blocks the uv Python's DLLs** (`_ctypes`, pandas). Run tools with the signed python.org Python plus the venv packages: `PYTHONPATH=~/.cache/video-editor/<venv>/Lib/site-packages ~/AppData/Local/Programs/Python/Python312/python.exe -X utf8 ...` (several venvs: join with `:` in Git Bash). WhisperX alignment still fails (pandas), so use `scripts/transcribe_fw.py` (faster-whisper large-v3, word timestamps).
- No NVIDIA GPU is visible to Windows (only the AMD iGPU, 512 MB): DirectML runs out of memory on BiRefNet, and CPU BiRefNet-portrait takes ~40-100 s/frame.
- **Text-behind that works:** `scripts/matte_seq.py` with `isnet-general-use` on a tight 700 px head crop (~6 s/frame, clean on grey hair against the wood). **Lumen drops VP9 alpha on import** (the transparent area renders black), so the cutout goes in as a HyperFrames composition of alpha WebP frames, one per frame (`videos/img0357/work/step5_cutout_hf.py`), with transform + colour copied from the footage clip. Put the word low enough that the hair overlaps the letters (on this desk shot: centre ~150 px above the head top) and keep it within ~1000 px wide.
- **Graphic on the speaker:** head track from the same matte (`helmet_track.py`), applied per frame with `tl.set(attr transform)` in HyperFrames, clip transform copied from the footage (`step6_helmet.py`).
- GSAP transforms overwrite an SVG `transform` attribute: tween an outer `<g>` and keep the placement on an inner one. A later `fromTo` re-renders immediately: add `immediateRender: false`.
- Offline pop-up check without Lumen: `npx hyperframes@0.8.160 snapshot <dir> --at t1,t2 --no-end` + `scripts/snap_over.sh` (lays the snapshots over a footage/B-roll frame).
- The Lumen MCP can't create or open projects (no tool). The user opens a blank one or the `.lumen` file. Other Claude sessions may hold Lumen: agree a hand-over, and check `get_project` name before every script (renders land in whichever project is open).
- `import_subtitles` adds its own Captions track at the top: move it under the Logo and remove the empty titles track.

## Tested on Reel IMG_0421 (2026-11-07, two-man conversation under a mango tree; user asked for Lumen again for this one)
- Step scripts in `videos/img0421/work/` (`step1_setup.py` … `step4_graphics.py`, `captions_en.py`, `tl.py`). Built on a new timeline "Felix Reel IMG_0421" next to the user's Main timeline.
- **Quiet phone audio** (-46.5 LUFS, peak -26 dB): `volume +26 dB → highpass 85 → arnndn (RNNoise model assets/models/sh.rnnn, mix 0.9) → EQ (-2 dB @220, +2.5 dB @3.5k) → acompressor 3:1 → soft agate (range 0.25)`, then a LINEAR gain to -14 LUFS + limiter. Single-pass `loudnorm` / `dynaudnorm` pumped the noise floor up (SNR 31 → 25 dB). Mux the clean voice into the CFR copy; footage clips at -60 dB, voice pieces on Voice from the same asset.
- **One continuous handheld take** (no hard cuts: scene detect found none): framings change by camera moves, so every silence cut is a jump. Covered with alternating scale 1.0 / 1.12 per piece + 4 % push/pull, and a 6-frame `zoom` transition (align center) on cuts that removed ≥ 0.75 s.
- **Split screen when both speakers are in frame:** `scripts/head_track.py` (torchvision Keypoint R-CNN on CPU, 3 fps, only on the two-shot stretches; faster box detector `scripts/person_track.py` first to find them) → per footage piece two copies of the footage: top panel (Split A) with clip `crop.bottom` at the seam (crop is clip-space, so its y stays fixed per piece; keyframe only x), bottom panel (Split B) underneath, full frame, keyframed x and y; Abdullah needed a tighter zoom (head ≈ 170 px) or the other man showed in his panel. Gold hairline divider = full-frame PNG whose scale keyframes 0.02 → 1 grow it from the centre (it sits on the frame centre). Only use stretches where both heads are well inside the source frame: a head at the frame edge can't be centred. Captions inside the split go to the seam (y 0).
- `clip_add` `mode: "free"` **slides an overlapping clip to the nearest free spot without an error**: a name tag on a busy Pop-ups track landed 3 s early on the wrong man. Give each simultaneous text its own track (Pop-ups / 2 / 3), then read the clip starts back.
- Native Lumen text works for the minimal editorial look (fraunces 600 ivory, sans 700 caps label `#F3D58C`, shadow 1): weight 500 + gold labels vanished over leaves and a white shirt. `text` patches merge (content is kept), so one `clip_update` styles all captions. `get_clip` takes `clip_ids`; `clip_delete` needs `ripple`.
- `animation.out: null` is rejected by batch_edit; omit the key.

## HyperFrames skills (installed 2026-11-05, user asked for helpful skills)
Copied from heygen-com/hyperframes (Apache-2.0; source note in `.claude/skills/HYPERFRAMES_SKILLS_SOURCE.txt`): `hyperframes` (render contract, work loop), `hyperframes-registry` (~450 ready-made overlay/title/kinetic-type blocks: check it before hand-building a visual), `media-use` (images, cutouts, grades, loudness, beats; HeyGen features need their sign-in, the local ones don't), `motion-doctrine` (motion law, no idle wobble), `captions-overlay`. Load them when building pop-ups. **Felix house rules win where they disagree**: editorial look, real photo cut-outs instead of icons, caption position/style, no women, Lumen as the editor. Telemetry is off via `scripts/env.sh` (`DO_NOT_TRACK=1`); set it in any shell that runs their scripts.

## Every reel includes (user rules, 2026-11-02)
These are defaults, not extras.
- **Cover every cut.** List each source jump after building. Each gets B-roll that starts before and ends after it, a real zoom change, or a short transition, varied so it isn't a pattern: `clip_setTransition` `zoom` / `blur` / `dissolve`, 5-8 frames, align `center`. Add a slow 4 % `keyframe_set` scale push or pull with `sine-in-out` on every footage clip.
- **Text behind the speaker,** 1-3 hero words, only when it looks right. Judge it from frames before keeping it. If the matte edges, size, placement or the word itself don't look good, drop it rather than ship it (user, 2026-11-03: ABROAD/NRI on IMG_0268 weren't good). `cut_out_subject` fails on 9:16 in Lumen 1.6.2 (fractional matte bitrate at `segment.ts:222`). Workaround: make a `scale=1080:1920,crop=1080:1898:0:11` CFR copy (matte becomes 768×1350), put it on a Cutout track at the same transform and `inPoint`, `clip_copyAttributes` transform from the footage clip, run mode `cutout`, and `add_title` on a Behind track under it. Tracks: B-roll · Cutout · Behind · Footage. ~2 min per 2 s on this CPU. Archivo 900, gold, y so the head overlaps the letters. Clip the soft matte halo above the hair with a rectangle `mask_add` (top edge just above the highest hair, feather 0.012).
- **Person in a circle** over full-screen place B-roll with no person as subject. Copy of the footage on a Face circle track at scale 0.62 with an ellipse `mask_add` (clip-space fractions, centred on head and shoulders), silent, plus a gold ring (HyperFrames, draws on) above it, name tag on the first circle only. Tracks top down: Logo · Circle ring · Face circle · Pop-ups · B-roll. d 400 at x 240, y 1415 clears captions at y 1195. Keep each circle inside one footage piece so no jump shows in it.
- **New B-roll every reel.** Never reuse a clip; check `assets/stock/SOURCES.tsv`.
- **Keep improving motion graphics, inside the editorial system.** Since 2026-11-04 every graphic follows `editorial-motion-graphics` (ivory Fraunces serif, tracked Geist labels, gold hairlines, masked reveals; the kit is `scripts/editorial_mg.py`). "New" means a better-crafted idea within that system (a hairline frame, a two-item list, a real photo cut-out moving with the type), never a louder style. **Since 2026-11-05: no emojis or icons; objects are real photo cut-outs composited as overlays inside the pop-up, not B-roll** (`editorial-motion-graphics` §1, "Objects / visuals"). Before building, still read Lumen's `motion-design-craft` and `hyperframes-compositions` skills and `list_catalog`; beat-matched landings via `detect_beats` are the next step.
- `track_move` index counts the whole stack: list names and find positions after every move, and check order with a frame.

## Connecting
- Lumen must be open, with **Integrations › Lumen MCP server** switched on (it listens on `127.0.0.1:47910/mcp`; off by default). The token is in `%APPDATA%\Lumen\lumen-mcp.json`. Never print it or put it in a project file.
- The connection is registered with `claude mcp add --scope local`. A new connection only loads in a new Claude Code session.
- Only one project is open at a time, and every tool acts on it. Call `get_project` first and confirm it is the right one before editing.
- Calls still running after ~20 s answer `{"status":"running","call_id":…}`: collect with `get_tool_result`, never call again. Renders hand back a job id: use `get_job`.

## Units
- Editor commands (`clip_add`, `clip_trim`, `clip_split`, `keyframe_set`…) take **integer frames** at the project fps. Helper tools (`add_title`, `place_asset`, `get_frame`…) take **seconds**. Keyframe frames are relative to the clip start.
- `track_move`: index 0 is the **top** of the stack.
- Look up ids with `list_catalog`; don't guess them.

## The deliverable
A **saved `.lumen` project** with a layered, editable timeline: clean footage on the base track, each added element on its own named track, cuts as separate clips, captions as text clips. This replaces "editable Resolve timeline". Flattened renders only when asked, and the final render comes from Lumen.

`save_project` and `export_video` open a **Save dialog the user must answer**. Say so when calling them, and don't wait silently. A project that was never saved needs this dialog too.

## Resolve → Lumen

| Workflow step | Resolve | Lumen |
|---|---|---|
| New project | import `Felix_reel_template.drp` | Lumen can't open a `.drp`. Build a new project and timeline (see *Felix project setup*), then keep one as the template |
| Vertical timeline | timeline settings | `project_update` settings 1080x1920, 30 fps; or `reframe` |
| Never touch the user's cut | duplicate timeline | `sequence_duplicate`, then `sequence_open` the copy |
| Import | bins | `import_media_file` (absolute paths) |
| Place clip | `AppendToTimeline` | `clip_add` (frames, exact track) or `place_asset` (seconds) |
| Cuts, one clip per kept piece | clip_infos | `clip_add` per piece with `inPoint`, or `clip_split`. Group with `batch_edit` so a failure changes nothing |
| Pauses | `envelope.py` + manual | `find_pauses` to measure (threshold follows the room), review, then `remove_pauses`, or keep `envelope.py` |
| Punch-ins | ZoomX/Y + AnchorPointY | `clip_update` scale/x/y, or `clip_animate` preset `punch`. Same rule: only visible pieces, keep the face in place |
| Adjustment clip / grade | node | `clip_add` kind `adjustment` on its track, `clip_update` patch `color` |
| Volume | baked WAVs (`sfx_bake.py`) | `clip_update` audio mix (dB, fades), `keyframe_set` volume, `mix_update` per track. No gain-baked WAVs needed |
| Music under voice | ~15 dB baked | `duck_music` depth_db 15, or a fixed track level |
| Fusion Text+ pop-ups | `GFX_xx` nested timelines | Not used; the house pop-ups stay HyperFrames (below). `add_title` only for simple editable text |
| HyperFrames overlays | CLI render, ProRes `.mov` import | `render_hyperframes_html` (below) |
| Captions | subtitle track from SRT | `import_subtitles` with the SRT path; lands at SRT times at any stage, and style is settable. `replace: true` to swap |
| Hide captions under pop-ups | delete subtitles | same rule: delete those text clips |
| Person cutout | `hyperframes remove-background` | `cut_out_subject` (`text-behind`, `cutout`, `remove`; subject `person`). Mattes are reused |
| Logo for the whole reel | alpha ProRes of exact length | the PNG as `kind: image` with the exact duration; see *Felix project setup* |
| Safe-zone guide | disabled top track | hidden top track (`track_update` hidden) |
| Check a frame | `timeline_frame capture` / `resolve_still.py` | `get_frame` (renders as the export will look), `get_contact_sheet` for the whole reel, `get_clips_at` for what is under a frame |
| Audio check | ffmpeg | `analyze_audio` (`per_track: true`) |
| Render | Deliver page | `export_video` mp4, 1080, 30 fps, `loudness_lufs: -14`, only when asked |

## Felix project setup (replaces the .drp recipe)
Tracks, top to bottom in Lumen. This is the same order as the Resolve recipe:

Safe zone (hidden) · Outro · Logo · Grade · Pop-ups 3 · Pop-ups 2 · Pop-ups 1 · B-roll · Footage (main) · Voice · Music · SFX 1 · SFX 2 · SFX 3

- **Outro stays above Grade** so the brand card is not graded. It starts ~5 frames before the last spoken word ends, ~5.6 s long, from source frame 2, with a whoosh; music runs under it. Import `assets/brand/Felix End Card.mp4` (the current file name).
- **Logo:** `assets/brand/Felix REALESTATE GOLD BLACK.png` as an image clip for the whole reel up to the outro.
- **Grade (user, 2026-11-03, overrides the rest of this bullet):** the user's own Lumen grade goes on every footage clip, B-roll clip and cover frame: `exposure 3.2, contrast 14, saturation 38, vignette 4.8, wheels.gamma.luma -0.23` (JSON in `videos/img0332/work/user_grade.json`). The face-circle copy gets it with `vignette 0`. Graphics, logo and outro stay ungraded. Check `get_history` for a newer "Colour wheels" edit by the user first.
- **Every reel also delivers** `post_caption.txt` + `cover_1080x1920.png` / `cover_grid_1080x1440.png`, shown in the final message.
- *(old)* **Grade:** the user's Resolve adjustment clip (Primary Balance + Log Grade + Color Slice) can't be carried over. Rebuild the look on one adjustment clip with `exposure`, `contrast`, `saturation`, `temperature`, `tint`, `curves`, `wheels`, `hsl`. Aim for the same measured targets as the Resolve recipe on a mid-shot: average luma ≈ 160/255, shadows (YLOW) ≈ 75-80, SATAVG ≈ 15. Export a test frame and measure with ffmpeg signalstats. Show the user a before/after before calling it done: the look is theirs. `pop-reel-editor` still means no grade unless asked.
- Once the first project is approved, keep it as `assets/brand/Felix_reel_template.lumen` **(test: that it opens cleanly after moving)**, and start each reel from a copy.

## HyperFrames pop-ups
Keep the existing templates in `videos/*-popups` and the house animation rules. Lumen renders the HTML itself: `render_hyperframes_html`, with no Node, npm or CLI needed.
- The composition needs `<meta data-composition-id data-width="1080" data-height="1920">`, timed `.clip` elements with `data-start`, `data-duration`, `data-track-index`, and a paused GSAP timeline at `window.__timelines["<id>"]`. Keep html/body transparent.
- It renders from Lumen's own temp folder, so **relative paths break**. Inline CSS and JS, and embed images and fonts as data URIs. The request limit is 8 MB; if a template exceeds that, subset the fonts or use `file:///` absolute URLs **(test)**. Only jsdelivr, unpkg, cdnjs and Google Fonts load remotely; GSAP is swapped for a bundled copy. `--variables` from the CLI don't exist here: write the values into the HTML.
- The result is a PNG-sequence clip with alpha, rendered at the project's size and fps. Wait with `get_job`, then `place_asset` on the Pop-ups track. Check 3-4 frames through each animation, as before.
- Each change is a new render and a new clip, so the "file locked, render to `_v2`" problem no longer applies.

## Transcription and captions
Keep the WhisperX process (`scripts/transcribe_file.py`, large-v3, `hi`, gap check with `scripts/transcribe_ranges.py`, English translation by phrase). Lumen's local option is only `whisper-base`, which isn't good enough for Hindi/Urdu.
- Extract the WAV from the source file with ffmpeg, or from a `wav` export of the timeline.
- Attach the result with `asset_update` (timed phrases in seconds) so `get_transcript`, `find_pauses` and `find_media` can use it. Don't call `transcribe_media` or `add_captions` first, because they would start Lumen's own transcription. `add_captions` also captions in the spoken language, not your English lines.
- Captions come from your English SRT via `import_subtitles`.

## Known limits (work around, don't assume)
- **ProRes (test):** Lumen decodes with WebCodecs and its source has no ProRes support, so `.mov` ProRes such as `assets/overlays/light_leak_gold_*.mov` will likely fail. Before relying on one, convert it to an alpha-capable PNG sequence or WebM VP9 with ffmpeg, keep the original, and put copies under `assets/overlays/lumen/`.
- **iPhone HLG (test):** the source has no HLG handling or colour management. This is the washed-out footage problem again, and the Resolve fixes (Input DRT, working luminance, CDL) don't exist here. On each new shoot, import one clip and compare `get_frame` to a known-good frame **before** building anything. If it looks wrong, convert to Rec.709 CFR copies with ffmpeg (keep the originals untouched) and edit those.
- **VFR phone footage:** same rule as before: CFR copies (fps=30, -g 30) before cutting.
- **Text+ colour values** don't apply: Lumen and HyperFrames take plain hex. Pop-up yellow was Text+ (1, 0.8, 0), so use `#FFCC00` and confirm by eye; navy `#0B1B33`, gold `#E3B04B`.
- **Lucida Fax Demibold Italic** isn't among Lumen's fonts. For HyperFrames, embed the font in the HTML. For `add_title`, use `font_add`. Fonts need the file on this machine; ask the user if it's missing.
- **Fusion plot overlays:** use `mask_add` shapes with `track_motion`, or a HyperFrames overlay. Polygons depend on what the mask shapes allow **(test)**.
- **Scripts bound to Resolve** (`resolve_*.py`, `build_reel.py`, `swap_tracks.py`, `plan_reel02.py` track placement, `sfx_bake.py`) don't apply. Their logic moves to `batch_edit`. Use `clip_delete` and replace only the changed tracks, so the user's own changes survive, exactly like `swap_tracks.py`.
- **Blender tools** need user approval in Lumen and Blender installed. They aren't part of this workflow.

## Before saying it is done
Run the same checklists as before (`land-marketing-video` §7, `pop-reel-editor` *Before saying it is done*), using `get_contact_sheet` and `get_frame`, `analyze_audio` for ~-14 LUFS and clipping, and `get_history` to confirm what changed. Say plainly what wasn't checked. Every edit is in the user's History and can be undone with `undo`; only undo your own steps.
