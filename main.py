#!/usr/bin/env python3
"""Write the Madam Moiselle inspired-by DIY perfume recipe to /output/entry.txt.

The recipe is held as named sections — carrier, top, heart, base, method,
safety — so the formula reads like a perfumer's worksheet and each part can
be checked on its own. Python 3.13 stdlib only, no network at runtime.
Deterministic: the entry text is fixed literals, written as-is with no
trailing newline.
"""

import os
from pathlib import Path

# Gate for this bounty: the entry must be 1-280 UTF-8 characters.
MAX_CHARS = 280

# Recipe sections, in the order they appear in the entry. Every section ends
# with its own trailing space except the last, so joining them reproduces
# the entry exactly.
CARRIER = "25ml perfumer's alcohol. "
TOP = "Top: orange 6, mandarin 5, bergamot 4, orange blossom 3. "
HEART = "Heart: rose 5, jasmine 4, ylang-ylang 3, mimosa 2. "
BASE = "Base: patchouli 3, vetiver 2, vanilla 4, tonka 2, white musk 3, opoponax 1. "
METHOD = "Macerate 4w, filter, rest 2d. "
SAFETY = "Patch-test; citrus phototoxic\u2014no sun 12h"

ENTRY = CARRIER + TOP + HEART + BASE + METHOD + SAFETY


def validate(entry: str) -> None:
    """Guard the bounty gate before anything is written."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS} gate")


def main() -> None:
    validate(ENTRY)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out}")


if __name__ == "__main__":
    main()
