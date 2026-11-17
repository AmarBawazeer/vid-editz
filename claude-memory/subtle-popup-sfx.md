---
name: subtle-popup-sfx
description: "2026-11-08: user dislikes the \"sword cut\" swish AND the whistly whooshes; every whoosh = toneless synthesized air whoosh, subtle"
metadata:
  node_type: memory
  type: feedback
  originSessionId: c1bf54ba-807f-427b-8429-49b60b7dd5ea
  modified: 2026-11-08T06:47:46.229Z
---

User, reel 0439: "i never liked the sword cut animation sound effect ... i want it to be subtle", then "i dont like the woosh whistle like thing too".

- Sword cut = `whoosh_mixkit-1485.mp3` (0.24 s, bright) on every pop-up reveal.
- Whistle = the tonal stock whooshes: `whoosh_mixkit-1490` (tone at 2.4 kHz, B-roll entries), `1491` (1.35 kHz, zoom-throughs), `magical-light-sweep_mixkit-870` (11 kHz sparkle). 1489/1492 also carry tones.
- Replacement for ALL of them: `scripts/air_whoosh.py` synthesizes toneless filtered-noise whooshes (`assets/stock/sfx/air-whoosh_short.wav` 0.7 s, `air-whoosh_long.wav` 1.4 s; 3-pole low-pass swelling 250 -> 1300 Hz, no resonance). Levels used on 0439: pop-ups -37 dBFS, B-roll entries -32, zoom-throughs -29, punch-in -33, outro (long) -28.
- Kept (no complaint yet): wood-hard-hit (lathi), tick, cinematic-impact.

**Why:** the user wants transitions/graphics sound to be barely-there air, nothing sharp or whistling.

**How to apply:** never use the mixkit whooshes or sparkle sweeps again; use the air whooshes (re-run the script for other lengths). Related: [[no-music-bed]], [[graphics-must-pop]].

**Update 2026-11-15 (reel 0562):** "there are too many explosion sound effects ... the explosions are too much, keep it subtle". The low cinematic impacts (cinematic-impact_mixkit-2896) on key lines were the problem: 0562 had 12 of them. Now none. **How to apply:** no impact/boom hits by default; key lines get the same soft air whoosh (about -35 dBFS). Add an impact only if the user asks for one.
