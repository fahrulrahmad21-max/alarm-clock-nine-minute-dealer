"""One-line review of an alarm clock, under 140 characters."""

RATING = "Five stars:"
SHRIEK = "it shrieks like a smoke alarm with abandonment issues,"
DEAL = "then sells me nine more minutes of sleep like a tiny dealer."

LINE = f"{RATING} {SHRIEK} {DEAL}"


def main() -> None:
    assert len(LINE) < 140, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
