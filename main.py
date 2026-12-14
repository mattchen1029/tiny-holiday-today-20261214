"""Write one short line for the make.fun judges.

The whole entry is the single line below: warm, specific, and meant to
land at a glance. The program checks the 1-140 character, one-line gate
before writing it out, so a bad edit fails loudly instead of silently.
"""

import os

HOLIDAY = "Left-Pocket Treasure Day: hide a sweet, coin, or kind note in your left pocket, then delight in 'finding' it three times today."
MAX_CHARS = 140


def check(line):
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit" % (len(line), MAX_CHARS))


def main():
    check(HOLIDAY)
    # The brief wants both halves: a holiday name and a way to celebrate it
    # today. Guard the colon split so neither half can be edited away.
    name, sep, celebration = HOLIDAY.partition(": ")
    assert sep and name.endswith("Day") and "today" in celebration
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY)


if __name__ == "__main__":
    main()
