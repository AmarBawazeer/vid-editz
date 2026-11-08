"""One layout per reel: videos/<reel>/reel.json, read by sfx_bake.py (audio), build_reel.py (Resolve) and
preview_reel.py (ffmpeg preview), so the three never drift apart. Frames are at the reel fps, relative to the
timeline start. Paths in reel.json are relative to the reel folder; SFX/music names may also be bare file names
in assets/stock/sfx|music. See videos/_template/reel.json for every field. brand.json in the project root names the logos and end card."""
import json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
ASSETS = os.path.join(ROOT, "assets")
BRAND_FILE = os.path.join(ROOT, "brand.json")      # the client's kit: logos, end card, logo placement (references/brand-setup.md)
BRAND = json.load(open(BRAND_FILE, encoding="utf-8")) if os.path.exists(BRAND_FILE) else {}


def _brand_path(key):
    f = BRAND.get(key)
    return (f if os.path.isabs(f) else os.path.join(ROOT, f)) if f else None


LOGOS = {"black": _brand_path("logo_for_light_footage"), "white": _brand_path("logo_for_dark_footage")}
OUTRO = _brand_path("end_card")
SAFE_ZONE = os.path.join(ASSETS, "reels_safe_zone_1080x1920.png")
# logo bug at x 680-1030, y 50-270: 528 px wide at (594, -78) in a 1080x1920 frame; in Resolve, for a square 2000x2000 PNG:
LOGO_FFMPEG = tuple(BRAND.get("logo_ffmpeg", (528, 594, -78)))
LOGO_RESOLVE = BRAND.get("logo_resolve", {"ZoomX": 0.275, "ZoomY": 0.275, "Pan": 179, "Tilt": 774})


class Reel:
    def __init__(self, path):
        self.file = os.path.abspath(path if path.endswith(".json") else os.path.join(path, "reel.json"))
        self.dir = os.path.dirname(self.file)
        self.cfg = json.load(open(self.file, encoding="utf-8"))
        c = self.cfg
        self.fps = c.get("fps", 30)
        self.end = c["reel_end"]                       # footage end = where the end card starts
        self.outro = c.get("outro")                    # {"src": 2, "frames": 168} or null (no end card); optional "file":
        # a reel-relative replacement for the brand end card, e.g. an alpha .mov that fades in over the footage
        self.total = self.end + (self.outro["frames"] if self.outro else 0)
        self.audio_dir = self.path(c.get("audio_dir", "sfx"))
        self.plan_file = os.path.join(self.audio_dir, "plan.json")

    def __getitem__(self, k):
        return self.cfg[k]

    def get(self, k, default=None):
        return self.cfg.get(k, default)

    def path(self, p, stock=None):
        """Reel-relative path; with stock="sfx"/"music", a bare name falls back to assets/stock/<stock>/."""
        if os.path.isabs(p):
            return p
        here = os.path.join(self.dir, p)
        if stock and not os.path.exists(here):
            return os.path.join(ASSETS, "stock", stock, p)
        return os.path.abspath(here)

    def outro_file(self):
        """(path, has_alpha) of the end card clip."""
        f = self.outro.get("file") if self.outro else None
        return (self.path(f), True) if f else (OUTRO, False)

    def logo(self):
        v = self.get("logo", "black")
        return LOGOS[v] if v in LOGOS else (self.path(v) if v else None)

    def plan(self):
        return json.load(open(self.plan_file)) if os.path.exists(self.plan_file) else []
