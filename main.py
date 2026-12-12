#!/usr/bin/env python3
"""A loading screen tip for real life.

Rent, laundry, and inbox all respawn on Monday, so the tip says
to fight the smallest boss first: one sock. Writing that line
to entry.txt in the output directory, and printing it, is the
whole job.
"""

import os

# 17 words, inside the 25-word gate, one sentence.
ENTRY = (
    "Tip: When rent, laundry, and inbox all respawn on Monday, "
    "fight the smallest boss first: one sock."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
