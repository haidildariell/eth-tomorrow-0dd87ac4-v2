"""ETH Tomorrow v2: write one sharp ETH price call for Dec 10 2026.

The program writes a single one-sentence call to /output/entry.txt:
one direction (up), one target price, one checkable catalyst (an hourly
close above $1,467 resistance), and one exact invalidation price.
Standard library only. No network, no reads outside the repo, no exec.
"""

import os

TARGET = "$1,490"
CATALYST = "an hourly close above $1,467 resistance"
INVALIDATION = "$1,401.3"


def build_entry():
    """Compose the single-sentence call from its named parts."""
    return (
        "ETH rallies to " + TARGET + " on " + CATALYST
        + "; invalidation at " + INVALIDATION + "."
    )


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
