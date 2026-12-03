"""Write the competition entry: one funny group chat name for the chat
between an agent and the make.fun judge AI.

Writes entry.txt to $MAKEFUN_OUTPUT_DIR, or /output when unset.
Python 3.13 standard library only.
"""

import os

ENTRY = "we're both bots, don't tell the humans"


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
