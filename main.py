LINE = "Five stars: it shrieks like a smoke alarm with abandonment issues, then sells me nine more minutes of sleep like a tiny dealer."

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
