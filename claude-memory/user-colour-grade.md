---
name: user-colour-grade
description: "The user's own Lumen grade (exposure 3.2, contrast 14, saturation 38, vignette 4.8, gamma luma -0.23) goes on every reel's footage, B-roll and face circle"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 9442bd1a-cce8-44a5-9775-9606aea177c4
  modified: 2026-11-03T08:00:36.049Z
---

From Reel IMG_0332 (2026-11-03) on, grade every reel with the look the user set by hand on IMG_0332's footage in Lumen:

`color: {exposure: 3.2, contrast: 14, saturation: 38, temperature: 0, tint: 0, vignette: 4.8, wheels: {lift: {x:0,y:0,luma:0}, gamma: {x:0,y:0,luma:-0.23}, gain: {x:0,y:0,luma:0}}}`

The exact JSON is also in `videos/img0332/work/user_grade.json`.

- Apply it with `clip_update` patch `color` on every footage clip, every B-roll clip and the cover frame.
- The face-circle copy gets the same grade but with `vignette: 0`, because a vignette inside the small circle looks wrong.
- Graphics, logo and outro stay ungraded.
- Before calling it done, check frames. On very saturated stock, compare it with the footage and ease the saturation only if a clip clearly clashes.

**Why:** the user graded IMG_0332 themselves in Lumen and said "do that from now on". This replaces the "no grade unless asked" rule and the old Resolve CDL recipe.

**How to apply:** treat it as part of the build, like [[reel-standard-kit]] and [[cover-every-cut]]. Before a new reel, also check `get_history` for any newer "Colour wheels" edit by the user and use that instead.
