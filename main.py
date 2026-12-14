#!/usr/bin/env python3
"""Write one line to $ENTRY_OUTPUT (default /output/entry.txt)."""
import os

LINE = 'Almost Day: parade once around the kitchen with a spoon, applauding one 80%-finished thing, then give it ten kind minutes.'
MAX_CHARS = 140


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 0 < len(LINE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
