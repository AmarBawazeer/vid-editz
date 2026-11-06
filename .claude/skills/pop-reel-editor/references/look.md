# The look, element by element

Coordinates are pixels in the 1080x1920 frame. Times in `data.js` are seconds from the reel start.

## System
- **Type:** Montserrat only. Medium or SemiBold for tracked labels, ExtraBold for lines, Black for giant words.
- **Colour:** white + gold `#f0be4c`, warm near-black `#14110c` behind things, red `#ff3a26` only for alarming words.
- **Finish:** soft layered shadow. No outlines, no boxes or plates behind text.
- **Motion:** soft and still. No bounce, elastic, shake, spin, squash or letters flying in from zero. These read as cartoonish and cheap.
- **Tone:** mature, not Gen-Z. No stamps, polls, question marks or cartoon icons. Fine line art if you need an icon.
- **Felix reels (from 2026-11-04):** the type system above is replaced by the editorial kit in `editorial-motion-graphics` (Fraunces serif + Geist labels + gold hairlines, `scripts/editorial_mg.py`); the placement, circle and behind-word rules here still apply.

## Where things go
- **Logo bug:** x 680-1030, y 50-270. Keep everything else out of it.
- **iPhone side crop:** Instagram cuts the frame edges on iPhones. Keep wide text inside x 70-1010, even if the user says "edge to edge". Bands and backgrounds can still run full width.
- **Reels UI:** covers below y ~1600 and the right edge past x ~960. `assets/reels_safe_zone_1080x1920.png` is the guide (`--safe` in the preview, disabled track in Resolve).
- **Seated desk shot:** the face sits at y ~830-930, so lines go in the lower band (y 1320-1340) or the top band (y 380) over full-screen B-roll.
- **Standing shot:** graphics at chest height. Never over the face.

## Kinetic lines (track "Pop-ups", above the cutout): `lines`
- Keep `motion: "fade"`. The whole line fades in over 0.15 s, holds perfectly still and fades out over 0.2 s. Word-by-word rise and blur was rejected as "floating".
- English, 2-6 words, one idea per line. `*word*` turns the key word gold.
- `stack` = small tracked label between hairlines with a big line under it. Sizes 72-92 px, ExtraBold.
- No orphan words. If a line wraps, shorten the copy or drop the size.
- Lines start on the spoken words and end when the sentence ends. Don't hold them longer.
- Alarming lines: `accent: "red"`.
- Lists are one graphic: stack the items in one block, not separate cards.
- **Prices and numbers:** `stack` or `count`, gold, on the moment they are spoken. A second mention gets a tag such as `label: "Only 2 left"` above the price, in the same place.
- Hooks in caps or a big two-line statement. List items in sentence case.

## Giant words behind the speaker (track "Behind", under the cutout): `behind`
This is the signature effect: the word sits behind the head and the cutout covers its lower part.
- 1-3 per reel, hero words only. Montserrat Black, 300-330 px for short words, about 170 px for 8 letters.
- Give no `y`; the word sits on the head from `face.js`.
- Gold uses a bright gradient, a warm glow, a deep dark halo and a soft dark scrim. Without the scrim, light walls and signs behind the speaker wash the word out. That was a real complaint, so never remove it.
- `color: "red"` for alarming words: they land fast (scale 1.35 to 1 in 0.32 s). Pair with a red line and a hit SFX.
- It only works where the cutout is on: list those frames in `reel.json` under the Cutout overlay's `ranges`. Use the same `ranges` for Behind if a word must stop dead on a hard cut to B-roll.

## Face circle (track "Face circle", top): `circles`
Keeps the speaker on screen over full-screen B-roll. The live footage follows the head through `face.js`.
- **d 560, zoom 0.26** = head, shoulders and a bit of the room. Tighter (zoom 0.5, just the face) "looks cut out".
- Name and title tag only on the first circle.
- Place it on empty parts of the B-roll, usually lower left, never over the subject.
- **No circle over B-roll whose subject is a person's face or body.**
- One circle may run across two consecutive B-roll clips.

## B-roll
- **Full-screen** (track "B-roll") on beats that describe a situation, with a circle.
- **Behind the speaker** (track "B-roll behind" plus the cutout) for place and context words. The cutout loses the desk in front of them, so add a desk matte: draw a polygon around desk and props on a frame, turn it into an alpha overlay of the footage, and put it on a "Desk" track.
- If B-roll needs context to make sense, add a small `style: "label"` tag explaining the link.
- The user's own clips come first when they drop them in the media pool. Use `"clip": "<name>"` in `reel.json`.

## Stock stickers (front layer): `stickers`
Real object photos cut out, showing what the line talks about: a car key on "stuck in EMIs", handcuffs on a warning word. They fade and settle over 0.5 s, then hold still. On the desk under the line or on free wall beside the head, never on the face or the logo.

## Overlays from the top (own track, `"top"` not needed)
A render, aerial or photo shown while the speaker stays visible below it: `scripts/top_overlay.py`. It slides down from the top, holds, slides out, and its bottom edge fades away.
```bash
python -X utf8 scripts/top_overlay.py source.mp4 videos/<reel>/renders/aerial_v1.mov --start 12 --frames 96 --height 700
```
Use `--crop` to cut a wide source down to the subject and `--disclaimer "text"` for a small legal line. Look at the frames first: dark stretches of a source film look murky at this size, so pick the bright parts.

## Call-to-action band (only when asked)
`$VPY -X utf8 scripts/text_band.py "+00 00000 00000" videos/<reel>/renders/phone_band.png` makes big bold text on a 40% black band, fitted to x 70-1010. Convert it to a clip with a fade, or place the PNG on its own track above the end card (mark it `"top"`).

## Punch-ins
On the hero line, ZoomX/Y about 1.15 on that footage piece and the cutout piece over it, so they stay locked. Split the footage at those frames in the source timeline first, then `scripts/punch_in.py` after each build. Zoom only pieces that are visible.

## Rapid-fire shots
For "the work has started"-type lines: 8-10 shots of 9-10 frames each from the user's clips, with one shutter click on each cut. In `reel.json`, give each shot `"clip"`, `"src"`, `"frames"`, `"record"` and, if needed, `"transform"`:
- Punch in on the action with Zoom z at centre (cx, cy), in 0-1 frame units: `Pan = (0.5 - cx) * 1080 * z`, `Tilt = (cy - 0.5) * 1920 * z`.
- Vary the shots: don't repeat a framing, and skip anything that looks empty or unfinished.
- Sound: only the click, 60 ms cut out of a shutter sample with `seg`, not the shutter's reload noise. Add one SFX cue per cut with `hit` on the cut.

## End card
Set `reel_end` to the frame the last word ends. The footage keeps running and a transparent copy of the card fades in over the trailing silence:
```bash
ffmpeg -i assets/brand/end_card.mp4 -vf "fade=t=in:st=0:d=1.2:alpha=1,format=yuva444p10le" -c:v prores_ks -profile:v 4 videos/<reel>/renders/endcard_fade_v1.mov
```
Then `"outro": {"file": "renders/endcard_fade_v1.mov", "src": 0, "frames": 168}`. A hard cut to the card felt abrupt. If the card's start frames are blank, trim them first, and to run footage under a long card, extend the source tail on the timeline.

## Red alarm beat (optional)
For the one scary word in a reel: red line, red giant word, a low hit, and optionally a red light pulse on the wall under the word. Use a stock siren clip's brightness to drive the wash. Blurring the siren itself looked like a smear.
