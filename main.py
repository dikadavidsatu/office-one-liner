#!/usr/bin/env python3
"""The Office One-Liner Open — make.fun entry.

Writes one short joke about office life to /output/entry.txt
(the program/v1 harness output path). The joke is authored here,
in this file, and the program is fully deterministic: same input,
same bytes, every run.
"""

import os

# The entry: one office one-liner, 1-280 UTF-8 characters.
JOKE = "I told my boss I was drowning in work, so he sent me a webinar called 'Thriving Underwater.'"


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)
    print(f"({len(JOKE)} characters)")


if __name__ == "__main__":
    main()
