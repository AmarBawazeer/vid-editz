---
name: logo-only-with-shadow
description: "Every Felix reel (from 2026-11-07): logo = assets/brand/Felix Only Logo.png top-right with a soft dark drop shadow, as in the 0424 'thosewhoknow' render — not the old felix_logo_bug_1785f.mov"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 169bc873-b736-4c48-a390-944b817dea1d
  modified: 2026-11-07T06:57:11.562Z
---

User, 2026-11-07 (reel 0435): "for the logo use the onlylogo that is used in yesterdays vid one with the drop shadow and stuff so remember this".

Reference = their final render of reel 0424, `videos/thosewhoknow.mp4` (also used without shadow in project "406").
- File: `assets/brand/Felix Only Logo.png` (2000x2000, FELIX wordmark only, no "REAL ESTATE" line; content bbox x 345-1656, y 490-1192).
- Placement at 1080x1920: wordmark x 714-991 (278 px wide, scale ≈ 0.212 of the PNG), y ≈ 64-209. Sits right of centre, top band, inside the Felix logo zone.
- Shadow: soft black drop shadow, offset slightly down, blurred wide (≈ 18 % darker right under the letters, fading out over ~60 px). Not a hard offset shadow, not a glow box.
- On the timeline: its own top track, full reel length. Bake it as a 1080x1920 alpha ProRes 4444 of the exact length (a PNG still appends as only 150 frames).

**Why:** the user built this look themselves on 0424 and wants it as the standard.

**How to apply:** use this instead of `felix_logo_bug_1785f.mov` on every reel. Related: [[popups-motion-graphics]] (logo + outro every reel), [[caption-style-stroke]].
