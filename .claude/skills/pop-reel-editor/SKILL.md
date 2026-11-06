---
name: pop-reel-editor
description: Edit talking-head Instagram Reels / Shorts in the premium "pop reel" house style and deliver an editable DaVinci Resolve timeline - giant words behind the speaker (person cutout in front), a gold face circle over full-screen B-roll, fading kinetic text lines, prices and numbers on screen, stock photo stickers, top-sliding overlays with a faded edge, soft SFX, a fading end card, a matching 1080x1920 thumbnail and the post caption. Use whenever someone asks to edit a talking-head reel, wants a speaker video to "pop", mentions words behind the person, a face circle, a cutout, pop-ups, motion text or B-roll on a vertical video, or asks to repeat this style, even if they don't name it. Needs Claude Code on a computer with DaVinci Resolve Studio.
---

# Pop reel editor

On this machine editing happens in Lumen: follow the mapping in `lumen-editing` wherever this says Resolve. The Resolve-bound scripts below don't apply there. The look and the ground rules are unchanged.

A style and a working pipeline for talking-head reels. The look is calm, premium and clean: one font, white and gold, soft shadows, no boxes, no bounce. Everything lands in Resolve on its own named track, so the editor can still change anything.

The pipeline: Resolve holds the cut. Whisper gives word times. HyperFrames renders the graphics as transparent layers from one data file. Python places the layers on a duplicate timeline.

## First time on a machine or for a new client
1. Run `python <this skill>/setup_project.py <project folder>`. It creates the project (`scripts/`, `videos/_kit`, `videos/_cover`, `videos/_template`, `assets/`, `brand.json`) and lists what is missing. Fixes are in [references/setup.md](references/setup.md).
2. Fill `brand.json` with the client's name, speaker, logos, end card and any no-go topics ([references/brand-setup.md](references/brand-setup.md)). Ask for what is missing. If they have no end card or logo, set it to `null` and carry on.

Run every command below from the project folder. In Git Bash, run `source scripts/env.sh` first (`$VPY` = the transcription venv python, `$RPY` = system python).

## Ground rules (these come from real client corrections, so hold to them)
- **The deliverable is an editable Resolve timeline**, every element on its own named track. ffmpeg renders are previews only. Make a flattened MP4 only when asked.
- **Never touch the user's cut.** They cut in Resolve; you build on a duplicate. Find tracks and clips by name, never by index, because users rearrange them. Once they have touched your timeline, refill only the tracks you changed (`swap_tracks.py`). A rebuild wipes their logo stretch and punch-ins.
- **No colour grade or LUT** unless asked. Footage stays as shot.
- **Music is per reel.** Ask, or suggest 3-6 songs and leave the Music track empty. Business accounts often add music in the app.
- **B-roll must match what is being said at that moment.** A clip that looks good but has nothing to do with the words reads as random. If nothing fits, stay on the speaker.
- **Graphics are real stock**, photos and video, never AI-generated images. They looked generic next to real footage.
- **Zoom in on B-roll before using it.** Check what people hold, signs, phone numbers, symbols and anything on the client's `no_go` list. A thumbnail hides these.
- **Show client facts exactly as given.** Prices, numbers and names match the audio letter for letter. If a word is unclear, ask. Never guess a number. Follow the script's wording if there is one, and Whisper's timing.
- **Re-renders always go to a new file name** (`_v2`, `_v3`). Resolve locks imported files, and a re-render to the same name fails silently.
- **Low-work requests stay low-work.** If the user asks for only a logo and prices, do that. The full kit is the menu, not a requirement.

## The work, in order

### 1. Reference and transcript
```bash
bash scripts/new_reel.sh <reel>                                   # new project folder from the kit
python -X utf8 scripts/resolve_ref.py videos/<reel>/work          # ref_full.mp4 + ref16k.wav of the footage track
$VPY -X utf8 scripts/transcribe_file.py videos/<reel>/work/ref16k.wav videos/<reel>/work/words.json hi
```
Use the speech's language code; `hi` also works for Urdu and Hinglish. Whisper regularly drops whole stretches: compare it with `scripts/envelope.py` and fill gaps with `scripts/transcribe_ranges.py`.

Check the timing against Resolve. Smooth Cut transitions make the timeline run a few frames earlier than `ref_full.mp4`, so match a frame with `resolve_still.py` and shift the word times if needed.

Foreign-language speech becomes natural on-screen English, phrase by phrase, not word for word: [references/speech-to-lines.md](references/speech-to-lines.md).

### 2. Storyboard
Make a beat table as you go: time, what is said, on-screen line, graphic, B-roll, SFX. Use stills from the timeline where you can. Publish it as a page so the user can answer per beat ("3 remove circle", "8 make it red"). Apply those answers exactly.

### 3. Footage for the kit
```bash
python -X utf8 scripts/resolve_graded.py videos/<reel>/work videos/<reel>      # graded.mov + assets/footage.mp4
(cd videos/<reel> && npx --yes hyperframes@0.8.160 remove-background work/graded.mov -o renders/cutout_v1.mov)
$VPY -X utf8 scripts/face_track.py videos/<reel>/renders/cutout_v1.mov videos/<reel>/face.js
```
The cutout runs on CPU at about 2-4 fps and the file is huge (12 s came to 670 MB), so trim to the ranges you need on long reels. It keeps chairs and desks unevenly: if a chair flickers, use `scripts/chair_fix.py`.

Grab a gridded frame to see where the head sits: `ffmpeg -i work/ref_full.mp4 -vf "drawgrid=w=100:h=100:c=white@0.4" -frames:v 1 work/grid.png`.

### 4. Fill `data.js` and render
`data.js` holds all content; `index.html` stays as it is. The exact look of each element, and what was tried and rejected, is in **[references/look.md](references/look.md). Read it before filling `data.js`.** Set `data-duration` on `#root` in `index.html` to match `duration` in `data.js`, because the render length comes from that attribute.
```bash
cd videos/<reel> && npm run check
npx --yes hyperframes@0.8.160 render --variables '{"layer":"front"}'  --format mov -o renders/<reel>_front_v1.mov
npx --yes hyperframes@0.8.160 render --variables '{"layer":"behind"}' --format mov -o renders/<reel>_behind_v1.mov
npx --yes hyperframes@0.8.160 render --variables '{"layer":"circle"}' --format mov -o renders/<reel>_circle_v1.mov
```
Render only the layers the reel uses, and check frame counts with ffprobe afterwards.

### 5. B-roll, overlays, sound
- B-roll sourcing and preparation: [references/stock.md](references/stock.md).
- Overlays from the top, phone band, punch-ins, rapid-fire shots, end card fade: [references/look.md](references/look.md).
- SFX levels and music: [references/sound-cover-caption.md](references/sound-cover-caption.md).

### 6. Build
Fill `reel.json` (`videos/_template/reel.json` shows every field), then:
```bash
$VPY -X utf8 scripts/sfx_bake.py videos/<reel>                    # gain-baked WAVs + plan.json (Resolve can't set volume)
python -X utf8 scripts/preview_reel.py videos/<reel> videos/<reel>/work/<reel>_preview_v1.mp4 --safe
python -X utf8 scripts/build_reel.py videos/<reel>                # duplicates source_timeline, fills the named tracks
python -X utf8 scripts/resolve_still.py videos/<reel>/work 40 140 455   # stills from Resolve itself
```
Tracks, bottom to top: Footage · B-roll · B-roll behind · Behind · Cutout · Desk · Pop-ups · Face circle · Logo · End card · overlays marked `"top"` · Safe zone (off). Audio: Voice · Music · SFX / SFX 2 / SFX 3.

After the user has touched the timeline: `python -X utf8 scripts/swap_tracks.py videos/<reel> "Pop-ups" "Face circle" [SFX Music]`. Bake changed SFX into a new `audio_dir` first.

If a Resolve script hangs with the CPU idle, Resolve itself has probably frozen. Say so straight away and ask the user to end the task, rather than retrying.

### 7. Cover, caption, export
Only when asked, in the order the user asks: [references/sound-cover-caption.md](references/sound-cover-caption.md). Covers are 1080x1920 only.

## Before saying it is done
Look at Resolve stills, not your intentions: the hook, each giant word (head covers it, word bright and readable), each circle (head and shoulders), each sticker (clear of face and logo), every overlay, the end card fade. Check that lines are inside x 70-1010 and clear of the Reels UI, there are no orphan words, every SFX has a reason, and no grade was applied. Say plainly what you could not check, such as audio you have not heard. Tell the user to stretch the logo PNG to `reel_end`, because the API places stills at 150 frames.

Resolve API limits and other traps are in [references/resolve-gotchas.md](references/resolve-gotchas.md). Read it when something behaves strangely.
