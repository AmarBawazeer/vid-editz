---
name: land-marketing-video
description: Playbook for editing professional marketing videos that sell land / plots in Hyderabad, Telangana (plotted developments, open plots, farmland, site tours, drone flyovers, Reels/Shorts ads, YouTube walkthroughs). Use whenever editing, planning, captioning, or adding graphics or B-roll to land-sales footage for the land-marketing client.
---

# Editing videos that sell land

Editing happens in DaVinci Resolve (user, 2026-11-06: Lumen dropped). Ignore any Lumen mapping.

Land is hard to sell on video. An empty plot looks like a field, so the edit has to explain **where** it is, **what** the buyer gets and **why now**, and it has to look **premium and trustworthy**. Every edit follows the project rule in CLAUDE.md: deliver a **layered, editable Resolve timeline**, never a burned-in file. We are the editors: no legal/compliance review. Show whatever details the client gives us (prices, approval numbers, distances) exactly as given.

## 0. Collect before cutting (ask the user for whatever is missing)
- Project name, area/location, plot sizes, price or "starting from" price, any offer.
- Brand kit: logo (PNG/SVG with transparency), brand colours, font, phone / WhatsApp number, website. With no brand kit, use the default look in §5.
- Landmarks + distances/drive times the client wants shown.
- Target platform(s) and audience: Hyderabad/India buyers, Gulf NRIs, or both. Audience → hook, currency line, CTA (see `instagram-reels-editing` §6).

## 1. Hyderabad specifics (all the land is in Hyderabad / Telangana)
- **Units:** plots are sold in **sq yd (= gaj)**. Price is usually "₹X per sq yd" or a total in lakh. Farmland/open land uses **acres and guntas** (1 gunta = 121 sq yd; 40 guntas = 1 acre). Keep the client's units; don't convert to sq ft unless asked.
- **Landmarks buyers judge a plot by:** ORR (Outer Ring Road) exit number, Rajiv Gandhi International Airport (Shamshabad), HITEC City / Gachibowli / Financial District, highways (Bengaluru, Srisailam, Vijayawada, Mumbai), metro, big employers, schools, hospitals, plus big upcoming projects (RRR – Regional Ring Road, new city/industrial zones).
- **The look of the place:** Deccan plateau, red/brown soil, granite boulders, palms and neem trees, wide new layout roads with street lights. B-roll must look like *this* region, not Western suburbs or Gulf deserts.
- **Speech:** the presenters speak Hindi/Urdu, often **Hyderabadi Dakhini**, sometimes mixed with Telugu or English. Captions are English translations (see `instagram-reels-editing` §4).

## 2. Formats
| Deliverable | Aspect | Length | Notes |
|---|---|---|---|
| Instagram Reel / YouTube Short / WhatsApp status | 9:16, 1080x1920 | 15-45 s | Follow `instagram-reels-editing`. |
| Facebook / Instagram feed ad | 4:5, 1080x1350 | 15-30 s | Same edit as the Reel, re-framed. |
| YouTube site walkthrough / project film | 16:9, 1920x1080 (or 4K) | 1-3 min | Fuller story, presenter on camera, chapter titles. |
| Drone teaser | 16:9 + 9:16 | 20-40 s | Music-driven, plot boundary overlay, location map. |
| Testimonial / site-visit vlog | 9:16 or 16:9 | 30-90 s | Real buyers, lower third with first name + "Plot owner". |

For several formats, build the main timeline first, then make one timeline per other aspect ratio. Reposition the shots in each one; don't letterbox.

## 3. Story structure (default for ads)
1. **Hook (0-3 s):** the strongest visual, usually a drone reveal or a gate/arch shot, with a short line ("Plots 10 min from the airport", "Own land under ₹X lakh").
2. **Location (3-10 s):** an animated map pin plus distance callouts to 3-4 landmarks.
3. **The land (10-20 s):** plot boundaries outlined on drone footage, roads, gate, street lights, avenue trees, amenities (park, compound wall, clubhouse).
4. **Trust (20-30 s):** approvals badge (if the client gives one), a happy-buyer clip, a site-visit crowd, the developer's past projects.
5. **Offer + CTA (last 3-5 s):** price/offer, "Book a free site visit", phone/WhatsApp, logo. Add the approval/RERA line if the client supplies it.

For a long walkthrough, use the same beats with each one expanded, chapter titles between them, and the presenter as the through-line.

## 4. Shot & cut craft
- Open on movement (drone push-in or reveal, gimbal walk through the gate). Never open on a static wide of an empty field.
- Cut drone shots on the music beat. Talking heads: remove stutters and dead pauses, but leave breaths so it sounds human.
- Speed ramps only on drone moves, and sparingly. Resolve 21.0.x can't set clip speed through the API, so do ramps as retimed renders or leave them for the user.
- Ground-level detail shots (boundary stones, a fresh road, the sign board, an avenue of saplings) make the place feel real. Lay them as B-roll over narration.
- Fill gaps with **stock B-roll** (see the `stock-broll-sourcing` skill): Hyderabad skyline/HITEC City, ORR traffic, airport, aerial greenery, families, handshakes/keys, a sunrise over fields.
- Blur or crop anything that cheapens the pitch: garbage, competitor hoardings, number plates, random passers-by.

## 5. Professional look: the style guide
The edit should feel like a **premium real-estate brand**: calm, confident, clean. If in doubt, do less.
- **Typography:** one clean sans for everything (Montserrat, Poppins or Inter; Google Fonts), plus optionally one elegant serif for project names/headlines (Playfair Display, Cormorant). Maximum two fonts. Bold/semibold for headlines, regular for details. Generous letter-spacing on small caps labels.
- **Colour palette** (when the client has none): deep green or navy as the base, warm gold/amber as the single accent (prices, highlights, CTA), white text. At most one accent colour on screen at a time.
- **Text design:** short lines, lots of empty space, text on a soft dark gradient or a subtle rounded plate so it reads over any footage. Never more than ~8 words on screen at once (except the end card).
- **Motion:** pop-ups, captions and images are **static** (user rule 2026-10-26, see §5a): they cut on and cut off. Movement comes from the footage, punch-ins and B-roll, not from the graphics.
- **Transitions:** mostly straight cuts. Use cross-dissolves between drone shots and a whip or zoom transition only at a section change (max 2-3 per video). No star wipes, page curls, 3D cubes, glitch or flashy preset packs.
- **Grade:** warm, sunny, natural. Lift greens and sky a little, golden-hour feel, slight contrast, skin tones natural. Match all clips, stock included. No over-saturation or crushed blacks. Keep it in Resolve nodes (editable).
- **Music:** cinematic/corporate-inspiring, soft piano + strings, ambient pads, or modern light beats for Reels. No meme sounds, no loud EDM drops, no Bollywood songs unless the client asks. Duck the music 12-15 dB under the voice.
- **SFX:** subtle whooshes on graphic entries, a soft "pop" on map pins, a riser into the reveal. Quiet, never comic.
- **Avoid:** emojis and icons of any kind (Fluent 3D emoji, Lucide line icons, clip-art; user rule 2026-10-26: use real images instead, §5a), rainbow text, heavy drop shadows, shaky zooms, too many punch-ins, cheap lens-flare packs, stock clips that look foreign.

### 5b. Felix house style v2 = the editorial system (user, 2026-11-04). This overrides 5a.
The user judged the 5a look ("yellow Lucida Fax / League Spartan with black strokes, stickers, scribbles, slaps") as having "a genz vibe" and asked for something professional. Every Felix graphic now follows **`editorial-motion-graphics`**: ivory Fraunces serif lines that rise out of a mask, small tracked Geist labels, gold hairlines, a soft scrim, no strokes or boxes, slow confident eases, one hero at a time. Pop-ups are still motion graphics (never static text on a plate), lists are still one graphic, graphics still end with their sentence, prices and names still exactly as given. Keep 5a only as history of what was rejected.

### 5a. Felix Real Estate house style v1 (learned from the user's fixes to Reel 01, 2026-10-15; superseded by 5b on 2026-11-04). This overrides the generic rules above.
- *2026-10-26 interlude (superseded by 5b, which animates again):* **pop-ups were NOT animated.** A pop-up cuts on when its line starts and cuts off when the line ends: no slide, scale, stagger, write-on, draw-on, count-up, bounce or exit animation. Still no box/plate behind text (the 2026-10-15 rule stands); legibility comes from the black ink outline (`popup-house-look`). Keep pop-ups few and purposeful ("don't animate everything").
- **No emojis or icons; use real images (user rule 2026-10-26, still applies; 2026-11-05 form is in `editorial-motion-graphics`).** Where a pop-up used to get a Fluent 3D emoji, Lucide icon or drawn SVG, use a **real photo/screenshot found via Google-style image search** instead: the actual place (Charminar, ORR, RGIA airport), the real product/object, a real news headline or a search-results screenshot. Source them per `stock-broll-sourcing` §Real images. Place the image static, cut on/off, with a clean thin border (white or brand gold, 6-8 px) or as a straight cut-out; no drop-shadow backdrop, no Ken Burns. One image per idea, sized ~500-800 px wide in the free band of the frame.
- *(2026-10-26 interlude)* Build static pop-ups as Text+ clips (no Follower, no keyframes) or as a HyperFrames overlay with no tweens (just `data-start`/`data-duration` per element) rendered to ProRes 4444 on its own track. Check each with one `timeline_frame capture`.
- **Pop-up texts are MOTION GRAPHICS, never "text in a box".** The user removed every background plate/box I built. Static text that just fades in on a rounded plate is rejected. Every pop-up must *move*: kinetic typography (words/letters stagger in with scale-overshoot, slide or blur-in via a Text+ Follower), the key word punched in a second colour or size, animated underline/strike/circle drawn on, an icon or ₹/ticket/gift element that pops in beside the text, count-ups for numbers, a quick exit. Build them in Fusion inside the `GFX_xx` nested timelines (Text+ + Follower, shapes, Transform keyframes) so the text stays editable. If a look is too complex for Fusion, make it with the `hyperframes:motion-graphics` skill as a transparent ProRes 4444 overlay on its own track (and keep the text in the source so it can be re-rendered). Always check the result with a `timeline_frame capture` at 3-4 frames through the animation, not one.
- **Pop-up type (user's own setting):** Text+ font **Lucida Fax, Demibold Italic**, size ≈0.15, fill bright yellow (Text+ RGB 1 / 0.8 / 0 in DaVinci Intermediate), **black outline** (element 2, thickness 0.1), no box (element 3 off), no shadow. Hooks in CAPS ("A FREE PLOT / IN A LUCKY DRAW?", "NOTHING IS FREE" on one line). List items in sentence case. Sits at mid-frame / chest height.
- **How the motion pop-ups were built (Reel 02 recipe; only reuse for the type setup, drop the Follower animation):** each pop-up is its own nested timeline `GFX_R2_xx` holding one Text+ (tool `Template`) in the house style. Add a **Follower** (`add_modifier StyledText Follower`, which creates `Follower1`) and keyframe it: `Opacity1`/`Opacity2` 0→1 over 0-7, `CharacterSizeX/Y` 1.4→1 over 0-9 (2.5→1 for a heavy slam word like REPENT), `CharacterOffset` (0,-0.04)→(0,0) over 0-10 (Point input: pass `modifier: XYPath`). `Delay` = frames per character, chosen so the text writes in sync with the speech (≈ spoken frames ÷ characters, e.g. 2.3-2.9 for a slow couplet, 1.1-1.7 for punchy lines, 4 for one heavy word). Set the text on `Follower1.Text`, not on StyledText. **Exit:** keyframe `Template.End` (Write On End) 1→0 over the last 7 frames (it erases right to left). Template opacity is overridden by the Follower, so don't fade that way. To build a new pop-up, duplicate a finished one and change text/Size/Center/Delay/exit frames.
- **Pop-ups longer than 150 frames** (the title length): place the nested timeline twice or three times back to back, the later instances using only source frames after the reveal has finished (static). The exit keyframes must sit only in the last instance's range.
- **Multi-line builds** (list, couplet) = one nested timeline per line, each on its own track (V3/V4/V5), starting when that line is spoken.
- **Lists = one graphic.** "1. Out of their profit / 2. Higher prices for everyone" stacked in one block (item 2 builds in under item 1), not two separate cards.
- **Graphics end when their line ends.** Don't hold a pop-up past the sentence (the Way1/Way2 cards were cut from 1042 back to 957).
- **Brand colours:** the logo is yellow-gold + black; the outro is cream / gold / warm brown. Use those, not navy.
- **B-roll:** prefer literal, Indian-context shots. The user swapped "gift wrapping" → shopping bags with a SALE tag, and a generic swinging price tag → Indian ₹ notes.
- **Music:** the user replaced my calm corporate bed with a trendy pop instrumental. Pick modern, recognisable-feeling instrumentals for Reels, not soft corporate piano.

## 6. Graphics layer (each element on its own Resolve track)
- **Plot boundary / layout overlay:** a gold or brand-colour outline with a semi-transparent fill over the plots on drone footage. Use a tracked Fusion polygon where the camera moves, or overlay the master layout plan with a crossfade.
- **Location map:** a clean, desaturated map (dark or light style) with an animated pin, route line and distance tags ("Airport · 12 km · ~15 min"). Text stays in Text+ so the client can edit it.
- **Lower thirds:** project name, plot size, "Starting ₹X", presenter name, in the style of §5.
- **Feature list:** "Gated community · Wide roads · Avenue plantation" as static text, each item paired with a real photo (no icons), each item cutting on as it is spoken.
- **Logo bug (Felix, every reel):** `assets/brand/felix_logo_gold_black.png` (2000x2000 PNG, alpha) on the top video track for the whole reel up to the outro. Transform: Zoom 0.3, Pan +150, Tilt +760 (top-right), 100 % opacity.
- **Captions:** a subtitle track (SRT), 2-3 words at a time, plain TikTok "Classic" look, not animated (`instagram-reels-editing` §4a). No caption while a pop-up graphic is on screen (see `instagram-reels-editing` §4).
- **End card (Felix, every reel):** the client's own outro `assets/brand/felix_end_card.mp4` (1080x1920, 30 fps, 10 s, "Abid Razvi, Managing Director of Felix Realestate" on cream/gold). Place it on V2 from source frame 2, starting ~5 frames before the last spoken word ends, ~5.6 s long, with a whoosh on it. Don't build my own tagline/CTA cards or a closing B-roll shot. The editable source is the bin `assets/brand/Sales Updated End Card.drb` (from the user's "SALES" project).

## 7. Quality check before handover
- [ ] Prices, sizes, distances, phone numbers and project names on screen match what the client gave, letter for letter.
- [ ] Captions match the audio's meaning, and nothing sits under the Instagram UI.
- [ ] All clips (stock included) are graded to match; no foreign-looking stock.
- [ ] Audio: voice clear, music ducked, no clipping, ~-14 LUFS for social.
- [ ] Every overlay, caption and graphic is on its own named track and editable.

## 8. Resolve build recipe
1. Import footage, stock B-roll, logo, maps, layout plan, music and SFX into bins (Footage / Drone / Stock / Graphics / Audio).
2. Timeline at the target resolution, 30 fps (or match a 25/24 fps drone source; Pexels clips are often 25 fps).
3. Tracks bottom-up: V1 footage, V2 B-roll, V3 maps & plot overlays, V4 lower thirds & callouts, V5 logo bug, V6 end card (+ safe-zone guide on top for Reels, disabled). Subtitle track for captions. A1 voice / sync sound, A2 music, A3 SFX.
4. Name the tracks so the client can find things.
5. Render a preview from the Deliver page only if the user asks. Otherwise hand over the timeline.
