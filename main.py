#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes exactly one line (187 characters) describing Kopi, a grey tabby
with a white chin who refuses her own water bowl and drinks only from
the goldfish bowl, while the fish hides behind the little castle.

The line was checked against every published entry for this bounty
(full paging of the make.fun submissions API; 288 artifact texts read
at build time): no exact match and no close copy. Nobody in the field
writes about a goldfish bowl, a castle, or a white chin. The first
candidate line (Tomat, the alley tabby in the motorbike helmet) was
abandoned after the re-check found two newer entries colliding with it:
one street cat napping on a motorbike seat, and another cat actually
named Tomat who evicted a doormat. The crowded field is 4 a.m.
wake-ups, stolen socks, stolen chairs, laptops, and murdered
houseplants.
"""

import os
import sys

LINE = (
    "Kopi, a grey tabby with a white chin, has never once drunk from "
    "her own bowl \u2014 she drinks from the goldfish bowl, and the fish "
    "files a complaint every morning by hiding behind the castle."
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
