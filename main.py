#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry (program/v1).

Writes exactly one line of text — a funny excuse for being late to work —
to <output-dir>/entry.txt (default /output/entry.txt, the path the grader
reads). The line is a fixed constant: no randomness, no network, no clock
dependence, so every run produces byte-identical output.

Chosen line (76 characters, 76 bytes, ASCII) — Engine 16 revision (E18):
candidate A1 replaced candidate A3 per the independent critic's verdict
(ENGINE16-CRITIC.md): A3's mechanism did not parse ("answered my own alarm"
is a category error) and lost 0-5 to the strongest sampled lines; A1's
paradox lands in the final clause and its mechanism is internally coherent.
    My leave request for being late was approved, so I had to be late to use it.

Why this line (Engine 15 brief): circular-bureaucracy twist — approval
compels the lateness it was meant to excuse; leave-request domain is thin
in the field sample; no "Sorry I'm late" prefix; 76 chars in the target
band and shorter than A3, winning the fewer-bytes tie-break.
"""

import os
import sys

LINE = "My leave request for being late was approved, so I had to be late to use it."


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
