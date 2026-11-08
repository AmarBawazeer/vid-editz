# Reel 10: rainwater (rainwater harvesting, heavy motion graphics)

## Footage (original, never modified; check with `md5sum -c footage/MD5SUMS.txt`)
- IMG_4412.mov (in this folder): 69.2 s, HEVC 3840x2160 rotated (portrait), HLG, 29.97 VFR.
- The user cut it in their own Resolve project "rainwaterharvesting" (16 cuts + their Adjustment Clip), then compounded it into `rain water` (1187 f, 39.57 s). Timeline 1 untouched. Look: YAVG 135 / YLOW 54 / SAT 20 (renders/ref_timeline1.mov).
- Seated desk shot again: face y ≈ 700-1060, gold FELIX sign y ≈ 300-680 behind the pop-up band (dark radial glow behind every pop-up).

## Script (timeline s) → English
- 0.07 Rainwater harvesting kyun zaroori hai → RAINWATER HARVESTING, why is it a MUST?
- 2.41 Hum to light leke jee liye ab tak → caption "Till now, we've taken it lightly"
- 4.31 lekin abhi nahi jaage to rona pad sakta sabko aage → But if we don't WAKE UP NOW / we'll ALL REGRET IT later
- 7.24 ek kadam agar sab uthaye, uska faida kai saalon ke baad → explainer 1: ONE STEP / the benefits flow for YEARS
- 11.34 jaisa hamare buzurg ye shahar hamein de gaye (Whisper skipped 13.5-20.4 and 33.1-end: transcript/gap_words.json) → Our elders handed us THIS CITY
- 14.15 hum bhi waisa hi apne next generation ko dena chahiye → We must pass it on to the NEXT GENERATION
- 16.95 sab natural resources apni use kar liye to unka kya hoga → If we use up ALL our NATURAL RESOURCES / what's left for THEM?
- 20.37 jahan jhaad rehte wo jagah bhi bahut khoobsurat dikhti → captions "Wherever there are trees / the place looks beautiful"
- 23.05 jitti land jiske paas hai, pehla kaam jhaad lagana, doosra kaam har ghar mein rainwater harvesting zaroori → If you own LAND? 1 PLANT TREES, 2 RAINWATER HARVESTING in EVERY home ✓
- 29.87 baarish ka paani save karna aur groundwater badhane mein → explainer 2: Save the RAINWATER / & raise the GROUNDWATER
- 33.29 ek doosre ki madad karna chahiye, bahut zaroori hai → HELP EACH OTHER / it's that important
- 35.88 ye paani agar aap aur koi bhi waste kar rahe hain to iska jawab aapko dena padega → If you, or ANYONE, WASTES this water / you'll have to ANSWER FOR IT
- Speech ends ~39.5; the outro dissolves in from 1178 (39.27 s).

## Build (2026-10-21), Resolve project "rainwaterharvesting", timeline Rainwater_v1
- Subtitle EN: transcript/rainwater_EN.srt (3 captions, only where no graphic carries the line). Style it once in the Inspector.
- V1 compound `rain water` (user's cuts + grade) · A1 voice
- V2 B-roll A / V3 B-roll B (work/make_broll_dissolves.py, 8-f alpha dissolves + settle zoom): monsoon street 68-132, Hyderabad Qutub Shahi Tombs 371-427, arid riverbed 503-613, gulmohar avenue 605-694 (V3, dissolves over the riverbed), planting a sapling 728-793, brass tap running 1072-1135.
- V4 explainers_v1.mov (videos/rainwater-explainers): full-frame illustrated scenes. E1 = source 0-131 at 212 (a street of flat-roof houses, each pipe fills a recharge pit, groundwater rises, YEAR 1→10, saplings grow into trees). E2 = source 132-241 at 891 (house terrace → down pipe → filter → recharge pit → borewell refills, groundwater rises).
- V5 popups_v1.mov (videos/rainwater-popups): water language (liquid-pour titles, raindrop splashes, ripples, drips, a draining resources tank) + Microsoft Fluent 3D emoji illustrations (assets/illus, MIT): raining cloud, ringing alarm clock, elder → you → child relay passing a water drop, seedling → tree, house + rain, handshake, balance scale, finger pointing at the viewer.
- V6 Felix logo bug 0-1178 (Zoom 0.3, Pan 150, Tilt 760) · V7 outro_fadein_v1.mov 1178-1346 (baked fade-in) + outro whoosh
- A2-A6: 53 SFX (work/make_audio.py, plan in work/audio_plan.json, clip infos in work/sfx_clip_infos.json). **No music: the user adds a popular song themselves.**
- GSAP gotcha: a tween positioned before t=0 (rain streak offsets) silently blanked a whole HyperFrames scene. Clamp positions with Math.max(0, …).
- Check render: renders/rainwater_v1_check.mp4. Post caption: post_caption.txt
- Covers: videos/rainwater-cover/renders (rainwater_cover_1080x1920.png + rainwater_cover_grid_1080x1440.png), presenter cutout from 38.6 s (pointing at the viewer).
