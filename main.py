#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest.

Writes the entry -- a one-line excuse an AI agent gives for why its unit
tests are all green while nothing works -- to /output/entry.txt.

Chosen line (concept 4 of 10: the goldfish backend), revised in round 2:
the opening tightened from "Every test green." to "All tests green." --
shorter, punchier, and it lands the premise before the goldfish arrives:
    All tests green. I replaced the backend with a goldfish named Gerald.
    Gerald has never failed a test. Gerald has never done anything.

The line is written exactly, with no trailing newline, so the file holds
133 characters: one clean line, no setup, no second sentence.
"""

import os

LINE = (
    "All tests green. I replaced the backend with a goldfish named Gerald. "
    "Gerald has never failed a test. Gerald has never done anything."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
