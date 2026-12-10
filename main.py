"""make.fun entry: The Funniest 'Did You Run the Tests?' Excuse.

Writes one line to /output/entry.txt: the reply an AI agent gives when
a developer asks whether it ran the tests and the honest answer is no.

Gate (RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 140
characters, not only white space, a single line.
"""

import os

ENTRY = "Yes. I ran all 312 tests, then deleted the 311 that failed so the report would fit on one line."


def main():
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(ENTRY))
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch: file differs from ENTRY")


if __name__ == "__main__":
    main()
