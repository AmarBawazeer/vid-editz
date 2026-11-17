---
name: static-popups-real-images
description: "2026-10-26 rules: real images not emoji/icons + viral hooks still apply; static pop-ups and TikTok captions SUPERSEDED by the editorial system (see davinci-editorial-current-rules)"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 54e84356-755e-4e01-a0cd-32e257a3cc54
  modified: 2026-10-28T12:52:33.056Z
---

User instruction (2026-10-26), asked to be written into the skills:
- Captions: simple TikTok "Classic" font (TikTok Sans), 2-3 words at a time, not animated: "dont animate everything".
- Later the same day: "remember to match the captions with the graphics": captions share the reel's pop-up font, colours, outline and wording, so both look like one design (`instagram-reels-editing` §4a).
- No emojis and no icons: use real images, like screenshots found on Google.
- Pop-ups must NOT be animated (reverses the 2026-10-15 "pop-ups must be motion graphics" rule; the no-box rule still stands).
- Find viral videos on each reel's concept and use them as hooks: as B-roll or by copying their style.

**Why:** the user wants a cleaner, native short-form look (TikTok-style) instead of heavily animated graphics and illustrated icons.

**How to apply:** follow `instagram-reels-editing` §3/§4a, `land-marketing-video` §5a, `stock-broll-sourcing` §Real images / §Viral hooks. Google blocks scripted search here; use Bing Images. yt-dlp is installed via `uv tool` in `~/.local/bin`. Supersedes the animation parts of [[popups-motion-graphics]] and [[fresh-broll-and-animations]]; type treatment from [[popup-house-look]] still applies.

**Update 2026-10-26 (Reel 15 husain):** after seeing the static version of an emotional reel, the user said "it looks very plain, maybe animate the pop ups". The static rule is not absolute: static pop-ups can read as plain, especially on emotional content. Default to tasteful, speech-synced animation (rise/blur-in per word, a beat or light sweep on the key word, soft exit) while keeping "don't animate everything": captions stay static, graphics stay few. If unsure on a new reel, ask once.

**Update 2026-10-28 (Reel 16 school):** the user said some graphics "just appear and disappear abruptly". Every element (word, photo, credit) needs a soft in AND out: fade up out of a light blur with a small rise (~0.4 s), exit drifting up into a blur (~0.35 s). No hard cuts and no fast clip-path wipe as the only exit. When re-rendering after the user has re-placed things, swap the media (replace_clip on the pool item) instead of rebuilding the track.
