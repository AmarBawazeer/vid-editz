---
name: editorial-motion-graphics
description: The Felix "editorial" motion-graphics system (user rule 2026-11-04, replaces the yellow Lucida Fax / League Spartan pop-ups that read as Gen Z) - ivory Fraunces serif lines that rise out of a mask, small tracked Geist labels, gold hairlines, soft scrims, no strokes, no boxes, no bounce; its HyperFrames kit (scripts/editorial_mg.py), the motion grammar, layout rules for the Felix shots, the Lumen build recipe for pop-ups, face-circle rings, text-behind titles, captions, SFX and covers, the research behind it and what was tested. Use for the graphics of every Felix reel from now on, together with lumen-editing, land-marketing-video and instagram-reels-editing.
---

> **2026-11-06: Lumen is dropped, edits happen in DaVinci Resolve.** The look, kit and motion rules below still apply. Where a step says Lumen: render pop-ups/rings/text-behind words as HyperFrames alpha ProRes 4444 `.mov` overlays (own track each, new file name per re-render), captions as an SRT subtitle track or Text+ in the same Geist/ivory style, SFX on their own audio tracks, check with `timeline_frame capture`.

# Editorial motion graphics (Felix house style v2)

**Why this exists.** On 2026-11-04 the user reviewed the IMG_0357 / IMG_0359 reels: "i like your vid but ... the animation graphics and stuff still have a genz vibe". What read as Gen Z: bright yellow `#ffd21f` League Spartan Black with 8-11 px black strokes, Lucida Fax italic, paper-collage stickers, masking tape, marker scribbles, speech bubbles, emoji-like icons, 12 fps "boil", slaps, shakes and bounces, red alarm words, cartoon props. The replacement below is the look of a premium real-estate brand film and matches the Felix outro (ivory ground, gold hairline curves, bronze script signature, thin tracked caps). **It is the default for every Felix reel now.** The older rules in `land-marketing-video` §5a (yellow Text+ look) are history.

## 1. Style sheet (nothing outside it enters a graphic)

| Role | Value |
|---|---|
| Hero type | **Fraunces** variable, `font-weight 500`, `font-variation-settings "opsz" 144, "SOFT" 0, "WONK" 0`, tracking −1.2 %, 98-140 px. Sentence case ("Traffic police", "Save every rupee."), never caps except text-behind words |
| Accent type | **Fraunces Italic** 450-500, 80-104 px, for the second line or one key word (`Why so <i>stubborn?</i>`) |
| Labels | **Geist** 500, uppercase, tracking +22 %, **32-34 px** (28 was too small on a phone), e.g. THESE DAYS · CAMERA CHALLAN · 01 / 02 |
| Colours | ivory `#FBF3E2` (all hero text), gold `#E3B04B` (hairlines, numerals, one italic word), bronze `#8C6A2A`, ink `#140F09` (scrims only), oxblood `#B23A2E` for at most one alarming word per reel (not used on IMG_0357) |
| Finish | soft close shadow `0 2px 4px rgba(0,0,0,.38), 0 12px 34px rgba(0,0,0,.42)`. **No strokes, no outlines, no plates, no boxes, no glow, no gradient text** |
| Hairlines | 2 px gold (1.5 px for frames), `opacity .92`, grow from the centre (or the left end) with `power3.inOut` 0.6-0.8 s |
| Legibility | **No scrim, no vignette, no dark shadow behind a block (user, 2026-11-04: "dont do the vignet or shadow behind the motion graphics").** `scrim()` stays in the kit only for covers. Make type stand out another way: (1) placement on the calm part of the frame (plain wall left/right of the sign, sky, road), never across the gold FELIX letters; (2) size and weight: hero 130-150 px at weight 600 reads over anything; (3) a short gold hairline above/below that gives the block an edge; (4) a slight push-in on the footage (clip_animate `punch` 1.06) under the graphic, or a 15 % defocus `blur` effect on the footage clip only while the line is up, so the type is the sharpest thing on screen; (5) B-roll chosen with an empty area for the text; (6) ivory on dark areas, bronze `#5F4731` on bright sky. The close text shadow (2 px + 12 px) stays: it is on the letters, not behind the block |
| Objects / visuals | **Real photos, not icons (user, 2026-11-05: "instead of using emojis and icons use real life images ... not as a broll but for an overlay").** Any object a graphic shows (helmet, traffic camera, rupee notes, a challan, keys) is a real stock photo (Pexels photo search works with curl: `https://www.pexels.com/search/<one word>/`, files `images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg`), background removed (rembg `isnet-general-use`), graded warm to match the footage, embedded as a data URI and composited inside the pop-up with a soft contact shadow: it enters with a masked rise or a slow 1.04→1 settle + fade, drifts 1-2 % while held, and exits with the type. Or the photo sits in a thin gold-hairline window with a clip-path wipe and a slow push inside. Never full-screen (that is B-roll), never a sticker border, tape or bounce, no women. Log each photo in `assets/stock/SOURCES.tsv`. Drawn SVG props (the IMG_0357 helmet, viewfinder corners) are out; a thin line chart is acceptable only as data, next to a real photo |
| Fonts on disk | `assets/fonts/fraunces/*.ttf`, `assets/fonts/instrument-serif/*.ttf`, `assets/fonts/geist/Geist[wght].ttf` (Google Fonts, OFL). The kit embeds them as base64 under the family names EdSerif / EdSerifI / EdSans so Lumen renders and offline snapshots match |

Gold italic over the gold FELIX wall sign has no contrast: on the seated office shot the second line is **ivory italic** (`cls="ivory"`); gold italic only over B-roll.

## 2. Motion grammar

- **Entrances decelerate.** Hero line: masked reveal (the span rises out of an `overflow: hidden` box) `expo.out` 0.85 s. Supporting line: the same with `power3.out` 0.8 s, 0.9-1.9 s later. Label: tracking-in from +58 % to +22 % with a fade, `power3.out` 0.9 s. Hairlines: `power3.inOut` 0.6-0.8 s. One small accent per graphic may overshoot (`back.out(1.4)`, the chart's end dot).
- **Exits accelerate** and are ~55 % of the entrance: `conceal` (masked rise-away) 0.45 s `power2.in`, others fade 0.4 s, in reverse reading order, finishing 0.05 s before the clip ends (`@OUT = end − 0.5 s`).
- **One hero moves at a time**; starts are offset 0.3-1.5 s so the eye is led in reading order; a line lands 2-4 frames before its spoken word.
- **Holds**: a line stays until its sentence ends (≥ 1.5 s); the graphic ends with the sentence. Motion is ≤ 30 % of a graphic's life. Nothing jitters, boils, shakes or breathes while people read.
- **Hero moment** once per reel at 60-75 % of the runtime: on IMG_0357 the hairline frame drawing around "Save every rupee." (P9).
- **Sound**: one soft whoosh (`whoosh_mixkit-1491`, −26 dB) 2 frames before each hero reveal, a click (−17 dB) for a shutter moment, the usual whoosh under the outro. No ticks, slaps, impacts or beeps.

## 3. Layout on the Felix shots (1080×1920)

- **Seated desk shot** (IMG_0336/0357 kind): the face sits at y ≈ 780-1000 and chest height is in the Instagram UI zone, so blocks go in the **top band** y 290-430, above the gold FELIX letters (y 440-760), or a blurred footage moment under the line. Without a scrim the type must not cross the metallic letters: one hero line at a time there, or flank the sign left/right. One exception: when a graphic sits on his head (the helmet), the line goes **under the chin**: label y 1146, hero y 1184, hairline y 1352, scrim (540, 1255) rx 460 ry 170.
- **Over B-roll with the face circle** (circle centre (240, 1415), d 400): block at y 400-760 (label 400, hero 440-470, second line 626), scrim (540, 560); lists left-aligned with gold numerals at x 170 and lines at x 258, hairlines x 170-910. Keep every line inside x 70-1010; nothing in the top 270 px or right of x 960 below y 900.
- **Face circle ring**: 3 px gold ring that draws clockwise from the top in 0.9 s plus a 1.2 px outer hairline at r + 18 fading to 55 %; the name tag only on the first circle: "Abid Razvi" Fraunces 46 at (472, 1346), a 180 px hairline, MANAGING DIRECTOR label 24 gold at (472, 1420).
- **Text-behind words**: editable Lumen titles, font `fraunces`, weight 500, ivory, uppercase, letterSpacing 0.04, size 236 for one word / 190 for two lines, shadow 0.35, outline width 0, in `blur` 12 frames, out `fade` 5.
- **Captions**: Lumen text clips, font `sans` (Geist) 600, 48 px, ivory, letterSpacing 0.01, outline `#1A140D` 0.07, shadow 0.9, transparent background, y 235, fade 4 frames in and out. The outline is needed over the pink blazer; 0.13 black was the old heavy look.
- **Cover** (`videos/img0357/work/ed4_cover.py`): "Cover editorial" timeline with Ground (rendered: espresso→bronze gradient, two gold hairline curves top-left and bottom-right like the outro, a warm light, 6 % grain) · Behind (Fraunces title "NO HELMET?" 196 px, ivory, tracked) · Cutout (rembg cutout, user grade without vignette) · Overlay (rendered: gold tracked label with hairline, italic serif line, two facts separated by a vertical hairline, all inside the 3:4 crop y 240-1680) · Logo. Export with `get_frame` at width 1080 and crop `1080:1440:0:240` for the grid.

## 4. The kit: `scripts/editorial_mg.py`

Python: `page(body, script, dur, extra_css="")` wraps a composition (transparent, `#g` for SVG, `#defs`). `line(id, kind, text, top, size, cls="", left=None, width=None)` makes a masked line (`kind` = `h` serif, `hi` italic). `label(id, text, top, size, cls, left)` makes a tracked caps label (starts hidden). `tw(text, kind, size)` measures with PIL and the same variable-font axes as the CSS (axis order for Fraunces is **opsz, wght, SOFT, WONK**); `fit()` and `cx()` as before.

JS (inside the page): `reveal(sel, t, d, ease)` / `conceal(sel, t, d)` for masked lines; `trackIn`, `fadeUp`, `fade`, `dim`; `rule(x0, x1, y, t, d, from, colour, width)`, `vrule`, `frame(x, y, w, h, t)`, `strokePath(d, t, dur, colour, width)`; `scrim(cx, cy, rx, ry, t, o)`; `odo(sel, "18", land)` serif odometer for prices; `exitAll(lines, others, t)`. Constants `IV`, `GD`, `BZ`, `INK` and the eases `EN` (expo.out), `SUP` (power2.out), `DRAW` (power3.inOut), `EX` (power2.in).

Workflow (template: `videos/img0357/work/ed2_popups.py`):
1. Write each graphic as `body` + `script` with `@S(source seconds)` times (mapped through `plan.tl`) and `@OUT`.
2. `python -X utf8 ed2_popups.py --snap` renders offline (`npx hyperframes@0.8.160 snapshot`, call `C:/Program Files/nodejs/npx.cmd` with forward slashes from Python) and composites 3 moments per graphic over the stripped-timeline frames into `work/ed/review_<id>.png`. Fix contrast and placement there first; it is free.
3. Build in Lumen (`ed3_build.py`): `render_hyperframes_html` (place false, poll `get_job`), `clip_add` on Pop-ups; rings on Circle ring; titles and captions by `clip_update`; SFX on the three SFX tracks; `get_frame` checks. `ed1_dup.py` shows how to try the look on a copy: `sequence_duplicate` the user's timeline, strip the graphic tracks on the copy, grab `get_frame` backgrounds.
4. Run Lumen's `use_skill("motion-design-craft")` review on the contact sheet before calling it done: style nameable from one frame, hook, hero moment, eases by role, type set properly, fonts loaded, nothing cut off.

## 5. What the research said (2026-11-04)

- The single biggest amateur/professional divide is **easing**: linear or symmetric ease-in-out on entrances reads as a default keyframe; entrances ease out, exits ease in and are shorter, with an asymmetric curve (fast start, long settle) ([DEmotion](https://trydemotion.com/blog/text-animation-secrets), [Motion grammar](https://blakecrosley.com/blog/motion-grammar-when-animation-earns-its-frames)).
- **Reveals 0.3-0.8 s, stagger 50-150 ms, overshoot ≤ 5-10 % then settle, never everything at once**; type should be held long enough to read twice (Lumen `motion-design-craft`: 0.3 s per word + 1 s, never under 1.5 s).
- Motion must do a job (show where something came from, direct attention, mask a change); decorative motion, pulsing, stagger replays and mismatched durations read as showing off.
- Luxury and premium real-estate marketing: **serif revival, type and pacing carry the sell, slow deliberate moves, long holds, restraint over spectacle; heavily stylised pieces age fast** ([Monkyvision trends 2026](https://monkyvision.com/blog/motion-design-trends/), [B2W real-estate animation](https://www.b2w.tv/blog/real-estate-video-examples), [Luxury Presence fonts 2026](https://www.luxurypresence.com/blogs/brand-fonts-real-estate-website), [content production framework](https://www.contentproductioncompany.com/guides/luxury-brand-video-strategy/)).
- Real-estate reels that get views in 2026 still open with a spoken hook, keep the agent on camera, caption everything and end with one ask ([BigVU creator decoder](https://bigvu.tv/blog/creator-decoder-top-realtors-get-views-2026-analyzed-10-accounts)); the editorial look changes the graphics, not that structure.
- Lumen's own `motion-design-craft` and `hyperframes-compositions` skills say the same and add: masks over fades, no glassmorphism/blur-in letters/scale-blur pops, tabular figures, real quotes, title-safe margins, Fraunces/Instrument Serif for editorial voices. `render_motion_graphic` has editorial lower-third / title-card / counter / quote templates if a one-off needs them.

## 6. Tested on IMG_0357 editorial (2026-11-04)

- Built as the timeline "Felix Reel IMG_0357 editorial" in the IMG_0357 project (the user's cut untouched): 9 pop-ups, 3 rings, 2 text-behind titles, 3 captions, 19 SFX, "Cover editorial" timeline, `cover_editorial_*.png`. Scripts `ed1_dup.py` … `ed4_cover.py` are the template.
- Offline snapshots and Lumen renders matched exactly (embedded fonts). Each pop-up HTML is ~1.2 MB (three fonts), well under the 8 MB limit.
- Lumen's title engine renders Fraunces at its default optical size (sturdier than opsz 144) and that still looks right for text-behind words.
- `get_contact_sheet` through a direct `call()` returns a running status with no image; use `scripts/lumen_call.py get_contact_sheet @args --out x.png` (it polls). A caption clip's `get_clip` text block is the schema to patch.
- A peer session that owns the project may be unreachable by message; a duplicate timeline is the safe way to work in its project.

## Current Felix pop-up look (supersedes the thin ivory style above for on-video text; user rules 2026-11-07, used on 0439)
- White serif (Fraunces, weight about 760) with a 10 px black OUTER stroke (-webkit-text-stroke: 10px #000; paint-order: stroke fill), key words in gold #F4C430 italic, a layered drop shadow on the letters only. No plate, no scrim, no glow box.
- Labels: Geist 800, tracked caps, 40 px, black stroke. Captions: Poppins Bold, white with a black outer stroke, 2-3 words per cue.
- Motion: rise (mask rise + fade, 0.7 s expo.out), sink exit (0.38 s), pop scale-in with back.out(1.6) for ONE hero number, lab fade + 18 px drift, hairline rules growing from centre. No bounce or shake.
- Font files and full timings: REEL_WORKFLOW.md sections 6a and 6b (repo root).
