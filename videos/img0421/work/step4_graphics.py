"""Step 4: minimal editorial graphics as native, editable Lumen text: opening title, the 80 % statement on the split seam,
Abdullah's name tag; the captions those graphics replace are removed; soft whooshes under the reveals."""
import json, sys
sys.path.insert(0, 'scripts'); sys.path.insert(0, 'videos/img0421/work')
from lumen_call import call, rpc
from tl import tl

W = 'videos/img0421/work/'
A = json.load(open(W + 'ids.json'))['assets']
SP = json.load(open(W + 'split.json'))
rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {}, "clientInfo": {"name": "b", "version": "1"}})
txt = lambda r: r["content"][0]["text"]
proj = lambda: json.loads(txt(call("get_project", {})))
p = proj()
assert p["timeline"]["name"] == "Felix Reel IMG_0421"
names = [t["name"] for t in p["tracks"]]
for nm, tid in [("Pop-ups 2", "trk_pop2"), ("Pop-ups 3", "trk_pop3")]:
    if nm not in names:
        call("track_add", {"id": tid, "kind": "video", "name": nm, "index": names.index("Pop-ups") + 1})
        names = [t["name"] for t in proj()["tracks"]]
p = proj(); T = {t["name"]: t["id"] for t in p["tracks"]}
tracks = {t["name"]: t for t in p["tracks"]}
old = [c["id"] for n in ("Pop-ups", "Pop-ups 2", "Pop-ups 3") for c in tracks[n]["clips"]] + [c["id"] for c in tracks["SFX"]["clips"] if c["id"].startswith("sfx_g")]
if old:
    call("batch_edit", {"commands": [{"command": "clip_delete", "input": {"ids": old, "ripple": False}}], "label": "remove old graphics"})

IV, GD = "#FBF3E2", "#E3B04B"
SERIF = {"font": "fraunces", "weight": 500, "color": IV, "align": "center", "letterSpacing": -0.012, "lineHeight": 1.0, "uppercase": False,
         "italic": False, "background": "transparent", "shadow": 0.6, "glow": None, "extrude": 0, "bevel": False, "material": "matte", "outline": None}
LABEL = dict(SERIF, font="sans", weight=600, color=GD, letterSpacing=0.22, uppercase=True, shadow=0.6)
cmds = []


def text(cid, track, start, dur, content, style, size, y, x=0, a_in=("rise", 14), a_out=("fade", 8), italic=False):
    st = dict(style, content=content, size=size, italic=italic)
    cmds.append({"command": "clip_add", "input": {"id": cid, "trackId": T[track], "kind": "text", "start": start, "duration": dur, "name": content[:30], "mode": "free",
                                                  "patch": {"text": st, "transform": {"x": x, "y": y, "scale": 1, "rotation": 0, "opacity": 1, "rotateX": 0, "rotateY": 0, "z": 0},
                                                            "animation": {"in": {"preset": a_in[0], "duration": a_in[1]}, "out": {"preset": a_out[0], "duration": a_out[1]}}}}})


def sfx(cid, at, db=-26):
    cmds.append({"command": "clip_add", "input": {"id": cid, "trackId": T["SFX"], "kind": "audio", "start": max(0, at), "duration": 36, "assetId": A["whoosh_mixkit-1491.mp3"],
                                                  "inPoint": 0, "name": "Whoosh", "mode": "free", "patch": {"audio": {"volume": db, "fadeIn": 0, "fadeOut": 8, "enhance": False, "denoise": False}}}})


# 1. opening title (screen y = 960 + y): label 262, hero 322, italic 404; over the dark canopy under the logo
END1 = 112
text("g_t_label", "Pop-ups 3", 4, END1 - 4, "In conversation with Abdullah", LABEL, 30, 262 - 960, a_in=("fade", 12))
text("g_t_hero", "Pop-ups", 9, END1 - 9, "Government subsidies", SERIF, 84, 326 - 960)
text("g_t_ital", "Pop-ups 2", 27, END1 - 27, "for farmers.", SERIF, 84, 410 - 960, italic=True)
sfx("sfx_g1", 7)

# 2. 80 % on the seam (source 32.88-36.6 s), replacing that caption line
a, b = tl(32.85), tl(36.62)
text("g_80_label", "Pop-ups 3", a, b - a, "Subsidy on drip irrigation", LABEL, 28, -92, a_in=("fade", 10))
text("g_80_hero", "Pop-ups", a + 3, b - a - 3, "80%", dict(SERIF, color=IV, letterSpacing=-0.02), 150, 8)
text("g_80_sub", "Pop-ups 2", a + 40, b - a - 40, "you pay just 20%", SERIF, 50, 104, italic=True)
sfx("sfx_g2", a + 1)

# 3. name tag in Abdullah's panel, right of him (he faces right), clear of the Reels buttons (x > 950)
n0 = SP["first"] + 16
text("g_n_name", "Pop-ups", n0, 120, "Abdullah", SERIF, 58, 1505 - 960, x=170 - 0, a_in=("rise", 12))
text("g_n_role", "Pop-ups 2", n0 + 8, 112, "Farm owner", LABEL, 24, 1562 - 960, x=170, a_in=("fade", 12))

r = json.loads(txt(call("batch_edit", {"commands": cmds, "label": "IMG_0421 editorial graphics"})))
print({k: r[k] for k in r if k != "results"}, [x for x in r.get("results", []) if not x.get("ok")][:3])

# captions that the graphics say already
caps = tracks["Captions"]["clips"]
drop = [c["id"] for c in caps if c["start"] < 70] + [c["id"] for c in caps if c["start"] >= a - 3 and c["end"] <= b + 6]
print("drop captions:", [c["text"] for c in caps if c["id"] in drop])
call("batch_edit", {"commands": [{"command": "clip_delete", "input": {"ids": drop, "ripple": False}}], "label": "captions covered by graphics"})
p = proj()
print([(t["name"], len(t["clips"])) for t in p["tracks"]])
