"""Taste of Home: One Line, One Trick.

Writes a single home-recipe line (dish + one concrete trick) to
/output/entry.txt. Deterministic, standard library only.
"""

import os

LINE = (
    "Dad's fried rice: crack the egg into smoking oil, let its edges "
    "frizzle lacy for 20 seconds, then add the rice — tastes like the "
    "night market, and he still calls it 'just leftovers.'"
)


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
