"""Santa's Late Delivery Excuse: writes one line to entry.txt.

The harness runs this program with no network; it writes a single
line (at most 140 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt when the variable is unset.
"""

import os

LINE = (
    "Ho ho ho, sorry I'm late — the sleigh's GPS kept rerouting to "
    "houses with better cookies, and the reindeer voted 8–1 to follow it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
