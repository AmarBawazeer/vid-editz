"""Reel 0569: source seconds -> record frame of the zero-pause cut (work/plan.json), and the word list in record frames."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
PLAN = json.load(open(os.path.join(HERE, "plan.json"))); P = PLAN["pieces"]
def rec(t):
    f = t * 30
    for q in P:
        if f < q["src_out"]: return round(q["rec"] + max(0, f - q["src_in"]))
    return PLAN["end"]
def words():
    d = json.load(open(os.path.join(HERE, "words_raw.json"), encoding="utf-8")); r = json.load(open(os.path.join(HERE, "ranges.json"), encoding="utf-8"))
    d = d if isinstance(d, list) else d["words"]
    w = [x for x in d if "start" in x and (x["start"] < 19.5 or 31 <= x["start"] < 43.5 or x["start"] > 54.5)]
    for k in r: w += [x for x in (r[k] if isinstance(r[k], list) else r[k]["words"]) if "start" in x]
    w.sort(key=lambda x: x["start"])
    return [(rec(x["start"]), rec(x["end"]), x["word"]) for x in w]
if __name__ == "__main__":
    print(" ".join(f"{a}:{w}" for a, b, w in words()))
