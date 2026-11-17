---
name: borrowed-footage-blur-no-credit
description: "2026-11-08: borrowed news footage = blur only main subjects' faces, never credit the source, show 16:9 whole (not cropped to 9:16)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: c1bf54ba-807f-427b-8429-49b60b7dd5ea
  modified: 2026-11-08T07:25:19.968Z
---

User, reel 0439 (Mission Chabutra news footage from YouTube):
- "we are bluring their faces so we dont have to mention their tag" -> no "video: @channel" on screen, none in the post caption. Crop off the channel logo, inpaint its watermark.
- "just blur the faces of the main subjects the blur is going out of control and messing up the clip" -> blur only the 1-2 people the shot is about; no blobs on posters, walls, headlights or tiny background people. Tight feathered ellipses, local blur.
- "this broll looks too zoomed in" -> 1080p landscape cropped to 9:16 (1.8x) looked soft/tight. Show the whole 16:9 frame fitted to the width over a blurred, darkened fill of itself.
- Vertical Shorts of the same event were all news-template (anchors, text plates, channel bugs): not usable.

**Why:** the blur is what makes borrowed footage safe to use; extra blur and tight crops wreck the clip.

**How to apply:** pipeline in `videos/0439/work/make_broll.py` (YuNet score >= 0.75, persistence, top-2, manual tracks, `--debug` checks). Supersedes the "credit a borrowed creator clip" line in CLAUDE.md (Reel 15) for blurred news footage. Related: [[fresh-broll-and-animations]], [[broll-match-script-places]].
