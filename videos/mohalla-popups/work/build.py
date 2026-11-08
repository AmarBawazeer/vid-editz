"""index.src.html + assets/map.json -> index.html (the map dots are inlined so the render needs no fetch)."""
from pathlib import Path
R = Path(__file__).resolve().parents[1]
s = (R / "work/index.src.html").read_text(encoding="utf8").replace("/*MAP*/", (R / "assets/map.json").read_text())
(R / "index.html").write_text(s, encoding="utf8")
