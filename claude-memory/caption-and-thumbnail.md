---
name: caption-and-thumbnail
description: "Every reel is delivered with its Instagram post caption and its thumbnail/cover, shown in the final message rather than just saved"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 9442bd1a-cce8-44a5-9775-9606aea177c4
  modified: 2026-11-03T08:00:39.793Z
---

Every reel ships with:
- the **post caption**, saved as `videos/<reel>/post_caption.txt` and pasted in full in the final message;
- the **thumbnail/cover**: `cover_1080x1920.png` plus the `cover_grid_1080x1440.png` crop, with the user's grade ([[user-colour-grade]]), and shown in the final message with its path.

Regenerate both whenever the reel changes (new facts, new end card, grade), and say that they were updated.

**Why:** on IMG_0332 (2026-11-03) both had been made, but the final message only mentioned them in one line. The user asked "where is the reel caption and thumbnail… always remember to generate those".

**How to apply:** treat both as part of every delivery alongside [[reel-standard-kit]]. Make them a visible section of the handover, never a footnote.

**Cover standard (user, 2026-11-03: "this is not a good cover, put some effort into it").** Pop-up text over a busy footage frame was rejected. The redesigned IMG_0332 cover (not yet confirmed by the user) is the starting template (`videos/img0332/work/step11_cover_v2.py`, layers in the Lumen "Cover" timeline):
- the project's brand look (the Felicity green/gold for Felicity ads);
- a real site photo underneath, from the user's `Downloads/broll`;
- the presenter cut out large in an engaging pose (pointing at the viewer), with a soft glow behind him;
- one big price hook ("PLOTS FROM ₹18 LAKH");
- a red urgency ribbon that must not cover his hand or face;
- 2 short facts and the logo, everything key inside the 1080x1440 grid crop (y 240-1680).
- Cutout: Lumen `cut_out_subject` failed in the Cover timeline ("reading 'destroy'"). Use `"/c/Program Files/nodejs"` on PATH plus `npx --yes hyperframes@0.8.160 remove-background frame.png -o cut.png`, then erode the alpha 3 px and blur it 1.2 px.

**Hashtags (user, 2026-11-03):** the first two hashtags of every post caption are always `#FelixRealEstate #Hyderabad`, in that order. Topic tags follow, and these two are never repeated later.
