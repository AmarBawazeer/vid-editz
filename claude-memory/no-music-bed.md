---
name: no-music-bed
description: "Don't add a music bed to reels; the user adds a popular song themselves. SFX are wanted."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 97b1cec2-1918-4faa-a395-dca552d65fc0
  modified: 2026-11-06T14:19:21.944Z
---

Don't add background music to a Felix reel. Do add sound effects matched to the motion graphics.

**Why:** On Reel 10 (rainwater, 2026-10-21) the user said "dont add the music i like the sound effects ill use a popular song later". They pick a trending song themselves.

**How to apply:** Skip the music download and the music bed track. Bake only the SFX gain copies, using A2 as an SFX track too. Leave headroom for a song (SFX peaks around -14 to -27 dBFS). Ask before adding music again. Related: [[fun-but-on-brand]].

**Exception (2026-11-06, reel 0424):** when the user hands over a song link themselves ("use this song <youtube url>"), lay it in: yt-dlp the audio, bake it ~15 dB under the voice (voice was -24 LUFS → song gain -27 dB), short fade in/out, on its own audio track, cut to the timeline's real end (re-probe first: the user may have trimmed the timeline or removed the outro in the meantime).

**2026-11-12 (Reel 0534):** the user handed over an MP3 (Hans Zimmer "Time") and asked: low under the voice so the presenter is audible, volume rises when the outro rolls in, and the PEAK of the music lands on the outro. How I did it (`videos/0534/work/music_0534.py`): find the song's big hit from a per-second loudness scan, align it to the moment the outro dissolves in, bed at about -31 LUFS under the -14 LUFS voice, 0.9 s swell to about -15 LUFS, fade out with the end card. Do this by default whenever a song is supplied.

**2026-11-12 (Reel 0540):** the user said "check my music library add what ever you think is best in that lol and keep the voices in the songs to zero". Their library is the Windows Music folder (`~/Music`, YTDown MP3s, many marked Instrumental). When asked to add music, pick from there, instrumental only (no vocals anywhere in the stretch used), and don't repeat a song from an earlier reel (0534: Hans Zimmer "Time"; 0540: Flawed Mangoes "Dramamine", then ATC "All Around the World" instrumental; 0565: C418 "Aria Math"). My interpretation: music is still only added when the user asks for it.
