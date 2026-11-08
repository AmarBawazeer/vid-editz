"""Step 5 (user: "the motion graphics aren't the most visible"): bigger, heavier type with the captions' black outline,
gold on the key words, stronger entrances. Same clips, same timing; only style, size, position and animation change."""
import json, sys
sys.path.insert(0, 'scripts')
from lumen_call import call, rpc

rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
assert json.loads(txt(call("get_project", {})))["timeline"]["name"] == "Felix Reel IMG_0421"

WHITE, GOLD = "#FFFFFF", "#FFC845"
OL = {"color": "#000000", "width": 0.11}
serif = lambda size, color=WHITE, italic=False, w=700: {"font": "fraunces", "size": size, "weight": w, "color": color, "italic": italic,
                                                        "letterSpacing": -0.015, "shadow": 1, "outline": OL, "background": "transparent"}
label = lambda size, color=WHITE: {"font": "sans", "size": size, "weight": 800, "color": color, "italic": False, "uppercase": True,
                                   "letterSpacing": 0.14, "shadow": 1, "outline": {"color": "#000000", "width": 0.16}, "background": "transparent"}
tr = lambda y, x=0: {"x": x, "y": y, "scale": 1, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0}
anim = lambda a, ad, b="fade", bd=8: {"in": {"preset": a, "duration": ad}, "out": {"preset": b, "duration": bd}}

U = [  # opening title: three lines stacked under the logo, over the dark canopy (screen y = 960 + y)
    ("g_t_label", {"text": label(34, GOLD), "transform": tr(264 - 960), "animation": anim("wipe", 12)}),
    ("g_t_hero", {"text": dict(serif(104), content="Government\nsubsidies", lineHeight=0.95),
                  "transform": tr(406 - 960), "animation": anim("rise", 14)}),
    ("g_t_ital", {"text": serif(96, GOLD, italic=True), "transform": tr(569 - 960), "animation": anim("rise", 14)}),
    # 80 % on the split seam
    ("g_80_hero", {"text": serif(230, GOLD, w=800), "transform": tr(-14), "animation": anim("zoom", 12)}),
    ("g_80_label", {"text": label(36), "transform": tr(118), "animation": anim("wipe", 12)}),
    ("g_80_sub", {"text": serif(66, italic=True), "transform": tr(186), "animation": anim("rise", 12)}),
    # name tag in Abdullah's panel
    ("g_n_name", {"text": serif(86), "transform": tr(1490 - 960, 190), "animation": anim("rise", 12)}),
    ("g_n_role", {"text": label(32, GOLD), "transform": tr(1568 - 960, 190), "animation": anim("wipe", 12)}),
]
r = json.loads(txt(call("batch_edit", {"commands": [{"command": "clip_update", "input": {"ids": [i], "patch": p}} for i, p in U],
                                       "label": "graphics: bigger, outlined, gold accents"})))
print({k: r[k] for k in r if k != "results"}, [x for x in r.get("results", []) if not x.get("ok")][:3])
