# Reel: negative

## Footage (originals, never modified; check with `md5sum -c footage/MD5SUMS.txt`)
- IMG_4326.MOV: 24.95 s, HEVC 3840x2160 rotated -90 (portrait), HLG, 29.97 fps VFR, AAC 48 kHz stereo
- IMG_4327.MOV: 21.31 s, same format

## Folders
- footage/: originals
- work/: CFR copies, 16 kHz WAVs, intermediates
- transcript/: WhisperX JSON, SRT
- broll/: new Pexels clips for this reel (log in assets/stock/SOURCES.tsv)
- audio/: cleaned voice, music/SFX gain copies
- frames/: gridded frame grabs, cover frames
- renders/: ffmpeg previews, HyperFrames alpha .movs (new name per re-render)
- Pop-ups/cover: copy a HyperFrames template from videos/ into negative-popups / negative-cover once the animation language is picked

## Build (2026-10-19), Resolve project "negative", timeline Negative_v1 (Timeline 1 untouched)
- V1 user's compound `negative` (CDL Sat 1.22 only; exposure already on target) · V2 B-roll: tired man 1.8-3.06, ink plume 4.57-7.17, studying late 9.57-11.83, summit 11.83-13.63 · V3 popups_v1.mov (videos/negative-popups, ink -> gold language, Urdu poetry card 17.7-22.5) · V4 Felix logo bug (Zoom 0.3, Pan 150, Tilt 760) · V5 Felix outro 675-820
- A1 voice (compound) · A2 Complicated (Mixkit 281) from 2.64 s: gap after "angry for?", drop on "If at all" · A3-A5 SFX (work/make_audio.py bakes the gains)
- Subtitles EN: only "I never understood" / "why they keep" (everything else is carried by pop-ups)
- Covers: renders/negative_cover_1080x1920.png + _grid_1080x1440.png (videos/negative-cover). Post caption: post_caption.txt
