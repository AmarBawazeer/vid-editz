---
name: popup-house-look
description: "SUPERSEDED 2026-11-04 by the editorial system (see davinci-editorial-current-rules); the editorial soft scrim is allowed; still no heavy dark glow and not Tranquil's look"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 4428ea8a-e134-4646-8f06-a70142193892
  modified: 2026-10-24T11:56:16.930Z
---

Pop-up graphics: no dark shadow/glow/vignette behind the graphics, and don't imitate the Tranquil reel's look (thin Playfair serif on a dark radial glow). Use the look of the earlier reels: League Spartan Black caps in cream/yellow (#ffd21f) with a thick black ink stroke (-webkit-text-stroke ~10 px, paint-order stroke fill), Lucida Fax Demibold Italic yellow lines with a ~7 px ink stroke, gold badges/chips with black borders, SVG lines with an ink outline. Legibility comes from the outline, not from a backdrop.

**Why:** On Reel 13 (dunyaSystem, 2026-10-24) the user said "i dont like the dark shadow behind the graphics" and "i liked the graphics from previous vids so dont try to imitate tranquils".

**How to apply:** Start new pop-ups from dilse-popups / negative-popups / comp-popups CSS, not tranquil-popups. Vary the animation language per reel ([[fresh-broll-and-animations]]), keep the type treatment. Related: [[popups-motion-graphics]].
