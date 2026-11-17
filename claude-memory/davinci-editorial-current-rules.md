---
name: davinci-editorial-current-rules
description: "Current (2026-11-06): edit in DaVinci Resolve, NOT Lumen; graphics follow the editorial system (ivory Fraunces, Geist, gold hairlines); real-photo overlays, no emoji"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 9661e818-34ae-4e42-b8ea-f8efe868a1c0
  modified: 2026-11-06T12:14:06.899Z
---

On 2026-11-06 the user said "forget about lumen lets just use davinci" and then "dont forget the new rules and guidlines tho".

- **Editor = DaVinci Resolve Studio** via the davinci-resolve MCP. The 2026-11-02 switch to Lumen is cancelled; `lumen-editing` is history only.
- **The new rules pulled from GitHub on 2026-11-06 all still apply**, especially the editorial graphics system of 2026-11-04 (`editorial-motion-graphics`: ivory Fraunces serif rising out of a mask, tracked Geist labels, gold hairlines, soft scrims, no strokes/boxes/bounce, kit `scripts/editorial_mg.py`). The yellow League Spartan / Lucida Fax ink-stroke look was rejected as "genz vibe".
- Real photos (cut out, warm-graded) as overlays inside pop-ups instead of emoji/icons (2026-11-05); no women in photos; log them in SOURCES.tsv.
- Captions in the editorial style (Geist, ivory, light outline), matching the pop-ups.
- Also from the pull: `pop-reel-editor`, `captions-overlay`, `motion-doctrine` skills.

**Why:** the user prefers Resolve as the tool but wants the newer look and guidelines kept.

**How to apply:** build editorial pop-ups, rings and text-behind words as HyperFrames alpha ProRes 4444 overlays on their own Resolve tracks; captions as SRT/Text+. Skip Lumen-specific steps in the skills. This supersedes the type treatment in [[popup-house-look]] and the static/TikTok-caption parts of [[static-popups-real-images]]. Still keep [[editable-resolve-timelines]], [[no-music-bed]], [[broll-smooth-transitions]].
