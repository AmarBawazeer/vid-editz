---
name: stock-broll-sourcing
description: Find and download free stock B-roll, viral hook clips, real images (instead of icons/emoji), music, SFX, fonts and map backgrounds from the internet for edits (the user gave standing permission to use the internet for this). Covers which sites work from this machine, search terms for Hyderabad land-marketing videos, how to preview and pick clips, and where to file them. Use whenever an edit needs B-roll, music, sound effects, icons, fonts or a map.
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
| Real images (replace icons/emoji) | **Bing Images** | Google search blocks scripts (curl gets a JS stub, headless Chrome gets a reCAPTCHA, tested 2026-10-26), so search Bing, which indexes the same photos: `https://www.bing.com/images/search?q=<query>&form=HDRSC2`, grep `murl&quot;:&quot;<full-res url>`. See §Real images. |
| Viral clips | **yt-dlp** (`uv tool install yt-dlp`, exe in `~/.local/bin`: `export PATH="$HOME/.local/bin:$PATH"`) | See §Viral hooks. |
| Icons | **Not used any more** (user rule 2026-10-26: no emojis/icons; real images instead). Lucide/Fluent notes kept only for reference. | |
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

## Real images (user rule 2026-10-26: no emojis or icons)
Pop-ups that need a picture get a **real photo or real screenshot**, the kind you'd find on Google Images: the actual landmark, road, airport, document type, product, news headline.
1. Search Bing Images (table above) with the exact thing named in the script plus the place ("rgia airport hyderabad terminal", "outer ring road hyderabad", "charminar"). Take 5-10 `murl` candidates, download them into a fresh folder in the scratchpad (`curl -A <UA> -L`), and look at a contact sheet before picking.
2. Pick: sharp, ≥ 1000 px on the long side, no watermark (reject dreamstime/shutterstock/alamy previews), clearly the real place/thing. Prefer official/tourism/news sources.
3. For a "screenshot" look (news headline, search result, a listing), open the real page in headless Chrome and crop: `"/c/Program Files/Google/Chrome/Application/chrome.exe" --headless=new --hide-scrollbars --window-size=1080,1920 --screenshot=<out.png> <url>` (works on normal sites, not on google.com).
4. Save to `assets/stock/images/<descriptive>_<domain>.jpg` and log it in SOURCES.tsv (file, source page, image url, notes). Place it static (no animation) per `land-marketing-video` §5a.

## Viral hooks (user rule 2026-10-26)
For each reel, find videos that went viral on the reel's concept and use them as hook B-roll or as a style reference (`instagram-reels-editing` §3).
- **Find:** `yt-dlp --print "%(id)s %(view_count)s %(duration)s %(title).70s" "ytsearch30:<concept> shorts" | sort -k2 -n -r | head` ranks results by views (tested: works without a login). Search the concept, not "real estate": e.g. "nri coming home emotional", "landlord vs tenant", "price hike reaction", "hyderabad biryani queue". Instagram/TikTok links usually need cookies (`--cookies-from-browser chrome`); ask the user before using their browser login.
- **Download only the hook seconds:** `yt-dlp -f "bv*[height<=1920]+ba/b" --merge-output-format mp4 --download-sections "*0-6" -o "assets/stock/video/viral_<topic>_%(id)s.%(ext)s" <url>`. Make a contact sheet, pick the 1-3 s moment, and convert to CFR 30 fps like any phone footage.
- **Use:** crop/reframe to 9:16, cut it into our edit (never the whole video), hide or crop out other creators' watermarks and burnt-in captions, put its audio on its own track. Log the URL and channel in SOURCES.tsv. Don't use the same viral clip in two reels.
- **Style reference:** when a clip can't be used (wrong look, landscape talk, foreign), note what makes its first 2 s work (line, framing, cut rhythm) in the reel's plan and copy that structure with our footage.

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

## Borrowed news footage with blurred faces (reel 0439, user rules 2026-11-08)
- Find clips with yt-dlp (C:\Users\user\.local\bin\yt-dlp.exe): rank a search by view count, then check the channel. Shorts hashtag pages (youtube.com/hashtag/<tag>/shorts) often give vertical clips, but most are news templates (anchor, text plates, bugs): reject those.
- Download only the seconds needed (--download-sections "*0-90") and log every source in assets/stock/SOURCES.tsv.
- Blur ONLY the main subjects' faces (YuNet score >= 0.75, persistent frames, top two per frame, manual tracks for profiles). No blobs on posters, walls or background people. Pipeline: videos/0439/work/make_broll.py.
- Do NOT credit the source on screen or in the post caption once faces are blurred (user: "so we dont have to mention their tag").
- Show 16:9 footage whole, fitted to the frame width over a blurred, darkened copy of itself. A 9:16 crop of landscape footage looks "too zoomed in" (1.8x).
- Check every clip with --debug and at full size before it goes on the timeline.
