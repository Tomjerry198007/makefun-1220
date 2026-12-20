"""A text message from the dog, shoe held hostage."""

from pathlib import Path as P

MESSAGE = "human. the vacuum is back. i have hidden your left shoe as a hostage until treats are negotiated. good boy, me."


def deliver() -> None:
    target = P("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    deliver()
