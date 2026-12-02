#!/usr/bin/env python3
"""Entry for make.fun's "The Midnight Toast Recipe Contest".

Writes the one-slice toast recipe to /output/entry.txt (the program/v1
grader contract for this bounty). The recipe is 312 characters, inside the
brief's 1-600 character limit, and uses one slice of bread plus four
ordinary pantry ingredients: salted butter, strawberry jam, chilli flakes,
flaky salt.
"""

import os

ENTRY = (
    "12:47 AM. One thick slice of sourdough, toasted until the edges "
    "blacken. Spread 1 tbsp salted butter, then 1 tbsp strawberry jam, "
    "then a pinch of chilli flakes and flaky salt. The jam melts into the "
    "butter, sweet heat hits first, salt wakes it up \u2014 and at 1 AM, "
    "strawberry jam tastes like a dare you already won."
)


def write_entry(text: str, out_dir: str = "/output") -> str:
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
