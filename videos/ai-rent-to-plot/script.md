# AI reel: "Kiraye se apni zameen tak" (From rent to your own land)

**Type:** ad reel for Felicity (an ad, so it gets the DM + Call line).
**Format:** 9:16, 1080x1920, about 26 s plus the Felix outro.
**Audience:** anyone renting who wants land of their own, locals and NRIs alike. No city or country is named, except Hyderabad, where the plots are.
**Trend used:** an AI-made cinematic "one journey" reel: a POV/FPV camera flies out of a rented flat's window, through the clouds, and lands on a plot in Hyderabad, then a time-lapse builds a home on it. No presenter on camera except Abid's real voice on the tagline.

**Where it comes from in our reels:**
- IMG_0332: the Felicity facts (Edulapally, Shadnagar, behind Symbiosis College, 150 gaj, ₹18 lakh inside / ₹19.5 lakh corner, Dec 31 deadline) and the tagline.
- IMG_0357: "prices are already so high, save every rupee you can, because it helps your family."
- IMG_0359: "do something, and something happens."

## Beat sheet

| # | Time | What we see (AI clip) | On-screen text (Lumen motion graphics, editable) | Sound |
|---|---|---|---|---|
| 1 | 0.0-4.5 | Night, a small rented flat high up in a big city. A man (late 30s, white shirt) stands at the window, then looks down at a phone photo of open red-soil land. Slow push-in over his shoulder. | **10 YEARS OF RENT.** / **STILL NOTHING OF YOUR OWN?** | city hum, soft riser starts |
| 2 | 4.5-9.0 | FPV: the camera flies forward *through the window*, over the night city, dives into clouds, and comes out at golden sunrise over the Deccan plateau (granite boulders, palms, red soil). | **TIME TO OWN YOUR LAND** | whoosh into the clouds, music drops in |
| 3 | 9.0-14.0 | FPV low and fast over a new plotted layout: fresh road, street lights, white boundary stones, young saplings. It slows and stops over one empty plot. | **FELICITY** · Edulapally, Shadnagar / *Behind Symbiosis College* (map pin pops in) | wind rush, soft pop on the pin |
| 4 | 14.0-20.0 | Locked-off time-lapse on that plot: from empty red soil to a modern two-storey Indian home with a gate, sun and clouds racing. | **150 GAJ PLOTS** / **FROM ₹18 LAKH** (count-up) · *Corner ₹19.5 lakh* · then *Your plot today. Your home tomorrow.* | ticking build-up |
| 5 | 20.0-26.0 | Dusk, the finished home, warm lights on. The same man walks through the gate with his elderly father; they stop on the porch, he looks around, content. Slow dolly out. | **RATES GO UP AFTER DEC 31** → **AAJAIYE LELIJIYE** (gold, bigger) | Abid's real voice: "AAJAIYE LELIJIYE" (from IMG_0332) |
| 6 | 26.0-end | Felix outro from `assets/brand`. | DM FOR MORE DETAILS · Call: +91 76759 55576 | music tail |

Small line on the last AI shot: *"AI visuals, for representation only."* The house and layout aren't the real Felicity site, so buyers aren't misled.

House kit carried over: Felix logo bug the whole time, the user's grade on every AI clip, music (trendy pop instrumental, not corporate piano), SFX matched to the motion, cover and post caption. No women in any shot. No AI-rendered text: prices and names stay editable in Lumen.

## Generation plan (Higgsfield)

1. **Character still** (GPT Image 2.5, 9:16): one reference portrait of the man, used in shots 1 and 5 so he looks the same.
2. **Five clips** (Seedance 2.5, 9:16): a cheap draft of each shot first, then 1080p only for the approved ones (`--draft_job_id`). Separate files, so each one can be redone or trimmed alone. Shots 1 and 5 use the portrait as a reference image.
3. Edit in Lumen: separate clips on V1, motion text, logo, outro, music, SFX, Abid's tagline audio. Then export the cover, the caption and an H.264 MP4.

### Prompts

**Character still:** Photorealistic portrait of an Indian man from Hyderabad, about 38, warm brown skin, short neat black beard, short black hair, crisp white linen shirt, calm, confident, kind expression, soft window light, plain warm-grey background, 85mm lens, natural skin texture, 9:16. No text.

**Shot 1:** Night interior of a small, plain rented apartment on a high floor in a big generic city. The man from the reference image stands at the window; outside are anonymous towers with lit windows and traffic far below, no recognisable landmarks. He looks out, then down at his phone; the screen shows a photo of open red-soil land under a blue sky, and its glow lights his face. Camera: slow push-in from behind his shoulder. Moody, cinematic, shallow depth of field, cool blue night with a warm phone glow. Only this one man in the scene. No text, no logos.

**Shot 2:** One continuous FPV drone shot. The camera starts inside a dark apartment, flies forward through an open window, out over a dense night city of anonymous towers and glowing streets (no recognisable landmarks), rises and dives into thick clouds, then bursts out at golden sunrise over the Deccan plateau near Hyderabad, India: rolling land with giant granite boulders, palm and neem trees, red soil, morning mist. Fast but smooth, cinematic, high dynamic range. No people, no text.

**Shot 3:** FPV drone flying low and fast over a newly developed plotted layout on the outskirts of Hyderabad, India, in the morning: a fresh black asphalt road, rows of street lights, small white boundary stones marking open red-soil plots, young saplings along the road, granite boulders and palms on the horizon. The drone slows down and stops, hovering above one empty plot. Warm sunlight, realistic, cinematic. No people, no vehicles, no text, no signboards.

**Shot 4:** Locked-off time-lapse, eye-level wide shot of one empty red-soil plot in a new Hyderabad layout. Over the clip, a modern two-storey Indian house builds up: foundation, columns, brick walls, then a finished white-and-wood facade with a balcony, warm lights and a black metal gate. The sun sweeps across the sky, shadows race, clouds stream. Realistic architecture, smooth time-lapse, cinematic. No people, no text.

**Shot 5:** Dusk in front of the finished modern two-storey Indian house with warm lights glowing. The man from the reference image, in a white shirt, opens the black metal gate and walks in with his elderly father, a grey-bearded man in a kurta. They stop on the porch; the man looks up at the house and smiles, and his father puts a hand on his shoulder. Camera: slow dolly back. Golden-blue dusk, warm and emotional, cinematic, realistic. Only these two men. No text.
