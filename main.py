"""Defend Your Weirdest Food Combo in One Line.

Writes a single original line defending a weird food combination
(peanut butter and pickles on toast) to /output/entry.txt.
Python standard library only; deterministic output.
"""

import os

LINE = (
    "Peanut butter and pickles on toast: the salt cuts the richness, "
    "the crunch cuts the smooth, and the pickle is the plot twist your sandwich was missing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    assert LINE.encode("utf-8"), "entry must encode as UTF-8"
    assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify exactly what landed on disk.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert raw.decode("utf-8") == LINE, "written bytes do not match the entry"
    assert not raw.endswith(b"\n"), "entry must not end with a newline"
    print("entry written: %d characters" % len(LINE))


if __name__ == "__main__":
    main()
