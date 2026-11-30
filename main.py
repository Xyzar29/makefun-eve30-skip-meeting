#!/usr/bin/env python3
"""Write one line: the funniest excuse for skipping a meeting.

Entry for make.fun bounty
u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.

The program writes a single excuse, at most 140 characters, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
No network, no input files, fully deterministic.
"""

import os

EXCUSE = (
    "Sorry, I'm locked in the bathroom \u2014 my toddler superglued "
    "the door handle shut from the outside and is charging me $5 "
    "to let me out."
)


def main() -> None:
    # The gate refuses any entry over 140 characters, so refuse to
    # write a line that would fail it instead of submitting junk.
    if not 1 <= len(EXCUSE) <= 140:
        raise SystemExit(
            f"excuse is {len(EXCUSE)} characters, must be 1-140"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    # The grader collects outputs as another user, so the file must
    # be readable by everyone, not just its owner.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
