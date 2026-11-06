# Video editor notes (this machine)

## Editor = Lumen (user rule, 2026-11-02)
- All edits now happen in **Lumen** (desktop app, Mas-Inx, v1.6.2, `C:\Program Files\Lumen`), driven through its MCP server. Read `.claude/skills/lumen-editing` first: it maps every Resolve step below to Lumen. The way of working is unchanged.
- Every note below that says Resolve, Text+, Fusion, DRT, CDL or the .drp stays as history and method. Where it conflicts with `lumen-editing`, follow `lumen-editing`. "Editable Resolve timeline" means a saved layered `.lumen` project.

## Machine
- Windows 11, Git Bash. ffmpeg 9.0.2 + uv 0.13 installed via winget, but the WinGet\Links aliases are NOT visible to Git Bash: always `source scripts/env.sh` (sets PATH to the package bin folders, PYTHONUTF8, HF_HUB_DISABLE_SYMLINKS, $VPY).
- WhisperX venv: ~/.cache/video-editor/whisperx-venv (python at Scripts/python.exe). torch is CPU build (2.8.0+cpu); transcription runs CPU int8 (GPU is RTX 3050 Laptop, 4 GB VRAM — CUDA torch not installed).
- DaVinci Resolve Studio 21.0.4.5, live control via the davinci-resolve MCP (.mcp.json). API features introduced in 21.1 (TimelineItem SetSpeed/SetFades/AddTransition, etc.) are NOT available.
- ffmpeg drawtext segfaults without fontconfig: always pass `fontfile='C\:/Windows/Fonts/<font>.ttf'`.

## Tools kept in scripts/
- `scripts/transcribe_file.py <in.wav> <out.json> [lang]`: WhisperX large-v3 + word alignment on a 16 kHz WAV. Skips if out.json exists (never transcribe the same footage twice).
- `scripts/transcribe.sh` / `transcribe.py`: the same, hardwired to transcript/raw16k.wav -> transcript/words.json.
- HF hub downloads hit WinError 1314 (no symlink privilege) on this account; HF_HUB_DISABLE_SYMLINKS does nothing in huggingface_hub 0.36. The transcribe scripts load large-v3 from the local snapshot path. If a new model is needed, copy any missing blob into its snapshot folder by hand.

## Deliverable = editable Resolve timeline, NOT a flattened video (user rule, 2026-10-13)
- Build every edit as a layered timeline in Resolve: clean footage (no burned-in graphics) on the base video track, and each added element on its own track: captions, titles/lower thirds, motion graphics, PIP, maps, plot outlines, blurs, logo, end card.
- Captions: a Resolve subtitle track (import an SRT), or Text+ clips. Never burn them in, so the user can fix the wording and timing.
- Text graphics: prefer native Resolve Text+ / Fusion titles, which keep the text editable. Use a pre-rendered alpha overlay (ProRes 4444 .mov) only for graphics Resolve can't easily build, and keep it a separate clip.
- Keep the cuts as separate clips on the timeline (one clip per kept piece), not one pre-joined file, so trims stay adjustable.
- ffmpeg renders are previews only. Make a flattened MP4 only when asked, and do the final render from Resolve.

## General gotchas (learned 2026-10-11)
- ffmpeg 9: `-filter_complex_script` is gone; use `-/filter_complex <file>`.
- Phone/WhatsApp footage is VFR: convert to CFR copies (fps=30, -g 30) before cutting. A VFR screen recording stores a frame only when the screen changes, so input -ss into a still screen skips to the next change.
- silencedetect thresholds depend on the room: measure the mean/min level first, don't assume -30 dB. Re-check leftover pauses after loudnorm, which makes the output louder.
- Whisper hides stutters inside one long word and misses fillers. Check long words and sentence starts against the audio envelope.
- Some players report "no audio" on AAC MP4s. For Resolve, deliver .mov with PCM audio.

## Resolve build gotchas (learned on Reel 01, 2026-10-13)
- iPhone HLG clips: Resolve auto-tags Input Color Space "Rec.2100 HLG" and reads them as 30 fps (use a 30 fps timeline). Project colour: DaVinci YRGB Color Managed v2, timeline DWG/Intermediate, output Rec.709 G2.4, **input DRT "Saturation Preserving"** (NOT "DaVinci": that washes HLG out), output DRT "DaVinci", and **working luminance Custom 100** (HDR 1000 turns Text+ white grey).
- Text+ colours are interpreted in DaVinci Intermediate, not sRGB: brand navy #0B1B33 = (0.005, 0.046, 0.137), gold #E3B04B = (0.485, 0.421, 0.216). Grade with tiny CDL *offsets* (e.g. 0.004/0/-0.006); a CDL slope of 1.04 in DWG is far too strong.
- Titles: InsertFusionTitleIntoTimeline can't pick a track, so build each card in its own nested timeline (`GFX_xx`) and place that via AppendToTimeline clip_infos (track_index/record_frame). Default title length is 150 frames: for longer holds, place a second instance back to back. Fusion Point inputs (Center) need a list `[x, y]`. Nested timelines composite with transparency.
- Captions: import the SRT, add a subtitle track first, then append with plain `clip_ids`. It lands at SRT times **only if the timeline is still empty**: AppendToTimeline puts it after the last item. So append the SRT *before* any other clip (on Reel 04 I had to clear and rebuild). **Appending the SRT with clip_infos crashed Resolve.** Subtitle style can't be set via the API, so the user styles the track once in the Inspector.
- AppendToTimeline end_frame is exclusive. Stock source frames are in the clip's own fps.
- The MCP auto-archives timelines as `*_archived_vNN`: move them to the Archive bin at the end.
- Frame captures leave the render format on JPG: reset to mp4/H264 afterwards (preset "Instagram Reel 1080x1920" exists in Land Reel 01).
- Punch-ins: ZoomX/Y 1.15 + AnchorPointY ≈ face offset from centre (326 px for a head-to-knee framing) keeps the face in place. Only zoom pieces that are actually visible (not under B-roll).
- Graphics over a talking head go at chest height, not above the head (they collide with the hairline once zoomed).
- Whisper large-v3 regularly skips whole stretches of speech: compare the speech envelope with the transcript coverage and re-transcribe gaps by range (`scripts/transcribe_ranges.py`). `python -I` ignores PYTHONUTF8, so use `-X utf8`.
- Helper scripts: `scripts/pexels_search.sh "<query>" portrait|landscape N` | `scripts/preview_sheet.sh out.png workdir` (contact sheet to pick B-roll) | `scripts/envelope.py` (room level + pauses) | `scripts/voice_clean.py` (voice chain, -14 LUFS) | `scripts/plan_reel02.py` (pieces + zoom, captions SRT, gfx/B-roll/SFX timings) is the template for the next reel.

## Current client work (from 2026-10-13)
- Videos for a marketing company that sells land (plots), all in **Hyderabad, Telangana**: prices in sq yd (gaj) / guntas / acres. We are only the editors: no legal/compliance commentary; show client-supplied details as given. Audience: buyers in India, NRIs (especially in the Gulf) and Gulf nationals (Emiratis, other Arabs). Videos are mostly spoken in Hindi/Urdu; the captions are my English translations (workflow in `instagram-reels-editing` §4).
- Edits must look professional and suit the topic (premium real-estate style guide: `land-marketing-video` §5).
- Playbooks in .claude/skills/: `land-marketing-video` (story, Hyderabad specifics, style guide, plot/map graphics), `instagram-reels-editing` (9:16 specs, safe zones, retention, Hindi/Urdu → English captions, music) and `stock-broll-sourcing` (sites that work from here, search terms, preview → pick → file).
- Internet use for B-roll, music, SFX, icons, fonts and maps is pre-approved. Downloads go in assets/stock/{video,music,sfx}/, logged in assets/stock/SOURCES.tsv.
- `assets/reels_safe_zone_1080x1920.png`: transparent safe-zone guide (red = UI-covered, yellow = 3:4 grid-cover crop). Put it on a disabled top track; never render it.
- The client is **Felix Real Estate** (presenter: Abid Razvi, Managing Director). **Every reel** gets the Felix logo bug and the Felix outro from `assets/brand/` (placement in `land-marketing-video` §6). Pop-up texts must be motion graphics, never text on a box, and since 2026-11-04 they follow the **editorial system** (`.claude/skills/editorial-motion-graphics`: ivory Fraunces serif, tracked Geist labels, gold hairlines, masked reveals, soft scrims; kit `scripts/editorial_mg.py`). The yellow League Spartan / Lucida Fax look with black strokes, stickers and slaps was rejected as "genz vibe" (`land-marketing-video` §5b).
## Finished reels 02-06 (all uploaded; footage, work files, renders and used B-roll cleaned out 2026-10-18 → Recycle Bin)
- Kept as templates: the HyperFrames source (index.html, no renders) of every pop-up/cover project in `videos/`. Start a new reel's pop-ups by copying one, then change the animation language. **The user's final reels use these HyperFrames overlays (alpha .mov on its own track), not Fusion GFX timelines.**
  - `reel02-popups` (first template) · `excuses-popups` · `sayno-popups` (balance, crash chart + glitch, decode scramble, NO stamp, loop flip) · `rain-popups` (water language: raindrop letters + ripples, draining drop gauge, tracking-in, sapling/drop icons) · `rain-explainers` (illustrated cross-section diagrams: CC-road runoff, farmhouse harvesting) · `dilse-popups` (line art: self-drawing heart/head icons, needle gauge, ECG, circuit traces, YES/NO toggle).
  - Covers: `excuses-thumb`, `sayno-cover`, `rain-cover`, `dilse-cover` → 1080x1920 + 1080x1440 grid PNG, presenter cutout via `hyperframes remove-background` (frame/cutout PNGs were deleted; grab a new frame).
- Typical track layout used: V1 the user's compound clip (Timeline 1 stays untouched; build on a duplicate) · V2 B-roll (5-9 NEW Pexels clips per reel, topic-matched, Indian settings) · V3/V4 HyperFrames pop-ups/explainers · logo · outro · A2 music (~15 dB under) · A3-A5 SFX matched to the pop-up language. Captions SRT only for lines no pop-up covers. Each reel also got a post caption text + cover.
- B-roll already used is listed in `assets/stock/SOURCES.tsv` (the files themselves were deleted): never download those again. Stock music/SFX in assets/stock may be reused.
- Old Resolve projects (Felix Reel 02, excuses, sayno, rain, dilse) still exist in the Resolve database but their media is now offline. `assets/brand/Reel01_archive.drp` has the OLD washed-out colour setting: never start from it.
- Gotchas (Reel 05): a HyperFrames re-render to a file Resolve has imported fails silently (file locked); always render to a new name (`_v2`, `_v3`) and swap the clip. A PNG still appends as only 150 frames and can't be trimmed: render the logo to an alpha ProRes of the exact length (`assets/brand/felix_logo_bug_1785f.mov`). Mixkit SFX downloads get connection resets after ~10 requests in a row; space them out.

- Gotcha (Reel 06): on a seated desk shot the face sits LOW (y ≈ 870-1250), so "chest height" is in the UI zone. Flank the head left/right or arc above it instead; grab a gridded frame before placing pop-ups.

## Starting a new Felix reel (recipe from Reel 02)
- **Colour (user complaint 2026-10-15: "bright and washed out"):** iPhone HLG footage through Input DRT "DaVinci" into a 100-nit timeline loses saturation and looks flat and grey. Project setting **Input DRT = "Saturation Preserving"** (output DRT stays DaVinci, working luminance Custom 100). The white Felix office is also simply very bright in HDR→SDR, so every footage clip (V1) gets CDL **Offset -0.09 (all channels), Saturation 1.12** on node 1. Target on a mid-shot: average luma ≈ 160/255, shadows (YLOW) ≈ 75-80, SATAVG ≈ 15 (measure the rendered frame with ffmpeg signalstats; before the fix it was 183 / 100 / 8.7). Check B-roll separately. Never "fix" it by changing the user's adjustment-clip grade: it isn't the cause. The source files are never modified (verify with md5sum if the user asks).
- New project = `import_project assets/brand/Felix_reel_template.drp` (Reel 02, already has the fixed colour settings, the graded adjustment clip, logo, outro and the animated pop-up timelines to duplicate) under the new name. Then duplicate a reel timeline and delete everything except the **Adjustment Clip** (the user's grade: one node with Primary Balance + Log Grade + Color Slice; it can't be rebuilt via the API, so always carry it this way) and the Felix logo. Delete old media/timelines, relink logo + outro to `assets/brand`.
- Track order: V1 footage · V2 B-roll · V3-V5 pop-ups · V6 adjustment clip (grade) · V7 logo · V8 Felix outro (ABOVE the adjustment clip so the brand card isn't graded; the outro is silent, so music runs under it).
- Timeline items can't be trimmed or keyframed on Resolve 21.0 (`add_keyframe` on a timeline item fails). Put any animation inside the Fusion comps.
- Audio volume can't be set via the API either: bake gains into WAVs with ffmpeg (`scripts/voice_clean.py` for the voice, -14 LUFS; music ~15 dB under; SFX gain copies `r02_*.wav`).
- Whisper skipped 19.5-32 s of IMG_4203 too: always check coverage against `scripts/envelope.py` and fill gaps with `scripts/transcribe_ranges.py`.
