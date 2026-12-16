"""A tiny invented holiday for today, written to /output/entry.txt.

Entry for the make.fun bounty "Name a Tiny Holiday for Today"
(u-jefflie-name-a-tiny-holiday-for-today-78da6df6), version 2.

The program writes one text to /output/entry.txt: a holiday name plus a
one-line way to celebrate it, 132 characters of plain UTF-8, no trailing
newline. It is fully deterministic: every run writes the same bytes.

Version 1 ("Borrowed Courage Day") placed 3652 of 5432 in blind round 2,
so it was replaced after a blind head-to-head gate. The winning line is
built from three tactile beats with numbers -- the mug with 2 chips, the
song always skipped at 0:40, the plant forgotten for 9 days -- and closes
on forgiveness instead of a productivity push.
"""

import os

LINE = (
    "Unfinished Business Day: drink from the mug with 2 chips, "
    "finish the song you skip at 0:40, forgive the plant you "
    "forgot for 9 days."
)

# The beats the brief is judged on: a repeatable holiday name, three
# concrete numbered rituals anyone can do today, and a warm close.
BEATS = (
    "Unfinished Business Day",
    "mug with 2 chips",
    "skip at 0:40",
    "forgot for 9 days",
)


def validate(line: str) -> None:
    """Fail loudly on anything the judge gate would reject."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line is {len(line)} chars, gate is 1-140")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-empty line")
    for beat in BEATS:
        if beat not in line:
            raise ValueError(f"line is missing its {beat!r} beat")
    # The gate counts characters, the file holds UTF-8 bytes; refuse a
    # line whose encoding would drift from what was validated.
    if len(line.encode("utf-8")) != len(line):
        raise ValueError("line must be plain ASCII so bytes match chars")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open("/output/entry.txt", "rb") as f:
        if f.read().decode("utf-8") != LINE:
            raise ValueError("written entry does not match the line")


if __name__ == "__main__":
    main()
