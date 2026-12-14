#!/usr/bin/env python3
"""Write one line to $ENTRY_OUTPUT (default /output/entry.txt)."""
import os

LINE = 'Almost Day: parade once around the kitchen with a spoon, applauding one 80%-finished thing, then give it ten kind minutes.'
MAX_CHARS = 140


def validate_entry(line: str) -> str:
    """Return `line` unchanged if it is a valid entry, else raise ValueError.

    Explicit checks instead of `assert`, which `python -O` strips away.
    A valid entry is one trimmed line, within the character limit, shaped
    as "<holiday name>: <celebration>." so both halves are always present.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 0 < len(line) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    name, sep, ritual = line.partition(": ")
    if not sep or not name.strip() or not ritual.strip():
        raise ValueError("entry must be '<holiday name>: <celebration>'")
    if not ritual.rstrip().endswith("."):
        raise ValueError("celebration must end with a full stop")
    return line


def main() -> None:
    line = validate_entry(LINE)
    # An empty ENTRY_OUTPUT counts as unset rather than a broken path.
    out = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(out))
    os.makedirs(parent, exist_ok=True)
    # Write to a sibling temp file and rename over the target, so an
    # interrupted run never leaves a truncated entry behind.
    tmp = os.path.join(parent, f".{os.path.basename(out)}.tmp.{os.getpid()}")
    try:
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            f.write(line + "\n")
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, out)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    print(line)


if __name__ == "__main__":
    main()
