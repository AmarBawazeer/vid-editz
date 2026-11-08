# Reel 16 captions: English, 2-3 words, only where no pop-up is on screen (pop-ups: 0-2.90, 3.10-5.50, 7.60-10.85, 20.98-24.76,
# 27.45-28.65, 30.90-37.37, 37.40-38.85, 38.90-41.90, 47.10-49.35, 54.00-56.05, 56.05-58.58, 59.75-62.93)
C = [
 (5.52, 6.42, "Nor is there"), (6.42, 7.58, "any place"),
 (10.94, 11.70, "Whatever we see"), (11.70, 12.54, "at home"), (12.54, 13.10, "is all"), (13.10, 14.18, "we learn"),
 (14.21, 15.58, "So we stumble"), (15.58, 16.88, "through life"),
 (16.90, 18.20, "Then our kids"), (18.20, 18.86, "go through"), (18.86, 19.34, "the same routine"),
 (19.38, 19.95, "Home has to"), (19.95, 20.96, "teach us"),
 (24.80, 25.96, "Think critically?"), (25.96, 26.58, "Everyone laughs"), (26.58, 27.43, "or mocks you"),
 (28.70, 29.30, "For years"), (29.30, 29.90, "“School, school!”"), (29.90, 30.88, "we keep saying"),
 (41.96, 42.48, "And once"), (42.48, 43.65, "the kid settles"), (43.67, 44.88, "it's to tell"), (44.88, 46.00, "other people:"),
 (46.00, 46.62, "“My kid"), (46.62, 47.08, "is settled”"),
 (49.42, 50.14, "They're told"), (50.14, 50.72, "about kids"), (50.72, 52.44, "with good jobs"),
 (52.48, 53.67, "and demotivated"), (53.67, 53.98, "by parents"),
 (58.59, 59.73, "But this trap"),
]
def ts(t):
    ms = round(t * 1000); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"
with open("school_EN.srt", "w", encoding="utf-8") as f:
    for i, (a, b, t) in enumerate(C, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n\n")
print(len(C), "captions")
