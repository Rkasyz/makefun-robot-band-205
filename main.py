"""Entry program for 'Name the Robot Band' (make.fun).

Writes one funny robot band name plus a few words on its hit song
to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

ENTRY = "The Buffering Boys \u2014 hit single 'Loading... (Please Wait)' went platinum while still buffering."


def main() -> None:
    # Fail loudly if the entry ever drifts outside the competition gate.
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-200")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
