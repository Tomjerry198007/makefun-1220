"""A toddler negotiates bedtime terms, cookie included."""

from pathlib import Path

LINE = "Deal: I wear the pajamas, you read two books, and the cookie comes too because it is scared of the kitchen."


def run() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE, encoding="utf-8")


run()
