---
name: tight-cut-zero-pauses
description: "2026-11-12: when I make the cut from a raw clip, remove every pause (very tight); 0534-style 0.47 s threshold was too loose"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 382da364-ac2e-4faa-b04a-f67789338ae9
  modified: 2026-11-12T11:40:01.331Z
---

When the user hands over a raw clip and I make the cut myself, cut it very tight with zero pauses.

**Why:** On reel 0540 (2026-11-12) my first cut kept pauses under ~0.47 s (as on 0534) and the user interrupted mid-build: "the video is supposed to be very tight zero pauses". Re-cutting late meant redoing camera clips, pop-up timing, B-roll and SFX.

**How to apply:** Remove every pause of about 0.23 s or more, leaving ~2 frames of air each side, and drop fluffed takes. Do this BEFORE rendering anything timed to the cut. The extra cuts still all need covering ([[hide-cuts-cleanly]]): B-roll, crash zooms, or hard punch changes. My interpretation: this is a standing preference for Felix reels, not just 0540.
