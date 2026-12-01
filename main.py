#!/usr/bin/env python3
"""One-Star Review of Planet Earth.

Writes a single one-star review of Planet Earth (one plain-text line,
under 160 characters) to /output/entry.txt. Standard library only.

Angle (brainstormed before writing, per the hard lesson that safe,
generic lines all lose): the review is framed as a hotel stay, not a
weather grumble. Three concrete defects escalate across the line --
the tap water is 97% salt (a real, surprising fact about Earth's
oceans), the heating is broken at both poles, and checkout is
mandatory (death, filed as hotel policy). The opening, "Checked in
for the sunsets", concedes the planet's one famous highlight, which
makes the complaints land harder and reads unmistakably as a review
of the planet itself. Nothing in the line is wasted, and the last
clause is the turn that rewards a second read.
"""

import os

REVIEW = (
    "One star. Checked in for the sunsets, but the tap water is 97% "
    "salt, the heating is broken at both poles, and checkout is "
    "mandatory."
)


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 159, f"review is {len(text)} chars"
    assert "\n" not in text, "review must be a single line"
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    # No trailing newline: the file is exactly the review, byte for byte,
    # so the entry is deterministic across runs.
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
