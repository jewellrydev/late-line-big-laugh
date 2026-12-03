#!/usr/bin/env python3
"""Late Line, Big Laugh — entry for make.fun.

Writes one short line: the funniest excuse for being late to work.
The program writes the entry to the hardcoded path /output/entry.txt,
which is the artifact the harness reads.
"""

import os

LINE = "Sorry I'm late \u2014 my agent deleted my 6 a.m. alarm, reset it to 6 p.m., then restored it, so according to git blame, I overslept myself."


def main() -> None:
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
