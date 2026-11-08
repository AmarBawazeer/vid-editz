# Reel 08: genz

## Footage (original, never modified; check with `md5sum -c footage/MD5SUMS.txt`)
- IMG_4333.MOV: 23.48 s, HEVC 3840x2160 rotated -90 (portrait), HLG, 29.97 fps VFR, AAC 48 kHz stereo
- The user cut it in their own Resolve project "genz" (default colour settings) into compound `genz` (13.5 s, 405 f). Timeline 1 untouched.

## Script (compound times) → English
- 0.13 Gen Z to dhoom macha de rahe hain India mein → GEN Z is ROCKING INDIA
- 2.06 Mere paas bhi Gen Z hai, ghar mein aur office mein → I've got GEN Z too / at home / & the office
- 5.07 Kabhi lagta hai bahut kaam ke hain ye to → sometimes they're SO USEFUL
- 7.07 Aur phir doosre second lagta nahi hai → the very next second… NOPE.
- 9.08 Phir thodi der mein phir kaam ke ban jaate hain → a little later… USEFUL AGAIN
- 11.32 Kya to bhi karna zara, aap log comment karke… → so… what do we DO?! / tell me in the comments!
- Speech runs to the last frame (the compound cuts "batao"), so the outro dissolves in over the last 8 frames.

## Build (2026-10-19), Resolve project "genz", timeline GenZ_v1
- V1 compound `genz` (user's look, untouched: YAVG 140 / YLOW 45 / SAT 14.6)
- V2 B-roll A / V3 B-roll B (work/make_broll_dissolves.py, 8-f alpha dissolves + settle zoom): flag 17-63, home 105-132, office(V3) 124-156, typing 168-221, lounge(V3) 213-275, focus 299-344. CDL on each B-roll node 1: offsets don't move colour much in this default Rec.709 project; slopes do (lounge 1.12/1/0.88, office 1.07/1/0.93, typing 1.05/1/0.95).
- V4 popups_v3.mov (videos/genz-popups, PHONE UI x STICKER POP language: Bricolage Grotesque + Permanent Marker, hard-shadow sticker type, useful-o-meter bar fill/crash/reload, IG comment bar typing)
- V5 Felix logo bug 0-397 (Zoom 0.3, Pan 150, Tilt 760) · V6 outro_fadein_v1.mov 397-565 (end card from src f2, 8-f alpha fade-in)
- A1 voice (compound, -17.3 LUFS; mix -18 LUFS → normalise to -14 on Deliver) · A2 It's A Cool Thing (Mixkit 1164): music_a 0-258 stops dead on "nahi", music_b 307-565 resumes at the same song position, +8 dB under outro · A3-A5 SFX (work/make_audio.py, plan in work/audio_plan.json)
- No subtitles: pop-ups carry every line.
- Outro (user request, this reel only): V7 "Felix outro Gen Z (this reel)" = genz_outro_v3.mov 397-565 (videos/genz-outro). User feedback chain: v1 profile card (violet, face) → v2 "POP" (hot pink, rainbow, slang stickers; user liked the animations) → v3 = v2's animations in Felix colours (black / yellow-gold / gold / cream), NO face, logo in a turning gold ring, gold sparkles only, "a little sophisticated". Sources: index.html (v3), index_v2_pop.html, index_v1_profile.html. V6 brand outro kept but disabled. Outro SFX g08o_* (work/make_outro_audio.py) on A3-A5 at 408/419/468/470/472/489.
- Cover v2 in Felix colours (matches the v3 outro): renders/genz_cover_1080x1920.png + _grid_1080x1440.png; violet v1 kept as genz_cover_v1_violet_*.
- The user then swapped most of my B-roll for their own clips (IMG_4329.mov, VID_20261019_184156558.mp4) on V2/V3: don't overwrite.
- Covers: renders/genz_cover_1080x1920.png + genz_cover_grid_1080x1440.png (videos/genz-cover). Post caption: post_caption.txt
- Preview composite (ffmpeg, not the deliverable): work/preview.sh; Resolve check render: renders/genz_v1_check4.mp4
