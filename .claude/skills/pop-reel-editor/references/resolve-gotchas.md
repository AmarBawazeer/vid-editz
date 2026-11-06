# Traps that have already cost time

Tested on Resolve Studio 21.0.4. Newer versions may lift some API limits.

## Resolve timeline and API
- Timelines start at 01:00:00:00 (frame 108000). All frames in `reel.json` are offsets from the start.
- `AppendToTimeline` `endFrame` is exclusive, and stock source frames are in the clip's own fps.
- A still (PNG) appends at 150 frames and its length can't be set: the user stretches it.
- Timeline items can't be trimmed or keyframed through the API on 21.0, and speed, fades and transitions can't be set. Put animation inside the overlay. Split footage in the source timeline.
- Overlapping audio on one track gets pushed along. Put it on separate tracks.
- A HyperFrames alpha .mov imports as Alpha "Straight" and composites correctly.
- Resolve locks imported files: re-rendering to the same name fails silently.
- Don't re-run `build_reel.py` once the user has changed the timeline. Use `swap_tracks.py`.
- `AddTrack("video", {"index": 2})` inserts a track at a position; the plain call adds on top.
- `SetTrackEnable` silently fails on a timeline that isn't current.
- `GetLeftOffset` and `GetSourceStartFrame` go wrong around Smooth Cuts: the timeline runs a few frames earlier than `ref_full.mp4` after the first one (seen: 6 frames, a 0.2 s shift from that point on). Match frames, then shift the word times.
- `ExportCurrentFrameAsStill` lags one seek behind on every call. `resolve_still.py` seeks and exports twice.
- Frame captures from the Deliver page leave the render format on JPG: reset it to mp4/H264.
- The Adjustment Clip can't be rebuilt through the API. To carry one over, duplicate a timeline.
- Captions: import the SRT, add a subtitle track, append with plain `clip_ids` before any other clip. They land at SRT times only on an empty timeline. `clip_infos` crashes Resolve, and subtitle style can't be set through the API.

## Colour
If colours look washed out, check with `scripts/resolve_inspect.py`. A setting that worked: DaVinci YRGB Color Managed v2, timeline DWG/Intermediate, output Rec.709 Gamma 2.4, Input DRT "Saturation Preserving", output DRT DaVinci, working luminance Custom 100 (HDR 1000 turns Text+ white grey). iPhone HLG clips read as Rec.2100 HLG. Never fix footage by changing the user's own adjustment clip.

## HyperFrames
- The render length is the static `data-duration` on `#root`, not `R.duration`. If they differ, every layer silently stops early.
- `npm run check` flags hollow text as `text_not_painted`: a false positive.
- Never animate letter-spacing (it snaps per frame). Spread glyphs with per-letter x.
- GSAP `fromTo` renders its start state at frame 0: use `immediateRender: false` for late tweens on hidden elements.
- Gold background-clip text inside a parent with text-shadow renders black: keep the gold wrapper outside.
- Use static TTFs. Variable fonts show contour seams.
- `remove-background` only segments people, and on a car it comes out empty. Feather non-human elements with a CSS mask.
- Only deterministic logic in compositions: no `Date.now()`, `Math.random()` or network fetches.

## ffmpeg
- ffmpeg 9 has no `-filter_complex_script`: use `-/filter_complex <file>`.
- `drawtext` needs a real `fontfile`, and a wrong path can segfault it. Escape the colon in Windows paths: `C\:/...`.
- Baked SFX WAVs are 24-bit: decode them with ffmpeg, don't read them as 16-bit samples.
- Silence thresholds depend on the room: measure with `scripts/envelope.py`.
