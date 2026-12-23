#!/usr/bin/env python3
"""Write the one-line entry to entry.txt in the output directory.

The line is 106 characters, inside the 140-character limit. Output is
deterministic and uses no network.
"""

import os

LINE = (
    "After 47,318 unlocks, I die at 3%: tell my charger I held "
    "the flashlight through your 2 a.m. toilet trips."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
