"""One condiment packet, upgraded into burger sauce."""

import pathlib

RECIPE = "Turn one ketchup packet into burger sauce: stir in mayo, a splash of pickle juice, and black pepper; it tastes like the drive-thru secret menu."


def save_entry() -> None:
    folder = pathlib.Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    save_entry()
