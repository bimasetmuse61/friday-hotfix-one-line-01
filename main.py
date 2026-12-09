#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one line -- the git commit message for a Friday 5 PM
production hotfix -- to /output/entry.txt.

Standard library only, fully deterministic, no network, no input.
"""

import os

# The line: names what broke (Friday's 5 PM deploy broke checkout) and
# that it is fixed (revert), in as few hard words as possible. The wit
# comes from the hour itself -- a Friday 5 PM deploy gone wrong -- not
# from a bolted-on pun. 55 characters, within the 1-100 gate.
ENTRY = "hotfix: revert Friday's 5 PM deploy that broke checkout"

# The gate the sealed scorer applies: /output/entry.txt must be UTF-8
# text of 1 to 100 characters, not only white space. Refuse to write
# anything that would fail it, so a bad line never ships as an entry.
if not (1 <= len(ENTRY) <= 100) or not ENTRY.strip():
    raise ValueError("entry line must be 1-100 non-blank characters")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
