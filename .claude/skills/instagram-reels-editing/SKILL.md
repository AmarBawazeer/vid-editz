---
name: instagram-reels-editing
description: How to edit Instagram Reels (9:16 vertical short-form) in DaVinci Resolve: specs, safe zones, hooks, retention pacing, captions (Hindi/Urdu speech → English captions), cover frame, music rules for business accounts, export settings. Use for any Reel, Short, or vertical social video, together with land-marketing-video when the Reel sells land.
---

# Instagram Reels editing

Editing now happens in Lumen: wherever this says Resolve, follow the mapping in `lumen-editing`. The rules themselves are unchanged.

Researched 2026-10-13. Instagram changes limits often, so re-check anything marked *(verify)* before relying on it.

## 1. Specs
- **Canvas:** 1080x1920, 9:16, 30 fps (keep 25 fps if all the footage is 25). In Resolve, the timeline settings need *Use vertical resolution*, or 1080x1920 set directly.
- **Length:** ads 15-30 s, organic 20-60 s. Reels up to ~3 min can be recommended to non-followers *(verify)*. Longer uploads are allowed for some accounts but get less reach. Shorter Reels with higher completion beat longer ones.
- **Export (Deliver page):** H.264 MP4 (or H.265), 1080x1920, 30 fps, ~20-25 Mbps VBR, AAC 48 kHz 320 kbps. Instagram re-encodes everything, so upload high quality. Loudness about **-14 LUFS integrated**, true peak ≤ -1 dBTP.
- **Cover:** a separate 1080x1920 frame. The profile grid crops it to the centre **3:4 (1080x1440)**, so keep the title and face inside that.

## 2. Safe zones
Guide overlay: `assets/reels_safe_zone_1080x1920.png`. The red areas are covered by the Instagram UI; the yellow box is the grid-cover crop.
- Red = keep text and key subjects out: **top 14 % (269 px), bottom 35 % (672 px), 6 % (65 px) each side**. This is the conservative zone used for ads. Organic Reels are a little more forgiving at the bottom (~420 px), but the right edge holds the like/comment/share buttons, so keep text off the right ~120 px from y≈900 down.
- Put the guide PNG on the **top video track named "SAFE ZONE – disable before render"**. Turn the track off (or delete it) before delivering.

## 3. Retention: what the edit must do
Ranking cares most about **watch time / completion** and **DM shares (sends)**. Likes matter less. **Originality** matters too: reposted or watermarked content (TikTok/CapCut logos, other people's clips) loses reach.
- **0-2 s hook:** visual, on-screen text and voice all hit at once. Never open on a logo, a slow fade or "Hi guys". Start mid-action (drone reveal, walking through the gate, a price on screen).
- **Hook text** sits in the upper-middle safe area and stays up for the first ~3 s. Use 4-8 words maximum.
- **Pattern interrupt every 2-4 s:** a cut, punch-in (110-120 % scale), B-roll, graphic pop or angle change. Remove every pause, breath gap and stutter, but leave enough air for the speech to sound human.
- **Captions on always** (most viewers watch muted). Show 1-4 words at a time, centred around y≈1100-1250, and highlight key words (price, distance, size) in the brand colour.
- **SFX:** a whoosh on transitions, a pop/click on graphic entries, a riser into the reveal. Keep them about -18 dB under the voice.
- **Loop ending:** the last frame should flow back into the first, or end on a CTA line. No long end slates. Keep the logo/CTA to ≤ 2 s.
- **Ask for the share:** e.g. "Send this to someone looking for a plot", or for overseas buyers "Send this to a friend in Dubai who wants land back home". Sends are the strongest reach signal.

## 4. Captions: Hindi/Urdu speech → English captions (the main job)
Most videos are spoken in Hindi, Urdu or Hinglish, and the captions are **English translations**. The steps:
1. **Transcribe with timings:** extract 16 kHz mono WAV, then `scripts/transcribe_file.py <wav> <out.json> hi`. Force `hi` even for Urdu speakers: spoken Hindi and Urdu are close to the same language, and only the script differs. The original-language text is only a timing guide; nobody sees it. Don't use Whisper's built-in `translate` task: it loses word timings and translates woodenly.
2. **Translate it myself, phrase by phrase:** natural, punchy ad English, not literal. Keep the meaning, the sales energy and the speaker's tone.
   - Keep the terms buyers know as-is: **lakh, crore, gaj, bigha, sq yd**, place names, project name. Write "₹25 lakh", not "2.5 million rupees". Add an English unit or a currency equivalent only if the client wants it for the NRI audience.
   - Proper nouns, numbers and approvals must match the audio exactly. If a word is unclear in the audio, mark it `[??]` and ask. Never guess a price, distance or number.
   - English words spoken in Hinglish ("plot", "gated society", "registry", "open plot", "villa plot") stay as they are.
   - **Hyderabadi Dakhini** is common: e.g. *nakko* = no/don't, *hau* = yes, *kaiku* = why, *hallu* = slowly. Translate the meaning, and keep the local flavour where it sells ("Hyderabad ka asli investment" → "Hyderabad's real investment"). Telugu words mixed in (e.g. *ekkada*, *undi*) get translated too. If a phrase is unclear, mark it `[??]` and ask.
   - Units and places stay local: **sq yd / gaj, guntas, acres**, ORR exit numbers, area names (Shamshabad, Shadnagar, Kandukur, etc.). Spell them the way the client spells them.
3. **Re-time to the English:** one caption = one idea, broken where the speech naturally pauses. Reels style is **≤ 3-5 words per caption**, a single line of ≤ ~32 characters, on screen for 0.7-2.5 s. Captions start when the phrase starts in the audio, not when the English word order would put them.
4. **Write the SRT and import it** as a subtitle track named `EN`. Optionally add a second track `HI` with the original script if the client wants bilingual captions.
5. **Keep it editable:** burn the captions in only at render time (Deliver → Subtitle Settings → *Burn into video*). For animated word-pop or keyword-highlight captions, use Text+ clips on their own track instead, one clip per caption.
6. **Captions and pop-up graphics never overlap (user's fix, Reel 01).** While a pop-up graphic is on screen, delete the captions under it: the graphic carries that line. Captions return when the graphic ends. Line breaks are fine for a long last caption ("anyone gets / something free"), and drop the full stop at the end of a caption. The subtitle *style* can't be read or set through the API: ask the user, or copy it from the last reel's track in the Inspector.
7. **Before handover, check:** every caption against the audio for the meaning, not just the timing. Numbers, prices, distances and names are exact. No caption sits in the red safe-zone area.

## 5. Music & audio
- Default: put a fitting track in the edit, sourced via `stock-broll-sourcing` (Mixkit music works from here). Pick by mood: cinematic/inspiring for drone reveals, light modern beats for fast Reels, soft piano for testimonials. Cut the edit to its beats.
- Business accounts often can't add "trending" songs in the Instagram app, and commercial songs in an upload can get muted. If the client wants in-app audio, also deliver a **no-music version** (voice + SFX only).
- Keep music on its own track (A2), ducked about 12-15 dB under the voice-over.

## 6. Audience: India + NRIs + Gulf buyers
The client markets land to buyers in India, to **NRIs (especially in the Gulf)**, and to Gulf nationals (Emiratis, other Arabs). All the land is in Hyderabad, Telangana.
- **Languages:** speech is mostly Hindi/Urdu, with **English captions** (see §4). Make extra versions (e.g. different hook text for India vs Gulf viewers) only when asked. Put each one on its own timeline (`Reel01_IN`, `Reel01_GULF`) sharing the same footage, with only the text tracks swapped.
- **Currency:** show the local price plus the viewer's currency, e.g. "₹25 lakh (≈ AED 1.1 lakh / USD 30k)". Make the exchange-rate line a Text+ that's easy to update, and label it "approx.".
- **What remote buyers worry about**, answered on screen: clear title / approvals, buying without visiting (video site visit, power of attorney), NRI home loans, the developer's track record, who looks after the land, and resale/exit. One worry answered per Reel works well (FAQ / myth-vs-fact formats).
- **Cultural fit for Gulf audiences:** modest dress and imagery, no alcohol/party scenes, family-oriented framing. During Ramadan, adjust tone and posting. Post on Gulf time (UTC+4) when targeting the UAE.

## 7. Reel formats that work for land
- **Drone reveal + price:** hook text "200 sq yd plot · 15 min from the airport · ₹X lakh", then map, plot outline and CTA.
- **POV / walk-through:** a gimbal shot walking from the gate to the plot, with a presenter or text beats.
- **Number countdown:** "3 reasons NRIs are buying here" with fast cuts per reason.
- **Myth vs fact / FAQ:** a presenter answers one buyer question (title, approvals, NRI loans, buying remotely).
- **Progress update:** before/after of road, boundary wall and gate (dated on screen). Builds trust with remote buyers.
- **Testimonial:** buyer on site, ideally an NRI buyer for the NRI audience, with a name lower third and consent.
- **Site-visit vlog:** a family arrives, tours and books. Good for sends ("tag/send to family").

## 8. Resolve track layout (vertical)
V1 main footage · V2 B-roll / punch-in clips · V3 maps, plot outlines, graphics · V4 hook text & callouts (Text+) · V5 logo bug · V6 CTA / end card · V7 **SAFE ZONE guide (off)** · subtitle tracks per language · A1 voice · A2 music · A3 SFX.
The user's own Felix layout (Reel 01): V1 footage · V2 B-roll + Felix outro · V3-V4 pop-up graphics · V5 adjustment clip over the whole reel · V6 Felix logo · A1 voice · A2 SFX · A3 music. Follow it.
Also deliver a 1080x1920 **cover still** (Deliver → still, or a separate 1-frame timeline) with editable Text+ title.
