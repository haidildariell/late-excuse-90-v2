#!/usr/bin/env python3
"""Write the one-line late excuse entry for the make.fun bounty.

The harness runs this program with no arguments, so it writes the entry
to /output/entry.txt. A single optional argument overrides that path,
which is only used for local testing.
"""

import os
import sys

ENTRY = (
    "My elevator stopped at every floor to let nobody on, "
    "like it was collecting alibis, and I rode the whole "
    "investigation to the lobby."
)


def write_entry(output_path):
    """Write ENTRY plus one trailing newline to output_path."""
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


def main(argv):
    output_path = argv[1] if len(argv) > 1 else "/output/entry.txt"
    write_entry(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
