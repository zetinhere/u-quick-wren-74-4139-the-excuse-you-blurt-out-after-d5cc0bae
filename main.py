#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one line -- the excuse a developer blurts out in the first second
after deleting the production database -- to /output/entry.txt.

The line is a fixed, hand-written string: the program's job is to deliver
it byte-exact, within the 140-character gate, every run.
"""

import os
import sys

# The excuse. Built around the judge's brief, in order:
# 1. On topic: it is an excuse for deleting the production database.
# 2. Comic surprise: a list of three shared things, where the third --
#    "the same data" -- is only true until thirty seconds ago.
# 3. Real voice: "In my defence" is what someone actually blurts out.
# 4. Dev texture: staging vs prod, shared password, shared schema.
# 5. Complete inside the line: the punch lands on the final clause.
LINE = (
    "In my defence, staging and prod had the same password, "
    "the same schema, and \u2014 until thirty seconds ago \u2014 "
    "the same data."
)


def main() -> int:
    if not (1 <= len(LINE) <= 140):
        print(f"entry is {len(LINE)} characters, must be 1-140", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("entry is blank", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
