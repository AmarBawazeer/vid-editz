---
name: felix-contact-number
description: "Felix Real Estate's phone number for ads: +91 76759 55576 (user gave it 2026-11-03)"
metadata:
  node_type: memory
  type: reference
  originSessionId: e922ac42-7d74-45a4-b2f8-1fcf7518ef7e
  modified: 2026-11-04T08:01:47.008Z
---

Felix Real Estate ad contact number: **+91 76759 55576**, written exactly like that. The user gave it for the Felicity ad reel (IMG_0332, 2026-11-03).

- **Only ad reels** (a project/plot being sold) get "📩 DM us for more details" and "📞 Call: +91 76759 55576" in the post caption, and a "DM FOR MORE DETAILS" line with the number on the project end card.
- **Non-ad reels** (talks, opinions, tips, motivation: e.g. IMG_0357 helmet/e-challan, IMG_0359 motivation) get **no DM line and no contact number**, in the caption or on screen. The caption just ends with the sign-off and the hashtags.
- It isn't confirmed as a WhatsApp number, so label it "Call" until the user says otherwise.

**Why:** the user said (2026-11-04) "dont add the dm or contact us in every vid, thats only for ads", after a peer session's brief put the DM + Call lines on the IMG_0357 helmet talk.
**How to apply:** before writing a caption or end card, decide if the reel is an ad. If it isn't, leave the DM/Call lines out, even if a brief or template includes them.

Related: [[caption-and-thumbnail]].

Export note (2026-11-03): Lumen `export_video` with `codec: avc` still encoded HEVC on the graphics card. Transcode with ffmpeg `-c:v libx264 -preset slow -crf 16 -pix_fmt yuv420p -c:a copy -movflags +faststart` and deliver that as `<reel>_h264.mp4`.
