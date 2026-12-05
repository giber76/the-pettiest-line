#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line -- the pettiest thing a piece of software has ever done
to a person -- to /output/entry.txt, as the bounty requires.

The line: a form that formats your phone number with spaces, then rejects
it for having spaces. The program creates the problem, then blames you
for it. That is the pettiest betrayal: small, concrete, and entirely
self-inflicted by the software.
"""

import os

ENTRY = "The form rejected my phone number for the spaces it had added itself."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    line = ENTRY.strip()
    assert 1 <= len(line) <= 140, f"entry must be 1-140 chars, got {len(line)}"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line == ENTRY, "entry must be a single line with no extra whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
