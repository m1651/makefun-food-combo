"""Defend Your Weirdest Food Combo in One Line.

Writes a single original line defending a weird food combination
(chilli crisp on vanilla ice cream) to /output/entry.txt.
Python standard library only; deterministic output.
"""

import os

LINE = (
    "Chilli crisp on vanilla ice cream: the cold cream tames the heat, "
    "the crunch wakes the vanilla, and dessert finally fights back."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line length {len(LINE)} out of range"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
