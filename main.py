"""What the Elevator Would Say.

Writes the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, deterministic. The line is a module-level constant, checked
against the competition gate at import time: 1-120 characters, not only
whitespace, a single line, no trailing newline in the file.
"""

import os

ENTRY_TEXT = "You had one job: press a button. I have 47 floors and zero patience left."

assert 1 <= len(ENTRY_TEXT) <= 120, "entry must be 1-120 characters"
assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
assert "\n" not in ENTRY_TEXT and "\r" not in ENTRY_TEXT, "entry must be a single line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
