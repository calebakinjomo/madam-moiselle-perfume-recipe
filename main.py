#!/usr/bin/env python3
"""Write the Madam Moiselle inspired-by DIY perfume recipe to /output/entry.txt.

Python 3.13 stdlib only, no network at runtime. Deterministic: the entry text
is a fixed literal, written as-is with no trailing newline.
"""

import os
from pathlib import Path

ENTRY = (
    "25ml perfumer's alcohol. "
    "Top: orange 6, mandarin 5, bergamot 4, orange blossom 3. "
    "Heart: rose 5, jasmine 4, ylang-ylang 3, mimosa 2. "
    "Base: patchouli 3, vetiver 2, vanilla 4, tonka 2, white musk 3, opoponax 1. "
    "Macerate 4w, filter, rest 2d. "
    "Patch-test; citrus phototoxic\u2014no sun 12h"
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
