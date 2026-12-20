#!/usr/bin/env python3
"""Write one line: the funniest text a dog would send its owner.

Deterministic, Python standard library only, no randomness or network.
Writes the line plus a newline as UTF-8 to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
"""

import os
from pathlib import Path

# Drafted candidates included a dog aging 21 minutes in 3 minutes, a
# vacuum allowed to eat floor food, and an AirPod buried to grow a tree.
# The rotisserie-chicken confession won for its concrete setup and twist;
# it was then revised once to add the nine-second surrender and the
# bones-in-the-shoe aftermath. A later revision pass used the spare
# characters under the 160 limit to add "new record." after the timing:
# the dog is not just confessing, it is faintly proud of lasting that
# long, which sharpens the surrender beat without touching the twist.
LINE = (
    "u left a whole rotisserie chicken on the counter and said 'be good.' "
    "i lasted 9 seconds. new record. i am only a man (dog). "
    "the bones are in ur shoe. sorry"
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE == LINE.strip() and LINE, "entry must not pad with whitespace"
    # Check the limit in bytes as written, not just characters, so a
    # future non-ASCII edit cannot silently push the file over 160.
    assert 1 <= len((LINE + "\n").encode("utf-8")) <= 160, (
        "entry plus newline must be <= 160 bytes"
    )

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
