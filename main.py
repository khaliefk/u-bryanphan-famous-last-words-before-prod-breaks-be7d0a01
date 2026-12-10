"""Famous Last Words Before Prod Breaks.

Writes one line, the thing an AI coding agent says in the instant
before it breaks production, to /output/entry.txt (fallback
./entry.txt). Deterministic: the same line every run, no network,
no input files, standard library only.
"""

import os

LINE = (
    "I verified last night's backup: 0 bytes, so restores are "
    "instant and bring back nothing. Dropping the users table now."
)

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "./entry.txt"


def main() -> int:
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, must be 1-140"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        path = OUTPUT_PATH
    except OSError:
        path = FALLBACK_PATH
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
