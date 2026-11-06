# Sound, cover, caption, export

## Sound
Resolve can't set clip volume through the API, so levels are baked into WAVs by `sfx_bake.py` from `reel.json`. `db` = loudest 100 ms in dBFS. A voice at about -20 puts `-38` to `-41` at 18-21 dB under it.

**SFX: soft, on hero moments only.** Every cue needs a `why` in `reel.json`. If you can't say why, cut it.

| Moment | Sound | `db` |
|---|---|---|
| Cut to or from B-roll | whoosh | -40 |
| Giant word rises | light pop-whoosh | -40 |
| Red word slams in | cinematic impact (use `seg` to pick 2-5 s) | -38 |
| Tension line | low heartbeat | -45 |
| End card fades in | deep air whoosh | -38 |
| Rapid-fire cut | shutter click only, 60 ms | -38 |

`hit` is the second the sound's peak should land on. `seg: [a, b]` trims the source. Sounds on the same frame range go to separate tracks automatically, because Resolve pushes overlapping audio along.

**Music, when wanted:** low the whole way, rising on the end card:
```json
"music": {"file": "track.mp3", "start": 29.3, "lufs": -37, "rise": {"at": 29.6, "dur": 1.4, "db": 13}}
```
Pick `start` so the track's big section lands on the card. For Reels, modern recognisable instrumentals worked better than soft corporate piano. If the user adds music in the app, leave the track empty and suggest 3-6 songs with a one-line reason each.

## Cover (1080x1920 only)
`bash scripts/new_reel.sh <reel>-cover _cover`. Make only the 1080x1920 version: the 3:4 grid crop went unused and only cost time.

Layout, top to bottom: logo, tracked label with hairlines, the hook in cream Montserrat Black, the big statement in gold, the speaker's cutout, the supporting line, the giant gold payoff, a gold rule, a Great Vibes signature with the title under it.

Steps:
1. Pick the frame at the hook moment with eyes to camera. Sharpness alone is not enough: the sharpest frame often has eyes down. Take it from the 4K source, not the 1080 timeline.
2. `npx hyperframes remove-background frame.png -o assets/cutout4k.png`. Erode the alpha 3 px and feather 2 px to remove the light fringe.
3. Background: a real image of the topic, or the blurred footage. Keep the tint gradient so the text reads.
4. Put `bg.png`, `logo.png` and `cutout4k.png` in `assets/`. Fit the cutout using the comment in `index.html`.
5. Keep the words to what the reel really says. All text inside x 70-1010.
6. `npx --yes hyperframes@0.8.160 render --format png-sequence -o work/seq`, then use frame 1. The 45 s wait is harmless: a static page has no timeline to signal readiness.

## Caption
Give it in the chat, and save it as `<reel>_caption.txt`. 5-7 short paragraphs retelling the reel in natural English, the prices exactly as spoken, a 💬 question as the call to action, then speaker, title and phone from `brand.json`, then about 11 hashtags (topic tags plus place and brand). Don't add claims the speaker didn't make.

## Export (only when asked)
`python -X utf8 scripts/export_reel.py videos/<reel> <NAME>_final` writes `export/<NAME>_final.mp4` (H.264 about 22 Mbps, AAC 320k) and `<NAME>_final_loud.mp4` at -14 LUFS. Send the `_loud` one: the timeline voice sits around -21 LUFS, which plays quiet on Instagram.
