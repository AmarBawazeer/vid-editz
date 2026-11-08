# Reel 13 "Duniya ka system" (IMG_0052), 2026-10-24

- Footage IMG_0052.MOV (49.3 s, 4K HLG portrait, seated desk shot, Felix office). The user cut it in their own Resolve project
  "dunyasystem" into compound `dunya` on Timeline 1 (1037 f, 34.57 s @30). Timeline 1 untouched.
  Look as delivered: YAVG 140 / YLOW 66 / SAT 27 / U 118 / V 138 (renders/ref_compound.mov), left as is.
- Transcript: transcript/words.json (compound) + transcript/ranges.json. Whisper skipped 15.7-17.75 and hid 17.9-19.5 in one
  "word" (the "grow nahi ho rahe… change the job… har insaan ka haq" line) and cut the ending: re-transcribed by range.
  Key times: dream 2.76, achieve 3.86, mehngi 5.60, inflation 7.52, khayal 8.40, sachchai 10.50, mehnat 11.34, aage 12.84,
  do saal 14.22, grow nahi 15.90, change the job 16.74, haq 17.77-18.55, yahi kismat 19.93, apne haathon 22.72, do saal 24.39,
  hunar 27.13, company 29.54, fayda nahi 30.88, pehle 31.50, sudhariye 32.60, baad mein 33.39, job change karna -34.5.

## Script → English
1. The world works like this: you dream of something, and by the time you get there, it has become more expensive.
2. So when you dream, you have to account for inflation too.
3. Move ahead in life only through honest hard work.
4. If you've worked somewhere for two years and you're not growing, change the job. Everyone has the right to grow.
5. If you tell yourself "this is my fate", then you're making that fate with your own hands.
6. But if in those two years your skills haven't grown, or the company hasn't gained much from your work,
   fix yourself first. Change the job after that.

## Timeline Dunya_v1 (Timeline 1 untouched)
- V1 compound `dunya` (+A1 voice) · V2 B-roll A / V3 B-roll B (work/make_broll_dissolves.py, 8-f alpha dissolves + settle zoom):
  veg market 134 · rupee notes 218 · elderly artisan 308 · potter's hands 358 (V3) · pensive office worker 422 (warmed, colorchannelmixer
  slope) · man packing his desk 494 (V3) · man looking at his hand 656 · Urdu handwriting 809 · young man taking notes 941.
- V4 popups_v3.mov (v3, user: no dark shadow behind the graphics, earlier reels' look not Tranquil's → no glow, ink-stroked
  Spartan Black / Lucida Fax italic, yellow #ffd21f + cream, ink-bordered chips; v1 collided with the logo bug: the whole layer
  scaled 72 % from (540,150) + dropped 150 px so it lands in y 300-617, between the logo (y 50-295) and the hair (y ≈ 600).
  videos/dunya-popups, language THE CLIMB: letters step up like stairs, odometers, staircase + gold dot,
  receding house with rolling ₹ tag, inflating INFLATION, flat line kinking up, RIGHT stamp, pen writing in Great Vibes script,
  ✕ checklist, numbered badges). Timing table AT at the top of the script; `python work/retime.py` syncs the section attributes.
  The raw-clip "WAIT." beat was dropped (only 0.3 s before "do saal" in the cut).
- V5 Felix logo bug 0-1029 (Zoom 0.3, Pan 150, Tilt 760) · V6 outro_fadein_v1.mov 1029-1197 (baked fade-in, 8 f before the last word ends).
- A2-A5 54 SFX (work/make_audio.py, plan in work/audio_plan.json): footsteps under the walking dot, coin clinks on the tag rolls,
  balloon on INFLATION, wood-hit landings, month ticks, pencil for the pen and ✕ marks, B-roll whooshes, outro reverb whoosh. Unlinked.
- No captions: every line is carried by a pop-up. No music (the user adds a song).
- New stock: B-roll in broll/ (9 Pexels clips), SFX clinking-coins 1993, inflating-balloon 3073, balloon-blows-up 3071,
  footsteps-heels-pavement 542 (all in SOURCES.tsv).
- Post caption: post_caption.txt.
