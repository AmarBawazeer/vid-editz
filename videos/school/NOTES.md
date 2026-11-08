# Reel 16 "School" (what school never teaches), IMG_0138, 2026-10-28

- The user cut IMG_0138 (104.6 s, 4K portrait bt709, seated at the Felix desk) into compound `school` on Timeline 1 (1888 f, 62.93 s @30)
  in their own project "school". Timeline 1 untouched. Head y ~680-1000, gold wall sign y ~270-620. Look as delivered: YAVG ~135 /
  YLOW ~58 / SAT ~31, left as is (work/compound_v1.mov).
- Transcript: work/cranges.json + cranges2.json (overlapping ranges on the compound; "20 ya 25 saal" confirmed in two ranges).

## Script -> English
Schools and colleges take huge fees, but never teach kids financial planning. Nor is there any place that teaches you parenting and
its challenges. Whatever we see at home is all we learn, so we stumble through life, and our kids go through the same routine. Home
has to teach us, but years of school only teach us to get a job. Think critically? Everyone laughs or mocks you. We all need to revisit.
For years we keep saying "school, school", and keep paying lakhs for 100 years, or is teaching our kids a skill more important? Just
over "what will people say", we spend the most important 20-25 years of life studying, and once the kid settles it's to tell others
"my kid is settled". Kids who aren't employable today are told about kids with good jobs and demotivated by their parents. Fixing our
own home matters most. We're all victims of capitalism, but the way out of this trap, we have to build ourselves.

## Timeline School_v1
- Subtitle track: school_EN.srt, 31 captions, 2-3 words, only where no pop-up is up. Style it once in the Inspector to match the pop-ups:
  League Spartan ExtraBold, cream #FFF4D6, black outline, no box, ~70 px, y ~1150-1250.
- V1 compound in 9 pieces; punch-ins 1.15 (AnchorPointY 120) on 426-506, 744-823, 1259-1412, 1482-1573.
- V2/V3 B-roll (work/make_broll_dissolves.py, 8-f alpha dissolves + settle zoom): hook = Prince Ea "I sued the school system" (30M) 8.3 s,
  father+daughter tablet, boy copying his dad, schoolboys marching, headset office job, rupee tower -> boy hammering (V3), downcast boy ->
  father and son reading (V3).
- V4 popups_v2.mov (videos/school-popups). Language = TEACHER'S RED PEN: words write on left to right, red-pen circle / underline /
  strike / "0/10" grade draw themselves, wipe-off exits. Real photo: job-fair crowd (National Herald) on "not employable today?".
- V5 Felix logo bug 0-1878 (two pieces, Zoom 0.3 / Pan 150 / Tilt 760) · V6 outro_fadein_v1.mov 1878-2046 (8 f before the last word ends).
- User then re-placed things (split V4 into 3 pieces with their own transforms, removed some B-roll) and said some graphics
  appeared/disappeared too abruptly: popups_v3.mov = every word/photo/credit fades up out of a soft blur with the write-on, exits drift
  up into a blur (0.36 s, ending where the old wipe ended). Swapped in with replace_clip on the pool item (still named popups_v2.mov),
  so the user's placements stayed untouched.
- Music (user asked for BGM on this reel): A5 s16_music_bed_hiphop02_v1.wav, Mixkit "Hip Hop 02" (738) 0-62.6 s + 1 s crossfade
  into the track's ending from 108 s; -36 LUFS under the -20.7 LUFS voice, +8 dB swell under the outro, fade-out by 68.2 s.
- A1 voice (compound) · A2 Prince Ea hook sound, -32 dBFS (mute if it fights the voice) · A3/A4 22 SFX (work/make_audio.py), unlinked. No music.
