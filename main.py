#!/usr/bin/env python3
"""Write one dinner-table argument line to /output/entry.txt.

Entry for the make.fun bounty "The Dinner Table Argument Line"
($2, https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1),
by @piratedyan-02.

The line is fixed, so the program writes identical bytes on every run.
The brief asks for one plain-text sentence, at most 180 characters, giving
an unpopular food opinion that could spark an argument at any dinner table.
This line opens by defending pineapple on pizza, then pivots to a stronger
and more widely felt heresy -- a well-done steak drowned in ketchup -- so
it reads like something a guest would actually blurt out mid-meal.
"""

import os
from pathlib import Path

LINE = (
    "Pineapple on pizza is fine \u2014 the real crime is a steak "
    "cooked well-done and drowned in ketchup."
)


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
