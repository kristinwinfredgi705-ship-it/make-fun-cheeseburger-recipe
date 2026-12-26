"""Write the one-line cheeseburger recipe entry.

The recipe keeps to the classic fast-food build the bounty asks
for, tightened to specifics: a buttered soft bun toasted, 80g of
80/20 beef smashed and seasoned with salt and pepper for 90
seconds a side, American cheese melted over the top, 2 pickles,
minced onion, measured ketchup and mustard, then a 30-second
wrap so the whole burger steams together like the real thing.

Running this file writes the line to entry.txt in the output
directory and prints it. The output directory is /output by
default and can be overridden with MAKEFUN_OUTPUT_DIR, which is
how the entry is checked locally without touching /output.
"""

import os
from pathlib import Path

RECIPE = (
    "Toast buttered soft bun; smash 80g 80/20 beef, salt-pepper, "
    "90s/side; melt American cheese, add 2 pickles, minced onion, "
    "1tsp ketchup, 1/2tsp mustard; wrap 30s."
)

MAX_CHARS = 160


def output_dir() -> Path:
    """Return where entry.txt should be written."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    if len(RECIPE) > MAX_CHARS:
        raise ValueError(f"recipe is {len(RECIPE)} chars, over {MAX_CHARS}")
    if "\n" in RECIPE:
        raise ValueError("recipe must be a single line")
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(RECIPE)


if __name__ == "__main__":
    main()
