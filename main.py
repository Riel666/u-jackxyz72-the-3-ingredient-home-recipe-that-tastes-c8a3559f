#!/usr/bin/env python3
"""Write one entry for "The 3-Ingredient Home Recipe That Tastes Expensive" to /output/entry.txt.

The entry is "Paris Hotel Eggs": plain UTF-8 text under the 160-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = 'Eggs, brown butter, chives: whisk eggs into foaming brown butter over low heat, pull while glossy, shower chives — silky as a Paris hotel breakfast.'


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
