#!/usr/bin/env python3
"""Write one funny excuse for hitting snooze to entry.txt."""

# Draft notes
# The brief wants a sleepy person bargaining with the alarm itself,
# not a narrator describing snoozing from outside the bed.
# Early angles I tried: dreaming I had already got up and left,
# being "still buffering", and asking to arrive as a person
# instead of a rumour. Each was fine, but each felt like a gag
# aimed at the reader rather than a plea made at 6 a.m.
# The yesterday-me angle survived because it is a real excuse:
# the person who set the alarm genuinely is not the person who
# now has to obey it, and blaming him is the first thought of
# anyone woken too early. Calling him "an optimist" gives the
# joke its turn without a pun, which the brief warns against.
# I cut a clause about forgiving him; it softened the ending.
# Ending on "live with it" lands harder and keeps one sentence.
# "Please" stays up front so the five minutes read as a request,
# and the em dash keeps the excuse in one breath, like speech.
# Length check: well under the 200-character gate, one line.

import os
from pathlib import Path

LINE = (
    "Five more minutes, please — yesterday-me set you like an "
    "optimist, but he doesn't have to get up and live with it."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"{LINE} ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
