---
name: editable-resolve-timelines
description: "Video edits must be delivered as layered, editable DaVinci Resolve timelines, never flattened/burned-in videos"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 3d1c3635-fd1c-4004-90f5-590636b57517
  modified: 2026-10-13T10:40:14.975Z
---

When editing videos, don't compile everything into one rendered file. Build the edit in DaVinci Resolve with the clean footage on the base track. Put each added element on its own track so the user can change or delete it: overlays, captions, titles, motion graphics, PIP/side panels, blurs. Captions go on a subtitle track or in Text+ clips, and text graphics stay as editable Text+ / Fusion titles where possible.

**Why:** the user wants to change any added component they don't like themselves, without asking for a re-render (said on 2026-10-13).

**How to apply:** ffmpeg burn-in renders are previews only. Drive Resolve through the davinci-resolve MCP (Studio 21.0.4.5 on this machine). Make a flattened MP4 only if the user asks for one. See [[land-marketing-client]] for the current client.
