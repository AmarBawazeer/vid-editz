// Per-reel content for the pop kit (index.html never needs editing for a normal reel).
// Times: seconds from the reel start (= the Resolve timeline start). Positions: px in the 1080x1920 frame.
// Keep pop-ups out of the logo bug (x 680-1030, y 50-270), the Reels UI (below y ~1600, right edge x > 960)
// and the iPhone side crop (wide text inside x 70-1010).
// The example entries below show every option: replace them. Also set data-duration on #root in index.html to match `duration`.
window.REEL = {
  duration: 12.0,                       // = reel_end / 30: speech ends here (the end card fades in over the silence after it)
  motion: "fade",                       // the whole line fades in (0.15 s), holds perfectly still, fades out (0.2 s)

  // ---- kinetic lines (layer "front", track "Pop-ups", ABOVE the cutout) ----
  // text: *word* = gold accent (accent: "red" makes the accent red, for alarming lines). style:
  //   rise      one line
  //   stack     "SMALL LABEL | Big line": tracked label between two hairlines, big line under it
  //   underline a gold hairline draws under the accent word(s)
  //   label     only the small tracked label (a context tag)
  //   count     a number counts up: {to, from, prefix, suffix, label} (prices, sizes, distances)
  // y = top of the block (default 1320 = lower band on a desk shot; 380 = top band over full-screen B-roll), size px (default 84)
  lines: [
    { t: 0.15, end: 2.85, style: "stack", text: "The small label | The big *idea*", y: 380, size: 84 },
    { t: 3.00, end: 5.80, style: "rise", text: "One short *line*", y: 1340, size: 76 },
    { t: 6.00, end: 8.85, style: "stack", text: "A warning | This is *dangerous*", y: 1320, size: 88, accent: "red" },
  ],

  // ---- giant words BEHIND the presenter (layer "behind", track "Behind", UNDER the cutout) ----
  // 1-3 per reel, on the hero words. No y: the word sits on the head from face.js (the head covers its lower part).
  // color: "gold" (bright gradient + warm glow + dark scrim so the wall never washes it out) | "red" (lands fast and hard)
  behind: [
    { t: 3.00, end: 5.80, text: "IDEA", size: 300, color: "gold" },
    { t: 6.00, end: 8.85, text: "DANGER", size: 210, color: "red" },
  ],

  // ---- face circle (layer "circle", track "Face circle"): the speaker in a gold ring over full-screen B-roll ----
  // x, y = circle centre, d = diameter, zoom = face radius / d. d 560, zoom 0.26 = head + shoulders
  // (zoom 0.5 = only the face, which looks cut out). Face position per frame comes from face.js (scripts/face_track.py).
  // name/role only on the first circle. No circle over B-roll whose subject is a person's face or body.
  circles: [
    { t: 0.00, end: 2.90, x: 300, y: 850, d: 560, zoom: 0.26, name: "Speaker Name", role: "Their Title" },
  ],

  // ---- stock photo cutouts on the front layer (real stock photos, never AI images) ----
  // x, y = centre, w = width px, rot = degrees, glow "gold" | "red". They fade + settle in over 0.5 s, then hold still.
  stickers: [
    // { t: 14.50, end: 15.95, src: "assets/stock/car_key.png", x: 290, y: 1530, w: 150, rot: -12, glow: "gold" },
  ],

  footage: "assets/footage.mp4",        // footage, timeline-aligned from 0 (H.264 copy of work/graded.mov)
};
