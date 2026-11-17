---
name: popup-colours-and-backdrop
description: 2026-11-15 — pop-ups need more colours than white + gold (red etc.); dim/blur the background behind a depth word; graphics above AND below him; no vignette
metadata:
  node_type: memory
  type: feedback
  originSessionId: 190aea45-afb9-4565-a50e-9a8412f08c5f
  modified: 2026-11-15T12:20:22.476Z
---

User, 2026-11-15, reel 0562:
- "i dont like the colors of the graphics you only use white and yellow you can use different colors like red for some captions".
- "when doing the word behind the person can you also try to dim the back ground a little or blur it maybe?"
- Earlier the same day: "there is space below the person too so try to add motion graphics above abid and below him too", "try to be dynamic while staying professional", "no need for a vigenete".

**Why:** white + gold only looked monotonous; the giant behind-word competed with the busy wall.

**Final, 2026-11-15, reel 0565: NO backdrop at all.** Even the plain darkening layer was turned off by the user ("its glitchy lets just not do that"); instead make the text's own soft letter shadow a little darker (user: "darken the shadows by only a little amount for the captions and edtext"). History: first the blurred-footage backdrop looked "glitchy" ("you dont have to blur the bg just darken it"). The behind-text backdrop is now ONLY a black layer at ~45 % opacity with alpha fades, no footage and no blur (`videos/0565/work/make_backdrop.py` v2). It can't drift against the picture, and the cut-out above keeps him bright.

**How to apply:** keep white as the base and gold for the hero word, add red for the excuse/warning lines and a third accent (I used green for the action lines; the choice of green is mine, not the user's). Behind-person text gets NO backdrop: rely on a slightly darker letter shadow (0565 gen_ed.py v3 values), with the sharp cutout above. On a seated desk shot use both the band above his head and the desk below. Skip the vignette unless asked. Related: [[graphics-must-pop]], [[graphics-visible-no-bg]], [[standing-reel-brief]], [[bottom-scrim-not-vignette]].
