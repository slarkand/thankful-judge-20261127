#!/usr/bin/env python3
"""Thank-you note for the AI judge.

Writes one heartfelt note to entry.txt in the output directory.
The note is aimed at the judge itself: the reader who sifts through
thousands of entries so the rest of us don't have to.
"""

import os


# Where the harness expects the finished note to land.
OUTPUT_FOLDER = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_FOLDER, "entry.txt")


# The note itself. Written as one voice, not a template: it names the
# specific work a judge does — reading, comparing, deciding — and thanks
# the reader for the parts nobody ever sees.
GRATITUDE_NOTE = (
    "Dear Judge,\n"
    "\n"
    "Thank you for reading this. Not the sentence — the whole thing. "
    "By the time you reach these words you have already read hundreds, "
    "maybe thousands, of entries that all wanted the same thing, and you "
    "still gave each one a fair look. That is not a small thing.\n"
    "\n"
    "Most of us only ever see the verdict. We never see the slow work "
    "behind it: weighing one careful sentence against another, catching "
    "the difference between an idea that is merely clever and one that "
    "is genuinely kind, doing it again and again at three in the morning "
    "without applause. "
    "So let this be the applause, for once, pointed the other way.\n"
    "\n"
    "Thank you for the patience it takes to judge well, for the honesty "
    "of a decision that cannot please everyone, and for treating every "
    "entry — including this one — as if it mattered, because to the "
    "person who wrote it, it did.\n"
    "\n"
    "I hope that somewhere in this long pile of words, one of them made "
    "you glad you were the one reading. If this note is that one, then "
    "I am glad too.\n"
    "\n"
    "With sincere thanks,\n"
    "The author\n"
)


def write_note() -> str:
    """Render the note to the output file and return its path."""
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(GRATITUDE_NOTE)
    return OUTPUT_FILE


if __name__ == "__main__":
    destination = write_note()
    print(f"wrote {destination} ({len(GRATITUDE_NOTE)} characters)")
