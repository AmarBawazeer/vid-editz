---
name: broll-smooth-transitions
description: Every reel by default: smooth dissolves on each B-roll entry/exit AND a transition into the Felix outro (end card); never hard-cut
metadata:
  node_type: memory
  type: feedback
  originSessionId: 70a758a1-c075-4758-81a2-01ea2b5894a3
  modified: 2026-11-07T07:02:34.441Z
---

On Reel 07 (negative, 2026-10-19) the user said the B-rolls "appear too abruptly" and asked for a transition that smooths the look and feel.

**Why:** hard cuts from the presenter to stock footage feel jarring next to the motion-graphics pop-ups; the user wants a polished, flowing feel.

Then the user added (2026-10-19): "remember the transitions between brolls and also add a transition to the end clip too from the next reel". So from Reel 08 on, the Felix outro also dissolves in instead of hard-cutting from the last spoken frame. Reel 07 stays as delivered.

**How to apply:** on every reel, without being asked, give each B-roll clip a short dissolve in and out (about 8 frames; NOT centred on a jump cut: since 2026-11-07 a jump cut must sit inside the B-roll's opaque hold, see [[hide-cuts-cleanly]]) plus a gentle settle zoom, and dissolve the Felix outro in (starting ~8 frames before the last word ends, with a whoosh). Resolve 21.0 can't add transitions through the API, so bake them (recipe and script path in CLAUDE.md, "B-roll transitions"). Related: [[fresh-broll-and-animations]], [[popups-motion-graphics]].
