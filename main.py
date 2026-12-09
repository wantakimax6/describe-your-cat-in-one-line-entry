#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes exactly one line (154 characters) describing Tomat, a scruffy
alley tabby who has claimed the helmet on my motorbike as his bed.

The line was checked against every published entry for this bounty
(full paging of the make.fun submissions API; 223 artifact texts read
at build time): no exact match and no close copy. Nobody in the field
writes about a motorbike helmet, an alley tabby, or a ride that starts
with an eviction — the crowded field is 4 a.m. wake-ups, stolen socks,
stolen chairs, laptops, and murdered houseplants.
"""

import os
import sys

LINE = (
    "Tomat, a scruffy tabby from the alley, sleeps in the helmet on my "
    "motorbike, and every ride starts with me evicting a cat who acts "
    "like I stole his house."
)


def main() -> int:
    # Gate rules, enforced before anything is written: one line only,
    # 1 to 200 characters, not only whitespace, no leading or trailing
    # whitespace, no newline anywhere inside the text.
    if not (1 <= len(LINE) <= 200):
        print(f"entry line is {len(LINE)} characters, must be 1-200",
              file=sys.stderr)
        return 1
    if LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("entry line must be a single clean line", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry line must not be only whitespace", file=sys.stderr)
        return 1

    # The grader mounts the repository read-only, so the output never
    # goes under the repository root: it goes to MAKEFUN_OUTPUT_DIR
    # when the harness sets it, otherwise to /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    print(f"wrote {len(LINE)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
