"""Make the AI Judge Laugh — one-line office joke.

Writes the entry to /output/entry.txt with no trailing newline.
Gate: UTF-8, 1-200 characters, one line, about office life.

The joke: a true office observation (the printer only ever jams when the
document is urgent) with a surprising turn (it must be reading my email).
Tight, original, reads aloud in one breath — no pun, no stock setup.
"""

import os

ENTRY = "The office printer only jams on urgent documents \u2014 I\u2019m convinced it reads my email."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check the kit gate before writing: 1-200 chars, one line, real text.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: write the exact text, nothing more.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
