"""English captions for IMG_0421 (Hyderabadi Urdu -> English). Phrases in SOURCE seconds; split into 2-3 word cues,
timed by length inside each phrase, mapped through plan.json pieces to timeline seconds. Writes IMG_0421_EN.srt."""
import json, re

PH = [
    (2.50, 4.86, "Let's learn from Abdullah about government subsidies:"),
    (4.86, 7.98, "what's the benefit in farming?"),
    (8.00, 9.10, "How does it work?"),
    (9.20, 12.40, "The government gives seasonal subsidies."),
    (12.60, 17.40, "Ask at your local mandal office and you'll find out."),
    (17.54, 21.00, "When I needed drip irrigation, our mandal gave it on time."),
    (21.00, 24.90, "I think they're still giving it."),
    (24.95, 30.40, "Anyone who wants it can ask their mandal what subsidies there are."),
    (30.54, 32.80, "You pay only a small share."),
    (32.88, 36.60, "On drip you get an 80% subsidy and pay 20%."),
    (36.68, 39.60, "Every item has its own subsidy."),
    (39.78, 45.50, "Does the government tell you which crop to grow?"),
    (45.62, 51.60, "Major crops like cotton and rice must be registered with the government,"),
    (51.66, 55.20, "how many acres you're planting."),
    (56.10, 61.40, "And these mango trees, do you sell here"),
    (61.40, 62.80, "or export?"),
    (62.90, 65.86, "For now, buyers come locally,"),
    (66.76, 69.60, "from friends and family."),
    (69.70, 72.42, "God willing, we plan to export after a year."),
    (72.42, 73.92, "We're preparing for it now."),
    (74.70, 79.86, "Many people may know all this, but where I come from,"),
    (79.86, 83.66, "people around me have no awareness of it."),
    (84.34, 88.70, "I know many people who own land."),
    (89.32, 92.42, "They keep it just as land:"),
    (92.42, 95.64, "hold it ten years, then sell for a good return."),
    (96.72, 99.12, "It shouldn't be like that."),
    (99.92, 103.42, "Land's job is to give you money, and it always does."),
    (103.96, 106.40, "But if you build something good on it..."),
    (106.40, 109.08, "Look, this is such a big facility."),
    (109.08, 112.64, "What percent of the land is utilised?"),
    (112.84, 115.00, "About 25 percent is utilised,"),
    (115.00, 118.90, "out of this 15-acre farm."),
    (120.00, 124.76, "I do a lot of inter-crop farming."),
    (124.76, 129.20, "Mango is seasonal, once a year."),
    (129.30, 132.22, "In between, we keep under-cropping"),
    (132.22, 134.40, "in the space between the trees."),
    (136.16, 138.52, "We've been walking around here for two hours."),
    (139.04, 141.76, "I'm curious, so I asked a lot of questions."),
    (142.52, 146.00, "Abdullah must think these are childish questions, but"),
    (146.06, 149.14, "I don't know anything about farming, but I love to do it."),
    (149.96, 152.20, "It's fun being with Abdullah."),
    (152.20, 153.10, "Next time, I'll come here again."),
    (153.10, 153.92, "Inshallah, inshallah."),
]


def chunks(text):
    w = text.split()
    out, i = [], 0
    while i < len(w):
        n = 3 if len(w) - i not in (4,) else 2          # 2-3 words; never leave a single word dangling
        if len(w) - i <= 3:
            n = len(w) - i
        part = w[i:i + n]
        if len(part) == 3 and len(" ".join(part)) > 20:
            part = part[:2]
        out.append(" ".join(part)); i += len(part)
    return out


def build(plan_path, out_srt):
    P = json.load(open(plan_path))["pieces"]
    fps = 30
    def tl(src):                                        # source sec -> timeline sec (None inside a cut)
        pos = 0
        for p in P:
            a, b = p["src_in"] / fps, p["src_out"] / fps
            if a <= src <= b:
                return pos + src - a
            if src < a:
                return pos                              # inside a cut: snap to the next piece start
            pos += b - a
        return pos
    cues = []
    for s, e, text in PH:
        cs = chunks(text)
        L = [len(c) + 4 for c in cs]; T = sum(L); t = s
        for c, l in zip(cs, L):
            d = (e - s) * l / T
            a, b = tl(t), tl(t + d)
            if b - a > 0.12:
                cues.append([a, b, c])
            t += d
    i = 0
    while i < len(cues):                                # no cue under 0.4 s: merge it into a neighbour (max 4 words)
        a, b, c = cues[i]
        if b - a < 0.4 and len(cues) > 1:
            j = i - 1 if i > 0 and (i == len(cues) - 1 or cues[i][0] - cues[i - 1][1] < 0.05) else i + 1
            if j < len(cues) and len((cues[j][2] + " " + c).split()) <= 4:
                lo, hi = min(i, j), max(i, j)
                cues[lo] = [cues[lo][0], cues[hi][1], cues[lo][2] + " " + cues[hi][2]]
                del cues[hi]; i = max(lo - 1, 0); continue
        i += 1
    for i in range(len(cues) - 1):                      # close tiny gaps so captions don't flicker
        if 0 < cues[i + 1][0] - cues[i][1] < 0.35:
            cues[i][1] = cues[i + 1][0]
    f = lambda x: f"{int(x // 3600):02}:{int(x % 3600 // 60):02}:{int(x % 60):02},{int(round(x % 1 * 1000)) % 1000:03}"
    with open(out_srt, "w", encoding="utf-8") as o:
        for i, (a, b, c) in enumerate(cues, 1):
            o.write(f"{i}\n{f(a)} --> {f(b)}\n{c}\n\n")
    return cues


if __name__ == "__main__":
    W = "videos/img0421/work/"
    c = build(W + "plan.json", W + "IMG_0421_EN.srt")
    print(len(c), "cues;", c[:6])
