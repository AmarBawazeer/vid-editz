# Stock B-roll, stickers, SFX

Tell the user before downloading the first time. Save to `assets/stock/{video,music,sfx,images}/` and log every download in `assets/stock/SOURCES.tsv` (`file  source  url  notes`). Don't reuse B-roll across reels: the same clip twice looks cheap, and the log lets you check. Check each site's licence for the client's use.

## Sources
| Need | Source | How |
|---|---|---|
| Video | Pexels | `bash scripts/pexels_search.sh "<query>" portrait 12 | bash scripts/preview_sheet.sh work/sheet.png work/cand`, then view the sheet |
| Video | Mixkit, Coverr | `mixkit.co/free-stock-video/<tag>/`, `coverr.co/s?q=<query>` |
| Music, SFX | Mixkit | `mixkit.co/free-stock-music/tag/<mood>/`, `mixkit.co/free-sound-effects/<whoosh|click|...>/`. Space out downloads: connections reset after about 10 in a row |
| Photos, stickers | Adobe Stock connector, if connected | `asset_search` (StockAsset, `filters.pricing: "free"`), then `asset_license_and_download_stock`, then `image_remove_background` on the licensed URL |
| Photos | Pexels | Remove backgrounds with a tool that handles objects: `hyperframes remove-background` only finds people |

Send a browser User-Agent with curl: scripted downloads are often refused otherwise.

## Choosing a clip
- It must match the line being spoken, literally where possible, and the place and people of the audience. A foreign-looking street breaks the story for a local viewer.
- Look at the contact sheet, then zoom into the clip you pick: what people hold or read, signs, watermarks, logos, third-party phone numbers, the client's `no_go` list. Be wary of a whole shoot once one clip from it fails.
- Steady, sharp, well exposed. 1080p at least, 4K if you will crop or punch in. At least 5 s long.
- Check `broll` clips at speed: a shot that lasts 10 frames needs its subject to read instantly.

## Preparing a clip (9:16)
```bash
ffmpeg -ss <s> -i src.mp4 -frames:v <n> -vf "fps=30,scale=-1:1920,crop=1080:1920:(iw-1080)*0.30:0,setsar=1" -an -c:v prores_ks -profile:v 2 videos/<reel>/broll/b1_name.mov
```
Change `0.30` to frame the subject. Phone or WhatsApp footage is variable frame rate: make a constant-rate copy first (`fps=30`).
