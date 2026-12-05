#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one line -- the excuse a developer blurts out in the first second
after deleting the production database -- to /output/entry.txt.

The program is a small joke generator, not a fixed string. It holds a
shortlist of hand-written candidate excuses, scores each one against the
judge's published brief, and writes the winner. The scoring follows the
brief's criteria in their stated order, most important first:

  1. On topic: an excuse for deleting the production database.
  2. Comic surprise: the laugh turns somewhere the reader could not see.
  3. Real voice: something a developer would actually blurt out.
  4. Dev texture: migrations, backups, replicas, staging, runbooks.
  5. Complete inside the line: the punch lands before the line ends.

The winner is the replica angle: the good news / bad news setup sounds
like a genuine first-second blurt, and the twist is that the replica is
doing its job perfectly -- faithfully replicating an empty database, in
real time. The old staging/prod line stays in the shortlist as the
runner-up, one point behind.
"""

import os
import sys

# Criterion weights, in the judge brief's order:
# on-topic, surprise, real voice, dev texture, complete in the line.
WEIGHTS = (5, 4, 3, 2, 1)

# Candidate excuses. Each entry is (text, scores per criterion, 1-5).
# Scores are the author's own reading of the brief, recorded here so the
# choice is auditable rather than a magic constant.
CANDIDATES = [
    (
        "Good news: the replica is still up. Bad news: it's now "
        "faithfully replicating an empty database in real time.",
        # Winner (72/75): surprise 5 -- the "good news" IS the disaster,
        # the replica succeeding is the punchline; texture 5 -- replica
        # and real-time replication are the trade's own details; voice 4,
        # not 5 -- the phrasing is a touch too polished for a genuine
        # first-second blurt, but the good-news/bad-news setup earns it.
        (5, 5, 4, 5, 5),
    ),
    (
        "In my defence, staging and prod had the same password, "
        "the same schema, and \u2014 until thirty seconds ago \u2014 "
        "the same data.",
        (5, 4, 5, 5, 5),  # v1 line: the third shared thing is the twist
    ),
    (
        "The backups are fine. They're just in the database.",
        (5, 5, 4, 4, 4),  # short and sharp; the backup was in the DB
    ),
    (
        "In my defence, the prompt said 'Are you sure?' and I was sure. "
        "I was just sure about the wrong database.",
        (5, 3, 5, 3, 5),  # honest blurt, but the twist is telegraphed
    ),
    (
        "The good news is the delete worked. "
        "The bad news is it worked on prod.",
        (5, 3, 5, 2, 5),  # clean setup, thin on dev texture
    ),
    (
        "The runbook said 'drop the test database'. "
        "It did not say which one was the test database.",
        (5, 3, 4, 4, 4),  # runbook texture, gentler surprise
    ),
]

MAX_CHARS = 140


def score(candidate):
    """Weighted total for one candidate, following the brief's order."""
    _text, scores = candidate
    return sum(weight * mark for weight, mark in zip(WEIGHTS, scores))


def pick_winner(candidates):
    """Return the highest-scoring candidate; ties break to the first."""
    ranked = sorted(candidates, key=score, reverse=True)
    return ranked[0][0]


def validate(line):
    """The gate: UTF-8 text, 1-140 characters, one line, not blank."""
    if not line.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, must be 1-{MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # raises if the text is not valid UTF-8
    return line


def main() -> int:
    line = validate(pick_winner(CANDIDATES))

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(f"wrote {len(line)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
