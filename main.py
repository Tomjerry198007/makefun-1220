"""Birthday excuse, delivered as a single line for the judge."""

import os

TEXT = "I didn't forget your birthday; I remembered it at 3 a.m. three days early and trusted Future Me, who has never once been trustworthy."


def emit() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    emit()
