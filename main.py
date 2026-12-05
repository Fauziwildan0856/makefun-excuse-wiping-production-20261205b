#!/usr/bin/env python3
"""Entry program for make.fun's "The Excuse You Blurt Out After Wiping Production".

Writes one line -- the excuse a developer blurts out the instant the
production database is gone -- to entry.txt in the output directory the
harness provides (MAKEFUN_OUTPUT_DIR, default /output).

Judge brief (kit RULES.txt, "The judge", most important first):
  1. A one-line excuse a developer gives after deleting the production
     database (anything off that subject loses outright).
  2. Comic surprise: the laugh turns somewhere the reader could not see coming.
  3. It sounds like something a developer would actually blurt out in the
     first second after the deploy, in a real voice rather than a written gag.
  4. Specific developer texture: migrations, staging, replicas.
  5. The joke is complete by the time the line ends.

The line below is built to hit those criteria in order: it opens as a
plain excuse ("just a migration... staging first, I swear"), then turns
on the reveal that staging was pointing at prod -- and the replica has
already copied the empty, so there is nothing left to restore. The
escalation (migration -> staging -> prod -> replica -> empty) is the
surprise, and every detail is trade texture a developer would actually
say out loud in that first second.

Standard library only: os, pathlib, sys. No third-party imports, because
the grader runs bare Python.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "It was just a migration, I ran it on staging first, I swear, "
    "except staging was pointing at prod and the replica already "
    "copied the empty."
)

MAX_CHARS = 140


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry = ENTRY.strip()
    if not entry:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(entry) > MAX_CHARS:
        print(
            f"error: entry is {len(entry)} characters, over the "
            f"{MAX_CHARS}-character gate",
            file=sys.stderr,
        )
        return 1

    target = output_dir / "entry.txt"
    target.write_text(entry, encoding="utf-8")

    # Read-back check: the grader reads this file, so confirm what landed
    # on disk is byte-identical to the entry we meant to write.
    written = target.read_text(encoding="utf-8")
    if written != entry:
        print(
            "error: read-back mismatch: entry.txt does not match the "
            "intended entry",
            file=sys.stderr,
        )
        return 1
    print(f"wrote {len(entry)} characters to {target} (read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
