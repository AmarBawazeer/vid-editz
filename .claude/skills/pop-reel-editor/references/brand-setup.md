# Brand setup

`brand.json` in the project root holds what changes per client:

```json
{
  "name": "Client name",
  "presenter": "Speaker name",
  "presenter_title": "Their title",
  "phone": "+00 00000 00000",
  "logo_for_light_footage": "assets/brand/logo_dark_text.png",
  "logo_for_dark_footage": "assets/brand/logo_light_text.png",
  "end_card": "assets/brand/end_card.mp4",
  "no_go": ["topics or imagery the client doesn't want"]
}
```
Paths are relative to the project folder. Set a logo or end card to `null` if there isn't one, and set `"logo": null` or `"outro": null` in the reel's `reel.json`.

## Logo placement
The defaults put a square 2000x2000 PNG at x 680-1030, y 50-270. For another size, measure a test placement in Resolve and add to `brand.json`:
```json
"logo_resolve": {"ZoomX": 0.275, "ZoomY": 0.275, "Pan": 179, "Tilt": 774},
"logo_ffmpeg": [528, 594, -78]
```
`logo_ffmpeg` is width, x, y for the preview. In `reel.json`, `"logo": "black"` uses the light-footage file and `"white"` the dark-footage one. Never recolour a client's logo. If the user stretches or replaces the logo on the timeline, don't rebuild that track.

## Colours
White and gold is the default house look. If a client's brand needs another accent, change these in `videos/_kit/index.html`, and `videos/_cover/index.html` to match:
- `--gold` in `:root` (lines, hairlines, face ring)
- the `.bw.gold .ch` gradient (giant words) and the warm glow on `.bw`

Keep one accent colour. Check the giant words against the wall in the speaker's room: the scrim and glow exist because of it.

## Before the first reel, ask
- Is music added here or in the app?
- Anything that must never appear (`no_go`)?
- Is a phone number shown on screen? If so, exactly how?
- Who speaks, in what language, and in what language should the text be?
