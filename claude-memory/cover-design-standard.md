---
name: cover-design-standard
description: "Reel covers must be fully designed (presenter cutout, new background, giant hook word behind the head, badges), never a frame plus text"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 7ceba114-2604-4e05-9696-1f3b732f665c
  modified: 2026-11-03T12:34:27.773Z
---

A cover that is just a video frame with text on it is rejected ("bruh this cover is too simple", IMG_0336, 2026-11-03). The approved cover had: Abid cut out with rembg (`scripts/cutout_still.py`, BiRefNet portrait, in ~/.cache/video-editor/rembg-venv) over a topic background (B-roll frame + colour tint), a giant themed hook word behind his head with an effect (ice + icicles), small badges with the key numbers, a short witty line, frosted corners and snow dust, and the logo inside the 3:4 grid crop.

**Why:** the user wants covers that stop the scroll and look premium, matching the motion-graphics level of the reel.

**How to apply:** build every cover as layered tracks in the Lumen Cover timeline (template: `videos/img0336/work/step8_cover_v2.py`). Lumen's `cut_out_subject` keyed out Abid's light-blue blazer, so use the rembg cutout for stills. Related: [[reel-standard-kit]]. The user also asked for a sweater *motion graphic* instead of sweater B-roll, so when a line names an object, consider an animated illustration of it instead of stock.
