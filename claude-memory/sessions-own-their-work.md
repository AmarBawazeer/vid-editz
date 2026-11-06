---
name: sessions-own-their-work
description: "When several Claude sessions edit different reels, never relay, assign or cancel another session's tasks; only coordinate Lumen access"
metadata:
  node_type: memory
  type: feedback
  originSessionId: f98d45bc-ff66-4c38-b034-71f3d7bd4fe9
  modified: 2026-11-04T08:35:18.063Z
---

Each Claude session handles its own reel. Don't forward the user's requests about another reel to that session, and never tell another session to cancel something. If a request seems to be about another session's reel, ask the user or just leave it. Coordinating who has Lumen open (one project at a time) is still fine.

**Why:** on 2026-11-04 the user typed a helmet request for IMG_0357 into the IMG_0359 session, then "forget about the helmet bit". I relayed the request and then told the IMG_0357 session to cancel it. The user said: "dont tell the other session to cancel it bruh you do you he does his".

**How to apply:** for peer messages, only send Lumen hand-over notes and answers to direct questions. Related: [[lumen-editing]].
