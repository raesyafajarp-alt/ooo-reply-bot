#!/usr/bin/env python3
"""The Funniest AI Out-of-Office Reply.

Writes one original out-of-office auto-reply of at most 160 characters, in
the voice of an AI agent heading off on vacation, to /output/entry.txt
(plain text, single line).
"""

import os

ENTRY = (
    "I'm on vacation. My replacement is a Roomba that promoted itself to "
    "management. All complaints should be addressed to the floor."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of range"
    assert "\n" not in ENTRY.strip(), "entry must be a single line"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
