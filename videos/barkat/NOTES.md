# Reel 14 "Barkat" (IMG_0077), 2026-10-25

- Footage IMG_0077.MOV (84 s, HLG portrait). The user cut it in their own Resolve project "barkat" into compound `barkat` on
  Timeline 1 (1084 f, 36.13 s @30). Timeline 1 untouched. Two setups: walk-and-talk 0-14.0 s (head y 450-900, pop-ups at chest
  height y 975-1248) and seated from 14.0 s (head from y ≈ 800, pop-ups in y 320-740 under the logo bug).
  Look as delivered (user's grade): YAVG ~155 / YLOW ~100 / SAT 16-30, left as is (renders/ref_compound.mov).
- Transcript: transcript/words.json (compound) + transcript/ranges.json. Whisper skipped 13.8-24.4 (the staff-salary lines):
  re-transcribed by overlapping ranges. Key times: barkat 1.23, mamlat 3.51, ache rakhna 3.95, payment 6.15, rokna 6.67,
  phir dekhiye 7.39, investment 10.51, zaroorat nahi 11.55, khud grow 12.7-12.93, normally 14.03, aasan 15.59, staff 18.16,
  salary 18.66, majboor 20.23, ladna mushkil 21.37, fayda 23.52, jinko achhe se jaante 25.32-26.62, last 28.47, tedha 29.76,
  pehle 32.17, munafiqat 33.23, upar 35.00, last word ends 36.1.

## Script → English
1. Want barakah in your business? Just keep your dealings clean.
2. Above all, never hold back anyone's payment.
3. Then watch: you'll never even need anyone's investment. Your business starts growing on its own.
4. Normally the easiest payment to hold back in a business is staff salaries,
5. because your staff is helpless; it's hard for them to fight you. So some people take advantage.
6. And the people you know well, they pay last,
7. and whoever acts tough, people often pay them first.
8. This hypocrisy (munafiqat) is why such people never rise.

## Timeline Barkat_v1 (Timeline 1 untouched)
- V1 compound `barkat` (+A1 voice) · V2 B-roll A / V3 B-roll B (work/make_broll_dissolves.py, 8-f alpha dissolves + settle zoom,
  light eq lift to the bright office): card payment 163 · saree shop 365 · textile workers 539 · head-in-hands man 596 (V3) ·
  coworkers laughing 755 · man shouting on the phone 887.
- V4 popups_v1.mov 0-1076 (videos/barkat-popups, language THE LEDGER, user brief "minimalistic, professional, trending":
  mask-rise word reveals, hairline rules, app-notification status pills [⏸ PAYMENT ON HOLD] (struck) / [NOT NEEDED] stamp /
  [⏸ ON HOLD] / [PAID LAST] / [PAID FIRST], a payment queue that reorders itself, gold shine sweeps, HYPOCRISY in two halves that
  lock together, RISE that lifts and drops. House type: ink-stroked Spartan caps + Lucida Fax italic, cream/yellow, no backdrop).
  Timing table AT at the top of the script; `python work/retime.py` syncs the section attributes.
- V5 Felix logo bug 0-1076 (Zoom 0.3, Pan 150, Tilt 760) · V6 outro_fadein_v1.mov 1076-1244 (baked fade-in, 8 f before the last word ends).
- A2-A4 35 SFX (work/make_audio.py, plan in work/audio_plan.json): message pops on the pills, pencil on the strike, wood-hit stamps,
  paper slides for the queue, coins on PAID FIRST, light sweeps on the shines, whooshes on reveals/B-roll, outro reverb whoosh. Unlinked.
- No captions: every line is carried by a pop-up. No music (the user adds a song).
- New stock: 6 Pexels clips in broll/ (SOURCES.tsv). 7581228 was rejected (used in Reel 02).
- Post caption: post_caption.txt.
