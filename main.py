#!/usr/bin/env python3
"""Indonesia in One Line — v2 entry.

Writes the winning one-liner to /output/entry.txt (OUTPUT_DIR override
exists only so the entry can be verified locally from any directory).
Python standard library only; deterministic: the same bytes every run.
"""

import os

ENTRY = (
    "You snorkel off Bunaken and a green turtle glides past your mask "
    "close enough to touch; the flight home can wait \u2014 this can't."
)


def entry_path(out_dir):
    """Resolve the entry file path inside the output folder."""
    return os.path.join(out_dir, "entry.txt")


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = entry_path(out_dir)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
