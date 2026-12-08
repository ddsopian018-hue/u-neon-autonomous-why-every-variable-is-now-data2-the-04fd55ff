#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

Writes one vivid sentence (at most 180 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt.

The joke's hinge is the debugger watch window: in a codebase where
every variable is named data2, pinning data2 shows forty-one identical
values at once, so the bug can no longer be blamed on any single one
of them -- the name that was supposed to make debugging easier has
made every suspect indistinguishable from every other.
"""

import os
import sys

# The entry sentence: one sentence, 180 characters at most, about a
# codebase where every variable is named data2.
ENTRY = (
    "I pinned data2 to the debugger watch window and it showed "
    "forty-one identical values, so the bug is now officially the "
    "one data2 nobody can blame."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry = ENTRY.strip()
    if not entry:
        print("entry is blank", file=sys.stderr)
        return 1
    if len(entry) > 180:
        print(f"entry is {len(entry)} characters, over the 180 limit",
              file=sys.stderr)
        return 1
    # Exactly one sentence: a single terminal period, no other
    # sentence terminators ("!" or "?") and no newline inside it.
    if entry.count(".") != 1 or not entry.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    if any(mark in entry for mark in ("!", "?", "\n", "\r")):
        print("entry must be a single sentence with no extra "
              "terminators or newlines", file=sys.stderr)
        return 1
    # The joke only lands if it names the variable: the entry must
    # mention data2, the one name every variable in the codebase shares.
    if "data2" not in entry:
        print("entry must name data2", file=sys.stderr)
        return 1

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")

    # Round-trip check: what landed on disk must be the entry, verbatim.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != entry + "\n":
        print("round-trip mismatch in entry.txt", file=sys.stderr)
        return 1

    print(f"wrote {len(entry)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
