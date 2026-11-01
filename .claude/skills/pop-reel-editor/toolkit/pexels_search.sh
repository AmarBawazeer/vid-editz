#!/usr/bin/env bash
# Usage: pexels_search.sh "<query>" [portrait|landscape] [max]
# Prints: <id> <best file url (<=2160 wide portrait / <=3840 landscape)> for each video on the Pexels search page.
q="$1"; o="${2:-portrait}"; max="${3:-12}"
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
enc=$(printf '%s' "$q" | sed 's/ /%20/g')
curl -s -A "$UA" -L "https://www.pexels.com/search/videos/${enc}/?orientation=${o}" \
 | grep -oE 'https://videos\.pexels\.com/video-files/[0-9]+/[0-9]+-(hd|uhd|sd)_[0-9]+_[0-9]+_[0-9]+fps\.mp4' | sort -u \
 | awk -F'[/_-]' '{id=$6; split($0,a,"_"); w=a[2]; h=a[3]; px=w*h; if(!(id in best) || (px>bp[id] && px<=8294400)){best[id]=$0; bp[id]=px} if(!(id in sm) || px<sp[id]){sm[id]=$0; sp[id]=px}} END{for(i in best) print i, best[i], sm[i]}' | head -n "$max"
