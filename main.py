"""make.fun entry: Funniest One-Line Programmer Horoscope.

Writes the funniest one-line horoscope for a programmer,
at most 159 characters, to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = "Mercury is in retrograde and so is your code: the bug you fixed last Friday will return today at 4:55pm, wearing a fake mustache, with friends."

MAX_CHARS = 159


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, (
        f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
