#!/usr/bin/env python3
"""Write one short letter to my future self about one crypto lesson.

Stdlib only, no network, no randomness, deterministic output.
Writes the letter to /output/entry.txt (file mode 0644).
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "I sold the winner too fast. It was up $140 and I pocketed it, "
    "because locking it in felt safe. Then I held the loser for seven "
    "months, because selling it meant admitting I was wrong.\n"
    "\n"
    "The winner went up nine times after I left. The loser is now worth "
    "less than the gas to move it.\n"
    "\n"
    "I was brave with the one that worked and a coward with the one that "
    "didn't, and I had it exactly backwards.\n"
    "\n"
    "Next time, let the winner run and cut the loser first."
)


def main():
    os.makedirs("/output", mode=0o755, exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
