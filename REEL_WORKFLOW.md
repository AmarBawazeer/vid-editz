# Felix reel workflow: how Reel 0439 was built (hand-off)

Written for: an editor who will make the next Felix reel with Claude Code on a Windows machine, using DaVinci Resolve Studio.
This is the recipe behind the "Mission Chabutra" reel (0439). Follow it in order. Every step names the script that does it.

---

## 0. The rules that matter most (user feedback, do not skip)

| Rule | Why it exists |
|---|---|
| The deliverable is an editable Resolve timeline. Never burn graphics or captions into footage. Only the final render is flat. | The user changes wording and timing later. |
| Never touch the user's own cut (`Timeline 1`). Build on a duplicate named `<reel> Edit`. | Their 15 pieces and their Adjustment Clip (grade) must survive. |
| Their grade is the Adjustment Clip. Everything that shows footage goes UNDER it. Graphics go above it. | Any regrade then recolours everything alike. |
| Every jump cut is covered: B-roll, zoom-through or punch-in. The cut sits inside a fully opaque stretch, at least 6 frames from any dissolve. Zoom-throughs peak exactly on the cut. | User rule 2026-11-07. |
| Captions: English, 2-3 words per cue, white fill with a black OUTER stroke. Never a plain SRT. Never under a pop-up. | User rules 2026-11-07. |
| Pop-ups: bold, big, no plate, no scrim, no glow box. White serif with a black outline and gold key words. | "The graphics aren't visible" (2026-11-07). |
| Logo = `assets/brand/Felix Only Logo.png` with a soft drop shadow, top right, full reel length. | User rule 2026-11-07. |
| No music bed unless the user supplies a song link. SFX only. | User rule 2026-10-21. |
| Borrowed footage: blur ONLY the main subjects' faces, never credit the source, show 16:9 footage whole (not cropped to 9:16). | User rules 2026-11-08. |
| Sound: no sharp "sword" swish and no whistling whooshes. Use the synthesized air whoosh (`scripts/air_whoosh.py`). | User rules 2026-11-08. |
| One GPU-heavy render at a time. Never run two editors rendering at once (the GPU is 4 GB). | User rule 2026-11-07. |
| Post caption: save the user's own words verbatim, plus a complete English version. | User request 2026-11-08. |

---

## 0a. The standing brief (user, 2026-11-14, reel 0554: "you know what I want, just label them in better words")

When the user hands over a raw clip and says "do your thing", this is the order. Each item has a proper name so the user can ask for it by name.

| Name | What it means | How it is built |
|---|---|---|
| **Tight cut** | Zero pauses, no fluffed takes, nothing that drags. | `work/make_plan.py`: every pause of 0.23 s or more goes, 2 frames of air each side. Gaps of 4 frames or less stay (not worth a jump cut). |
| **Hook** | The first 2 seconds must stop the scroll. | Open on the strongest line with a depth title and a low impact. |
| **Depth titles** ("3D words", "word behind the person") | A giant key word that sits BEHIND the presenter. Two or three per reel, in the opening part only. Never more. | `gfx/behind` + `work/make_cutout.py` (presenter cut out of the Camera clip, on the Cutout track above the word). Place the word so his head hides only the bottom third of two or three letters. |
| **Cinematic pop-ups** | Professional, calm, premium. House look: white Fraunces with black outline, gold italic key words, letter shadow, no plate. Motion: focus pull, slow push, one gold streak on hero lines. No bounces. | `work/gen_gfx.py` (0554 is the template). |
| **Real-photo stills** | Any object a graphic shows is a real photograph, cut out. Never an emoji, icon or clip-art. | Pexels photo search, `rembg` (`isnet-general-use`, system Python), `still()` in `gen_gfx.py`. Lock-up: photo left, two lines right; or photo above one line. Fade a cropped edge (`fade_top`). Log in SOURCES.tsv. |
| **Editable grade** | The look lives on ONE Adjustment Clip over all footage-type tracks. The user can change it, reset it or delete it. The original clip and every other clip keep their colours. | `scripts/adjustment_clip_drt.py` makes a .drt with one blank Adjustment Clip of the exact length; `build_<reel>.py` imports it as `<reel> Edit`, inserts the footage tracks under it and sets one CDL on it. Never put a CDL on a source, Camera or B-roll clip. |
| **Hidden cuts** | No visible jump cut, and NO held zoom (user, 2026-11-15: "you are zooming in on Abid too much, I was only asking you to cover up the cuts"). The footage stays at native framing (scale 1.0) for the whole reel. | ONE move in ONE direction per cut (user, 2026-11-15: the in-and-out crash zoom "looks random, he is just popping in and out; zoom in before a clip then zoom out after that"): push in through one cut (1.0 to 1.15), play the next piece close, pull out through the following cut (`videos/0562/work/make_zoomcut.py` v2, one clip per close stretch on the Cut FX track), or B-roll that is fully opaque across the cut (`make_broll.py --check`). No Camera track, no punch-ins, no slow pushes (0554's `make_camera.py` is retired). |
| **Face circle** | While B-roll fills the frame, his live face stays on screen in a gold-ringed disc, lower left. On every B-roll. | `work/make_circle.py`, from the RAW source, on its own track under the grade. A jump cut under the B-roll dissolves inside the disc. |
| **Sound** | Toneless air whooshes and a few low impacts. No music unless asked. | `work/sfx_<reel>.py`. |

Also always: Felix logo, outro with a fade-in, film grain on its own track, cover, medium post caption, NOTES.md. Vignette: 0554 had a bottom-half one; on 0562 the user said "no need for a vignette", so leave it out unless asked.

Graphics colour (user, 2026-11-15): not only white and gold. Gold = the hero, red = the excuse or warning, green = the action (`*gold* !red! +green+` in `gen_gfx.py`). Behind-words get a blurred, dimmed Backdrop clip under them (`make_backdrop.py`).

Graphics placement (user, 2026-11-15, reel 0562): on a seated desk shot use BOTH free areas, above his head and on the desk below him (0562: top band y 262-560, desk band y 1340-1600). Motion: "dynamic while staying professional" (slams on hero lines, side-ins, strike-throughs, drawn gold rules, growing bars; still no bounces). Newest script set: `videos/0562/work/`.

---

## 1. Setup (once per reel)

1. Open the user's Resolve project. Make sure the project is named after the reel (here: `chabutramission`).
2. Check the timeline: `Timeline 1` should be the user's cut (V1 footage, V2 Adjustment Clip, A1 voice). Do not edit it.
3. Put the new footage in `videos/<reel>/` and create `work/`, `renders/`, `broll/`, `gfx/`, `audio/` folders.
4. Transcribe the audio. It is Hindi/Urdu, so use language `hi`:
   - `python -X utf8 scripts/transcribe_file.py <16k.wav> <words.json> hi`
   - Extract the 16 kHz mono WAV with ffmpeg first: `ffmpeg -i graded.mov -ac 1 -ar 16000 ref16k.wav`.
   - Transcribe the RENDERED cut, not the raw clip, because the user tightens cuts.
5. Check for gaps. Whisper drops whole stretches and sometimes hides a sentence inside one long "word". Run `python -X utf8 scripts/envelope.py ref16k.wav env.npy -38` to find the speech and pauses. Re-transcribe any gap by range with `scripts/transcribe_ranges.py` (`in.wav out.json hi a-b [a-b ...]`). Check the first 7 seconds of every reel by range.
6. Write the English translation and timing as a cue list in `work/gen_gfx.py` (`CUES`). Keep every cue to 3 words or fewer. Assert this in the script.

Machine notes: the Python for Resolve is the system Python (`python -X utf8`). The WhisperX venv is at `~/.cache/video-editor/whisperx-venv`. Activate the tool PATH with `source scripts/env.sh` before any ffmpeg or transcription command.

---

## 2. Render the sources from Resolve

`videos/<reel>/work/render_src.py` (copy it from 0439 and change the project name):

- `graded.mov`: the user's Timeline 1 with its grade, ProRes 422 HQ, with audio.
- `raw_v1.mov`: the raw footage only. It comes from a temporary duplicate with the Adjustment Clip deleted, which is then removed. Do not use `SetTrackEnable` for this, it is unreliable.

Run it with `python -X utf8 videos/<reel>/work/render_src.py`. Use `raw_v1.mov` for anything that gets cut again (zoom-throughs, cutouts).

---

## 3. Find and prepare borrowed footage (only if the script needs real footage)

Search YouTube with yt-dlp (`C:\Users\user\.local\bin\yt-dlp.exe`, add that folder to PATH):

- Search: `yt-dlp --flat-playlist --print "%(id)s|%(view_count)s|%(duration)s|%(title).90s" "ytsearch12:<topic>"`
- Shorts hashtag pages often give vertical clips: `https://www.youtube.com/hashtag/<tag>/shorts`.
- Download only the seconds you need: `yt-dlp -f "bv*[height<=1080]+ba/b" --merge-output-format mp4 --download-sections "*0-90" -o "<name>_%(id)s.%(ext)s" <url>`.
- Log each source in `assets/stock/SOURCES.tsv` (file, URL, the seconds used).
- Reject news-template clips (anchor in a studio, text plates, channel bugs). In 0439 every vertical Short was one of these.

Then build the B-roll with `videos/0439/work/make_broll.py` (copy it and change the clip list):

1. The source is cropped to a 16:9 window that leaves the channel logo out (`CX0, CY0, CW, CH`).
2. The faint watermark is inpainted with a static mask (`wm_mask()`).
3. Faces: OpenCV YuNet (`assets/models/face_detection_yunet_2023mar.onnx`, system Python has `cv2`). Keep a detection only if its score is at least 0.75, it is 26-175 px wide, it persists in at least 5 of the 11 nearby frames, and it is among the top 2 per frame. Blur only those, with a tight feathered ellipse.
4. `MANUAL` tracks: for main subjects that the detector drops (profile, camera whip), give keyframes `(frame, source x, source y, face width)`. `NO_AUTO` switches auto-detection off for frame ranges where it gives false hits (headlights, posters).
5. Check every clip with `--debug` (draws the ellipses instead of blurring). Look at contact sheets, then at full-size frames. Keep fixing until no face shows.
6. Compose: the 16:9 window fitted to 1080 px wide, centred over a blurred, darkened copy of itself. No 9:16 crop.
7. Dissolves: 8 frames in and out, as ProRes 4444 with alpha. Run `python -X utf8 videos/<reel>/work/make_broll.py --check` first. It prints OK or BAD for every cut.

Naming: every re-render gets a new version (`_v3`, `_v4`). Never overwrite a file Resolve already has in the pool. Resolve shows it offline or stale.

---

## 4. Build the timeline in Resolve

Run `videos/<reel>/work/build_<reel>.py` (copy `build_0439.py`). It does this:

1. Duplicates `Timeline 1` as `<reel> Edit`.
2. Adds the footage-type tracks UNDER the Adjustment Clip: `AddTrack("video", {"index": n})` inserts at slot n.
3. Track order, bottom to top:

   V1 footage (the user's pieces) · Cut FX (zoom-throughs) · B-roll · Grade (Adjustment Clip, the user's) · Pop-ups · Captions · Logo · Outro · Safe zone (disabled)

   Audio: A1 voice (the user's) · SFX transitions · SFX graphics.

4. Places one clip per element and per caption cue, so each stays editable. The punch-in is `ZoomX/ZoomY 1.15` on the piece you need.
5. Places the SFX beds with `mp.AppendToTimeline` in their own call. Never link them to the voice.
6. Prints every track. Read the output. Audio deletes can silently take other clips from the same call, so count each track after every delete and re-add what vanished.

Other scripts in the folder:
- `swap_sfx.py "<track name>" <file in audio/>`: swap one SFX bed.
- `render_check.py`: render `<reel> Edit` to `work/resolve_check.mp4` for a QA look.
- `tidy_pool.py`: remove superseded versions from the `<reel> build` bin.

Resolve API limits (version 21.0): clips can't be trimmed or keyframed through the API, and audio volume can't be set. Bake gain into the WAV with `sfx_<reel>.py`. Subtitle style can't be set either, so captions are overlay clips, not an SRT.

---

## 5. Zoom-throughs (cover a jump cut)

`videos/<reel>/work/make_zoomcut.py <raw_v1.mov> <out_dir> <cut>[:z0:z1[:peak]] ...` (copy from 0435 or 0439). It renders 11 frames of accelerating zoom and blur into the cut, then decelerating zoom out of it. Put each one on the Cut FX track at `cut - 5`.

---

## 6. Pop-ups, captions and the logo (HyperFrames)

Pop-ups and captions are HyperFrames projects written by `videos/<reel>/work/gen_gfx.py` (copy from 0439). It uses the kit `scripts/editorial_mg.py` and the house look described in `.claude/skills/editorial-motion-graphics/SKILL.md`. Current look (user rules 2026-11-07):

- White serif (Fraunces, weight about 760), 10 px black outer stroke: `-webkit-text-stroke: 10px #000; paint-order: stroke fill`.
- Key words in gold `#F4C430`, italic.
- Layered drop shadow on the letters only. No plate, no scrim, no glow box.
- Labels: 40 px, weight 800, tracked caps, black stroke.
- Animations: nothing starts within 6 frames of a cut or inside a zoom-through. Use the reading-time guard in `gen_gfx.py`.
- Captions: Poppins Bold, white fill, black stroke only outside the letters (stroke width 20 under the fill). 2-3 words per cue. No caption while a pop-up is on screen.

Render each project to alpha ProRes, with a NEW file name every time:

```
cd videos/<reel>/gfx/popups
npx --yes hyperframes@0.8.160 render --format mov -o ../../renders/popups_v2.mov .
```

Do not use `hyperframes snapshot` to check overlays. Its PNGs are opaque, so they cannot be laid over footage. Check the alpha .mov instead, with an ffmpeg preview.

Logo: take a frame of `assets/brand/Felix Only Logo.png` with the shadow (the 0435 `logo_only_shadow_1442f.mov` is the source) and loop it to the exact reel length with ffmpeg (`-loop 1 -frames:v N -c:v prores_ks -profile:v 4444 -pix_fmt yuva444p10le`). A still from Resolve appends as 150 frames only.

Outro: `renders/outro_fadein_v1.mov`, an alpha fade-in that starts about 8 frames before the last spoken word.

---

## 6a. Fonts (exact files, all in `assets/fonts/`)

| Use | Family in the HTML | File | Settings used |
|---|---|---|---|
| Pop-up headlines (white) | `EdSerif` (embedded by the kit) | `fraunces/Fraunces[SOFT,WONK,opsz,wght].ttf` | weight 760, opsz 144, SOFT 0, WONK 0 |
| Pop-up key words (gold italic) | `EdSerifI` | `fraunces/Fraunces-Italic[SOFT,WONK,opsz,wght].ttf` | weight 720, italic, colour `#F4C430` |
| Labels (tracked caps) | `EdSans` | `geist/Geist[wght].ttf` | weight 800, letter-spacing .16em, 40 px |
| Captions | `CapPop` (embedded in `gen_gfx.py`) | `poppins/Poppins-Bold.ttf` | weight 700, 70 px, stroke 20 px under the fill |
| Cover headline | Fraunces + Geist via PIL | same files | `font()` in `cover.py` |

Rules:
- The kit embeds the fonts as base64, so renders look the same on every machine. Do not rely on an installed font.
- Before rendering, check that each headline fits the frame. The kit's `fit()` shrinks a line until it is 940 px wide or less.
- Unused files in the folder (League Spartan, Instrument Serif, Permanent Marker) are from older reels. Do not use them for Felix work. The user rejected the yellow League Spartan look.
- The Hindi/Urdu transcript stays in Devanagari/Nastaliq only in the post caption. On screen, captions are English.

## 6b. Animations (the motion grammar, from `scripts/editorial_mg.py` and the 0439 `gen_gfx.py`)

Every entrance and exit is built from these, so the reel moves consistently:

| Move | What it does | Timing used on 0439 |
|---|---|---|
| `rise` (headline line) | Text rises out of its mask (`yPercent 110 -> 0`) and fades in | 0.7 s, `expo.out` |
| `sink` (exit) | Text sinks back into its mask and fades | 0.38 s, `power2.in` |
| `pop` (number "12 AM") | Scales from 0.6 to 1 with a small overshoot | 0.55 s, `back.out(1.6)` |
| `lab` (label) | Fades in and drifts up 18 px | 0.5 s, `power2.out` |
| `out` (exit of a group) | Each line sinks in turn, 0.04 s apart; labels fade | exit 0.3 s |
| hairline rule | Grows from its centre | 0.7 s, `power3.inOut` (kit `rule()`) |

Timing rules:
- Hold every line long enough to read it. Reading time is about 0.35 s plus 0.25 s per word, with a minimum of 0.9 s. `hold_check()` in `editorial_mg.py` warns when a hold is too short.
- The label comes in first, then the headline, then the second line about 0.7 s later, then the exit. This order gives one hero element at a time.
- Nothing starts within 6 frames of a cut, and nothing starts inside a zoom-through window. `gen_gfx.py` prints `WARN` if it does.
- The composition must end with `tl.set({}, {}, DUR)`. Without it the render stops at the last tween.
- An element that is parked below its mask can leak specks. Fade its opacity in together with the rise (the `rise` above does this).
- Do not animate pop-ups with bounces or shakes. The user rejected that look as "Gen Z" (2026-11-04). The only allowed overshoot is the `pop` on a single hero number.

## 7. Sound (SFX)

- Make every whoosh with `python -X utf8 scripts/air_whoosh.py`. It gives `air-whoosh_short.wav` (0.7 s) and `air-whoosh_long.wav` (1.4 s): noise through a 3-pole low-pass that sweeps 250-1300 Hz, with no tone. Do NOT use the stock mixkit whooshes. They sound like a sword or a whistle.
- Levels used on 0439: pop-ups -37 dBFS, B-roll entries -32, zoom-throughs -29, punch-in -33, outro (long) -28.
- Hits that worked: the wood-hit (lathi), the clock tick and the cinematic impact for a number.
- `sfx_0439.py` lists every hit as `(file, hit second, peak dBFS, reason)` and bakes the two beds. Copy it and change the list.
- No music bed. Only add music if the user supplies the link, and then sit it about 15 dB under the voice.

---

## 8. Cover (thumbnail)

`videos/<reel>/work/cover.py` (copy from 0439):

1. Grab the graded frame where the presenter looks at the camera (use a contact sheet of about six frames around the key line).
2. Cut him out of a short clip around that frame: `npx --yes hyperframes@0.8.160 remove-background seg.mp4 -o cutN.mov`.
3. Big navy word behind his head (the cutout goes in front), a soft fade at the bottom, the headline in white plus gold italic with a layered shadow, and the Felix logo top right.
4. Keep the type inside the 3:4 grid crop (y 240-1680). Write `cover_1080x1920.png` and `cover_grid_1080x1440.png`.
5. Place the big word so it clears the logo bug (x 612-1000, y 50-295). Put it over the head, not above it.

---

## 9. Check, then hand over

1. `render_check.py`, then look at frames at each cut and at each pop-up. Check that nothing shows "Media Offline" and that no face is visible in the B-roll.
2. `tidy_pool.py` removes stale versions. Keep the current ones only.
3. `project_manager save` in Resolve.
4. Write `videos/<reel>/post_caption.txt`: the user's own Hinglish text verbatim, then the English version, then the hashtags. Do not add a source credit when faces are blurred (user rule 2026-11-08).
5. Write `videos/<reel>/NOTES.md`: what changed and why. Then the next reel can be checked against it.
6. The final deliverable is the Resolve timeline. Make a flat MP4 only when the user asks. Render it from Resolve, not with ffmpeg.

---

## 10. Common gotchas (each one cost time once)

- Resolve media offline: a re-rendered file under the same name is ignored. Always write `_vN`.
- A jump cut that a dissolve straddles: move the dissolve, not the cut.
- SetTrackEnable for renders is unreliable. Use a temporary duplicate with the other clips deleted.
- The B-roll face detector sees giant false "faces" on motion-blurred frames. Use the width limit (175 px) and the score threshold (0.75).
- Headlights and posters score 0.55-0.74 with YuNet. They are the main source of "blur going out of control".
- A profile or turned head is missed by the detector. Use a MANUAL track.
- A label that sits on top of the footage is unreadable. Put the label under the footage window, around y 1296.
- Frames with a camera whip need either a manual track or `NO_AUTO`. Check them at full size.
- Hyperframes render: `lint: 3 errors` is a warning, not a block. The render still runs. "drawElement capture failed" then falls back to screenshot capture, and that works.
- Whisper: check the first 7 seconds by range. Re-transcribe any gap.
- Post caption: keep the user's words exactly as typed.

---

## 11. Files in this project that this recipe uses

| File | What it does |
|---|---|
| `scripts/resolve_api.py` | Connects to Resolve, finds clips and tracks by name |
| `scripts/transcribe_file.py`, `transcribe_ranges.py` | WhisperX transcription (CPU) |
| `scripts/envelope.py` | Speech envelope and pauses |
| `scripts/air_whoosh.py` | Synthesizes the toneless whoosh |
| `scripts/editorial_mg.py` | HyperFrames kit for pop-ups |
| `assets/models/face_detection_yunet_2023mar.onnx` | Face detector |
| `assets/brand/Felix Only Logo.png` | The logo |
| `videos/0439/work/*.py` | The reel-0439 scripts, to copy for the next reel |
| `videos/0554/work/*.py` | The newest full set for a raw-clip reel (plan, face track, camera, B-roll, face circle, cutout, graphics with photo stills, SFX, build with the Adjustment Clip, cover). Copy these first |
| `scripts/adjustment_clip_drt.py` + `assets/brand/adjustment_clip_blank_1003f.drt` | Makes the timeline file that carries one blank Adjustment Clip of any length |
| `.claude/skills/felix-reel-resolve-build/SKILL.md` | The same steps in skill form for Claude |
