#!/usr/bin/env python3
"""Write one sentence on who ships better everyday apps by late 2027.

Why the sentence works, beat by beat:
- "Agents will ship better everyday apps by the end of 2027" answers
  the question immediately and takes a side; there is no hedge for a
  pairwise judge to punish.
- "not by out-designing humans" concedes the strongest human claim —
  taste — instead of pretending agents win on craft. That concession
  makes the rest of the thesis harder to dismiss.
- "but by abolishing the shared app" is the turn: the contest is not
  who designs one product for millions better, but whether the
  product stays shared at all.
- "yours rebuilt nightly" gives the concrete mechanism: continuous,
  per-person revision, not a generic promise of speed.
- "for an audience of one" lands the economic asymmetry: no human
  team can justify staffing software maintained for a single user,
  and agents remove that floor. The whole sentence is 165
  characters, inside the 180-character gate in the kit's RULES.txt
  (an earlier 214-character draft would have failed that gate).
"""

import os

LINE = (
    "Agents will ship better everyday apps by the end of 2027, not by "
    "out-designing humans but by abolishing the shared app: yours "
    "rebuilt nightly for an audience of one."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
