---
name: check-footage-look
description: "Before handing over a reel, compare the rendered footage against a correct HLG->709 conversion; user rejected Reel 02 as \"bright and washed out\""
metadata:
  node_type: memory
  type: feedback
  originSessionId: e0e1e0e4-1852-4cc1-bd28-161b24c5c194
  modified: 2026-10-15T07:22:05.758Z
---

On 2026-10-15 the user said Reel 02 looked "so bright and washed out" and thought I had modified the original clip (I hadn't; the file was untouched). The cause was the project's Input DRT "DaVinci" on iPhone HLG footage, plus a very bright white office. Fix and numbers are in CLAUDE.md ("Starting a new Felix reel").

**Why:** I verified graphics placement with frame captures but never judged the footage's exposure/saturation, and the user noticed immediately.

**How to apply:** for every reel, render a mid-shot, measure it (ffmpeg signalstats: YAVG ≈ 160, YLOW ≈ 75-80, SATAVG ≈ 15) and compare it side by side with an ffmpeg HLG→709 reference of the same source frame before handing over. Start new projects from `assets/brand/Felix_reel_template.drp`. Related: [[popups-motion-graphics]], [[editable-resolve-timelines]].
