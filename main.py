#!/usr/bin/env python3
"""One-line excuse for being late.

Craft: a named culprit (Biscuit), an exact start time (8:04), a timed
count (nine snoozes), then the landing is an already-sent text from Dave
at 8:51 quoting the consequence verbatim -- the meeting has started and
the cat has been promoted. No attitude, no posture: a fact that already
happened.
"""

import os

LINE = (
    "My cat Biscuit sat on my 8:04 alarm through nine snoozes; "
    "at 8:51 Dave texted 'we started at 8:30, she can host now.'"
)


def main() -> None:
    # 117 characters, inside the 120-character gate.
    assert len(LINE) <= 120
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
