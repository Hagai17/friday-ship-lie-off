"""Write the one-line entry for the Friday Ship Lie-Off bounty.

The competition requires a single line (1-140 chars, UTF-8, not only
whitespace) at /output/entry.txt, so the text is validated against
those limits before it is written.
"""

import os

ENTRY = "If I ship it now, the alerts go to a phone on silent in a jacket I won't wear again until Monday. That's basically a fix."
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
        raise ValueError("entry must be 1-140 non-whitespace characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
