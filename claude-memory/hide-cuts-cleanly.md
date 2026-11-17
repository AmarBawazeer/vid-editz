---
name: hide-cuts-cleanly
description: "Every jump cut gets hidden (B-roll, punch-in/out, zoom transition); never put a B-roll dissolve or transition animation straddling the cut — the cut must sit inside the fully opaque / peak-motion part"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 169bc873-b736-4c48-a390-944b817dea1d
  modified: 2026-11-07T07:02:21.309Z
---

User, 2026-11-07 (reel 0435): "where ever their are cuts try to cover them up using transitions brolls zoom in and out effects etc you know best" and "sometimes you used to place brolls and the transition animation directly over the cut which used to look bad please learn from that to make the transition look smooth".

- Cover **every** jump cut in the user's cut: full-screen B-roll (with the face circle), alternating punch-in / punch-out zoom between pieces, or a baked zoom-through transition. Mix them; pick per beat.
- **B-roll over a cut:** the cut must fall in the B-roll's fully opaque hold. The dissolve-in ends ≥ 6 frames before the cut and the dissolve-out starts ≥ 6 frames after it. The old `make_broll_dissolves.py` habit of centring the dissolve on the cut showed the jump through the half-transparent B-roll: don't.
- **Zoom transitions:** the cut lands on the peak of the motion (max speed / blur), never on an eased, readable frame.
- Graphics (pop-ups, behind-words, circle entrances) don't animate across a cut either.

**Why:** visible jump cuts, and transitions that half-show them, made earlier reels look amateur.

**How to apply:** list the cut frames first (V1 piece boundaries), plan a cover for each, then check the stills on both sides of every cut before handover. Related: [[broll-smooth-transitions]].
