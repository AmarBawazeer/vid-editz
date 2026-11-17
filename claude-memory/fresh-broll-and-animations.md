---
name: fresh-broll-and-animations
description: "Each reel needs B-roll and pop-up animations that weren't used in earlier reels; no recycling clips or animation styles"
metadata:
  node_type: memory
  type: feedback
  originSessionId: b228e55c-fef1-4201-8738-081ccc8426da
  modified: 2026-10-16T12:12:11.076Z
---

User feedback (2026-10-16): "don't reuse the same B-rolls and try to use different motion graphics animations."

**Why:** the Felix reels go out on one feed, so a clip or pop-up animation that shows up again makes the account look templated and cheap (same reasoning as [[popups-motion-graphics]]).

**How to apply:**
- B-roll: before picking clips for a new reel, check `assets/stock/SOURCES.tsv` and the earlier reels' timelines. Every stock clip already used in a reel is off-limits; source new ones (`stock-broll-sourcing`).
- Pop-ups (superseded 2026-10-26: pop-ups are static now, see [[static-popups-real-images]]; the no-repeat rule applies to B-roll, real images and viral clips): copying the HyperFrames project (e.g. `videos/excuses-popups`) is fine for the structure and the house font and colours, but change the entrance/exit animations and the motion style for each reel (`hyperframes-animation` has the text-effect catalogue). Don't ship the same pop-up animation twice in a row.
- Related: [[land-marketing-client]], [[editor-scope-and-style]].
