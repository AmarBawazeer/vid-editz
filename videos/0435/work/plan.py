"""Reel 0435 edit plan (timeline frames from the start, 30 fps). Used by review.py (stills) and build_0435.py (Resolve)."""
import importlib.util, os
HERE = os.path.dirname(os.path.abspath(__file__)); REEL = os.path.dirname(HERE)

PIECES = [0, 66, 109, 216, 379, 484, 653, 717, 762, 817, 1004, 1075, 1181, 1256, 1378, 1442]   # V1 piece boundaries
ZOOM = {379: 1.12, 1004: 1.12, 1378: 1.15}            # punch-in per piece (keyed by piece start), ZoomX/Y about the centre
ZT = {66: (1.0, 1.0), 484: (1.12, 1.0), 1075: (1.12, 1.0), 1256: (1.0, 1.0)}   # zoom-through: cut -> (z out, z in); clip = cut-5 .. cut+5
END = 1442
OUTRO_AT = 1430                                       # end card (12-frame alpha fade-in) is opaque at 1442
# cutout over the behind-words: (start, end) frames, + the zoom of the footage piece under it
CUTOUT = [(434, 478, 1.12), (1262, 1326, 1.0)]

_spec = importlib.util.spec_from_file_location("mb", os.path.join(HERE, "make_broll.py"))
_mb = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_mb)
BROLL = [dict(name=c[0], rin=c[3], rout=c[4], track=c[7], file=os.path.join(REEL, "broll", c[0] + "_v1.mov")) for c in _mb.clips]
CIRCLES = [(103, 224), (646, 837), (1168, 1237)]       # face circle while B-roll is opaque


def piece_at(f):
    for a, b in zip(PIECES, PIECES[1:]):
        if a <= f < b:
            return a
    return PIECES[-2]


def zoom_at(f):
    return ZOOM.get(piece_at(f), 1.0)
