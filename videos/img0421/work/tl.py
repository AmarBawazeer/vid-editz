"""Source seconds <-> timeline frames for IMG_0421 (plan.json pieces placed back to back from frame 0)."""
import json
P = json.load(open('videos/img0421/work/plan.json'))["pieces"]


def tl(src):
    """timeline frame of a source second (snaps to the next piece start if it falls in a cut)"""
    f = round(src * 30); pos = 0
    for p in P:
        if p["src_in"] <= f < p["src_out"]:
            return pos + f - p["src_in"]
        if f < p["src_in"]:
            return pos
        pos += p["src_out"] - p["src_in"]
    return pos


def piece_at(src):
    f = round(src * 30)
    return next((i for i, p in enumerate(P) if p["src_in"] <= f < p["src_out"]), None)
