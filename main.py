#!/usr/bin/env python3
# Entry: One-Line Recipe for the Perfect Pancakes - one-line entry.
import os
import sys
from pathlib import Path

LINE = 'Whisk 1 cup flour, 2 tsp baking powder, 1 tbsp sugar, 1/2 tsp salt, 3/4 cup buttermilk, 1 egg just lumpy; rest 10 min; medium-low buttered pan, flip as bubbles pop, edges set; never press, lumps lift.'


def emit() -> None:
    if "\n" in LINE or not (1 <= len(LINE) <= 200):
        raise SystemExit("bad line")
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    emit()
