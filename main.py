"""The router finally tells the truth about the meeting."""

CONFESSION = "I didn't die during your meeting; I saw 47 tabs, three updates, and your cousin streaming in 4K, and I chose silence over another public breakdown."


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(CONFESSION)


main()
