// Reel 0435: the kit renders ONLY the face circle here (pop-ups, behind words and captions live in gfx/).
// Circle windows = where a B-roll is fully opaque (work/plan.py CIRCLES). Seconds from the reel start.
window.REEL = {
  duration: 48.067,
  motion: "fade",
  lines: [],
  behind: [],
  circles: [
    { t: 3.45, end: 7.45, x: 220, y: 1060, d: 360, zoom: 0.30, name: "Abid Razvi", role: "Managing Director" },
    { t: 21.55, end: 27.88, x: 220, y: 1060, d: 360, zoom: 0.30 },
    { t: 38.95, end: 41.20, x: 220, y: 1060, d: 360, zoom: 0.30 },
  ],
  stickers: [],
  footage: "assets/footage.mp4",
};
