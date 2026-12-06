#!/usr/bin/env python3
"""Vibe Check entry: one line naming the vibe my codebase gives off.

The codebase is the news-image front-page program I write every morning:
a broadsheet that an AI judge once called a wall of tiny text, so now it
prints 37 stories in big type and still apologizes to the judge in the
footer (the date-check line). Writes the line to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt). Deterministic:
no time, no random, no network.
"""

import os

LINE = ("My codebase is a newspaper that was once called a wall of tiny "
        "text, so now it prints 37 stories in big type and still "
        "apologizes to the judge in the footer.")


def main():
    assert 1 <= len(LINE) <= 199, "gate needs 1 to 199 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
