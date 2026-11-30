"""The Funniest Excuse for Skipping a Meeting — make.fun entry.

Writes a single excuse line (1 to 140 characters) to /output/entry.txt.
Pure Python standard library only; no network, no third-party packages.
"""

import os


def main():
    line = (
        "I got stuck in the lift with the one other person who "
        "skipped, so we held the meeting ourselves."
    )
    # Enforce the sealed gate ourselves: one line, 1-140 characters.
    assert 1 <= len(line) <= 140, "excuse line must be 1-140 characters"
    assert "\n" not in line, "excuse line must be a single line"
    assert line.strip() == line, "excuse line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
