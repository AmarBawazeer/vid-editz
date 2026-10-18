---
name: stock-broll-sourcing
description: Find and download free stock B-roll, music, SFX, icons, fonts and map backgrounds from the internet for edits (the user gave standing permission to use the internet for this). Covers which sites work from this machine, search terms for Hyderabad land-marketing videos, how to preview and pick clips, and where to file them. Use whenever an edit needs B-roll, music, sound effects, icons, fonts or a map.
---

# Sourcing B-roll and components

The user has given **standing permission to search and download** from the internet for edits (2026-10-13). Pick what makes the edit look professional and right for the topic (see the style guide in `land-marketing-video` §5).

## What works from this machine (tested 2026-10-13, curl with a browser User-Agent)
| Need | Source | How |
|---|---|---|
| Stock video | **Pexels** | `https://www.pexels.com/search/videos/<query>/?orientation=portrait` (or `landscape`). In the HTML, grep `https://videos.pexels.com/video-files/<id>/<id>-<hd\|uhd\|sd>_<w>_<h>_<fps>fps.mp4`. Sizes go up to 2160x3840. |
| Stock video | **Mixkit** | `https://mixkit.co/free-stock-video/<tag>/`. Grep `https://assets.mixkit.co/...-1080.mp4` (also `-360.mp4` previews). |
| Stock video | **Coverr** | `https://coverr.co/s?q=<query>`. The page is large; grep for `.mp4`. |
| Music | **Mixkit** | `https://mixkit.co/free-stock-music/tag/<corporate\|inspiring\|ambient\|cinematic>/`. Grep `https://assets.mixkit.co/music/<id>/<id>.mp3`. |
| SFX | **Mixkit** | `https://mixkit.co/free-sound-effects/<whoosh\|swoosh\|pop\|riser\|click>/`. Grep `https://assets.mixkit.co/active_storage/sfx/...mp3`. |
| Icons | **Lucide** (clean line icons) | `https://cdn.jsdelivr.net/npm/lucide-static@0.460.0/icons/<name>.svg` (map-pin, route, plane, school, hospital, trees, shield-check, landmark, car, train-front…). Recolour the stroke, then rasterise to PNG for Resolve. |
| Fonts | **Google Fonts** | Montserrat, Poppins, Inter, Playfair Display: download TTFs from the google/fonts GitHub repo, then install for the user (Resolve needs them installed). Ask before installing. |
| Map backgrounds | **CARTO basemap tiles** | `https://a.basemaps.cartocdn.com/<dark_all\|light_all\|voyager>/<z>/<x>/<y>.png` (@2x for retina). Stitch a grid of tiles with Python/ffmpeg into one image around the project, then add the pin/route/labels as separate Resolve layers. |
| Blocked | Pixabay, Videvo | 403 for scripted downloads. A free Pexels/Pixabay API key from the user would make search more reliable. |

Always send a browser User-Agent: `curl -A "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36" -L`.

## Workflow
1. **Shot list first:** what each gap in the edit needs (e.g. "3 s aerial of a highway interchange, golden hour, vertical").
2. **Search 2-3 queries per shot.** Download the **smallest preview** (sd/360) of 5-10 candidates into the scratchpad.
3. **Look before choosing:** make a contact sheet per candidate (`ffmpeg -i c.mp4 -vf "fps=1,scale=320:-1,tile=6x1" -frames:v 1 sheet.png`) and view it with Read. Reject anything that fails the checks below.
4. **Download the best version** of the winners: 1080p minimum, 4K when it will be cropped to 9:16 or punched in. Prefer the orientation the edit needs.
5. **File and log it:** save to `assets/stock/{video,music,sfx}/` with a descriptive name (`aerial_highway_interchange_pexels-14590277.mp4`). Add a row to `assets/stock/SOURCES.tsv` (`file  source  url  notes`) so clips can be found again or swapped.
6. Import into a **Stock** bin in Resolve and grade it to match the main footage.

## What makes a clip "right" (reject otherwise)
- Looks like **India / Hyderabad / the Deccan**: red soil, boulders, palms, Indian roads/vehicles/people. No Western suburbs, snow, Gulf desert or obviously foreign signage (unless the shot is meant for the Gulf audience, e.g. a Dubai skyline in an NRI-targeted hook).
- Steady, sharp, well exposed, ideally golden-hour or bright daylight. No watermarks, logos or on-screen text.
- Matches the mood: aspirational, calm, family-oriented, prosperous. Avoid gloomy, chaotic or slum footage, and avoid overused cliché clips if a better one exists.
- Frame rate: 24/25/30 fps all fine. 50/60 fps is good for slow-motion. Note the fps in SOURCES.tsv.
- Length ≥ 5 s so there's room to trim.

## Search terms that fit land-marketing edits
- **Hyderabad:** `hyderabad`, `hyderabad aerial`, `hitec city`, `charminar`, `hussain sagar`, `hyderabad night`, `hyderabad traffic`, `indian city skyline aerial`.
- **Land/plots:** `aerial farmland india`, `drone agriculture field`, `empty land aerial`, `red soil field`, `palm trees aerial`, `road through fields drone`, `new road construction india`, `street lights road`.
- **Connectivity:** `highway interchange aerial`, `expressway drone`, `airport runway`, `airplane takeoff`, `metro train india`.
- **Lifestyle/trust:** `indian family new home`, `handshake real estate`, `house keys`, `couple looking at land`, `kids playing park india`, `indian businessman phone`.
- **NRI angle:** `dubai skyline`, `airport arrival family hug`, `video call family india`.
- **Texture/transitions:** `sunrise over fields`, `clouds timelapse`, `light leak`, `film grain overlay`, `bokeh gold`.
