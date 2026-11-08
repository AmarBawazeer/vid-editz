# Reel 09: mohalla

## Footage (original, never modified; check with `md5sum -c footage/MD5SUMS.txt`)
- IMG_4422.mov (in this folder, Resolve links it here): 26.1 s, HEVC 3840x2160 rotated -90 (portrait), HLG, 29.97 fps VFR
- The user cut it in their own Resolve project "mohalla" (default colour settings) into compound `mohalla` (20.6 s, 618 f). Timeline 1 untouched. Look as delivered: YAVG 149 / YLOW 63 / SAT 22 (renders/ref_compound.mov).
- Seated desk shot: face y ≈ 760-1080, gold FELIX wall sign above the head; logo bug covers x 610-1000, y 50-300. Pop-ups live in the y 300-760 band.

## Script (compound times) → English (script.txt = the user's text)
- 0.03 Agar aap Hyderabadi hai → are you a HYDERABADI?
- 1.53 jo bhi city mein aap reh rahe abhi → WHATEVER CITY you're living in right NOW
- 4.02 wahan ka sabse mashhoor mohalle ka naam likhe → its most famous MOHALLA …and write its name!
- 6.34 jaisa London ka koi bhi mohalla bahut mashhoor bhi hai, Tooting → like in LONDON stamp, TOOTING stamp at 9.22
- 10.30 ya Hong Kong mein Nathan Road → or in HONG KONG stamp, NATHAN ROAD stamp at 11.05
- 12.31 aap jahan hai wahan ka hi chahiye bas → WHERE YOU ARE / just THAT one!
- 15.57 share karein ye video, zara dekhenge apne Hyderabadiyan kahan kahan, kis country kis cities mein hai (Whisper skipped 15.5-20.5: transcript/gap_words.json) → SHARE this video → world map: WHERE ARE OUR HYDERABADIS? routes to 8 cities + "?" pins
- Speech ends 20.49; the outro dissolves in from 607 (20.23 s).

## Build (2026-10-21), Resolve project "mohalla", timeline Mohalla_v1 (archive copy in bin Archive)
- V1 compound `mohalla` (user's look, untouched)
- V2 B-roll A / V3 B-roll B (work/make_broll_dissolves.py, 8-f alpha dissolves + settle zoom): Charminar aerial 22-68 (V2), plane window 60-108 (V3), Charminar night market 118-196 (V2), London high street 188-304 (V3, fades out over…), Hong Kong neon street 296-366 (V2). Landscape 4K sources cropped 1215x2160 (no mush). No grade added: night/day stock already sits fine next to the presenter.
- V4 popups_v4.mov (videos/mohalla-popups; PASSPORT x FLIGHT MAP language: Anton + Special Elite, gold/cream/ink, map pins that drop + ping, dotted flight arcs with a plane, ink-grain rubber stamps, typewriter lines, dotted world map from Natural Earth (work/make_map.py), soft dark radial glows behind text over the wood wall). Edit work/index.src.html, then `work/build.py` (inlines assets/map.json) and render to a NEW name.
- V5 Felix logo bug 0-615 (Zoom 0.3, Pan 150, Tilt 760) · V6 outro_fadein_v1.mov 607-775 (same baked end card as genz)
- A1 voice (compound, -19.8 LUFS; mix -20.4 LUFS → normalise to -14 on Deliver) · A2 m09_music.wav "Just Keep Walking" (Mixkit 963) from song 5.0 s, -17.5 dB, +8 dB under the outro · A3-A5 35 SFX (work/make_audio.py, plan + track packing in work/audio_plan.json): typewriter, wood-hit stamps + impact body, pin pops, whooshes, seatbelt chime on the plane window, light sweep on the map, ticks per city, outro whoosh.
- No subtitles: the pop-ups carry every line.
- Covers: renders in videos/mohalla-cover/renders (mohalla_cover_1080x1920.png + mohalla_cover_grid_1080x1440.png). Post caption: post_caption.txt
- Preview composite (ffmpeg, not the deliverable): work/preview.sh; Resolve check render: renders/mohalla_v1_check.mp4
