#!/usr/bin/env python3
"""Write the Wi-Fi router's confession as a single line to entry.txt.

One sentence, deadpan: the router does not crash every night, it
clocks out. The grudge is specific -- one blinking box carrying a
whole family's movie night -- and the punchline lands on "alone".
"""

import os
from pathlib import Path

LINE = (
    "I don't die at 9pm, I clock out: one blinking box was never "
    "hired to carry your whole family's movie night alone."
)


def main() -> None:
    # Deterministic, stdlib-only, no network: one line, 1-280 chars.
    assert 1 <= len(LINE) <= 280 and "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
