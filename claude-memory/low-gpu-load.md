---
name: low-gpu-load
description: "2026-11-07 user: \"dont put too much load on gpu\" - run GPU/heavy jobs one at a time, never two renders/editors busy at once"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 1e165ac6-a5a4-43d9-b183-dd775cca0408
  modified: 2026-11-07T07:12:36.596Z
---

Keep GPU load low on this laptop (RTX 3050 Laptop, 4 GB VRAM). Run GPU-heavy jobs one at a time: never render HyperFrames/ffmpeg batches in parallel, never export from Resolve and Lumen at the same time, and don't play back or render in one editor while the other is rendering. Assembly via API calls is light and may overlap; renders and exports queue.

**Why:** user asked on 2026-11-07 when planning one reel in Resolve and one in Lumen at once; Lumen's GPU process already crashed once on IMG_0268 (see lumen-editing skill).

**How to apply:** queue all renders in a single sequential background job; for parallel two-reel work, only overlap CPU/network tasks (transcription, B-roll downloads, planning). Related: [[davinci-editorial-current-rules]].
