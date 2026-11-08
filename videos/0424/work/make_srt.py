C = [
 (0.00, 2.20, "I love farming too,"),
 (2.20, 4.60, "but a short walk in this sun"),
 (5.10, 5.80, "and that's it."),
 (6.85, 9.10, "Look, I told you about the cultivation."),
 (9.15, 11.20, "The rice was harvested,"),
 (11.30, 14.70, "then brought here and spread out to dry."),
 (15.35, 16.40, "Once it's dry,"),
 (16.90, 19.00, "it goes to the mill."),
 (19.05, 21.55, "There the rice is separated from the husk"),
 (21.55, 22.70, "and stored."),
 (23.30, 26.10, "And you can't cook it right away."),
 (26.10, 28.10, "For 6 months it doesn't cook right."),
 (28.15, 29.40, "After 6 months, it's proper rice."),
 (29.60, 32.75, "That's the storage time."),
 (32.85, 34.30, "A farmer has so much work,"),
 (34.85, 36.40, "so much waiting."),
 (37.55, 38.85, "We don't even know this."),
 (38.90, 40.70, "Only those who farm know."),
]
def ts(t):
    ms = round(t * 1000); return f"{ms//3600000:02}:{ms//60000%60:02}:{ms//1000%60:02},{ms%1000:03}"
with open("0424_EN.srt", "w", encoding="utf-8") as f:
    for i, (a, b, t) in enumerate(C, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{t}\n\n")
