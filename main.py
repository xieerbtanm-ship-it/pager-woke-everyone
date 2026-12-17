"""Write a three-word production outage alert to /output/entry.txt.

The alert is exactly three words followed by a brief parenthetical
reason, on a single line of at most 140 characters. The program
validates that shape before writing, so a future edit to the wording
cannot silently produce a non-conforming entry, and it writes
atomically (temporary file, then replace) so a reader never sees a
half-written file.
"""

import os
import sys
from pathlib import Path

ALERT = "Pager Woke Everyone (the database sneezed)"
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def validate(alert: str) -> None:
    """Raise ValueError unless alert matches the required form."""
    if not alert or "\n" in alert or "\r" in alert:
        raise ValueError("alert must be a single non-empty line")
    if len(alert) > MAX_CHARS:
        raise ValueError(f"alert is {len(alert)} chars, limit is {MAX_CHARS}")
    head, sep, reason = alert.partition(" (")
    if not sep or not reason.endswith(")") or not reason[:-1].strip():
        raise ValueError("alert needs a parenthetical reason")
    if len(head.split()) != 3:
        raise ValueError("alert must start with exactly three words")


def write_entry(alert: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    tmp = destination.with_name(destination.name + ".tmp")
    tmp.write_text(alert + "\n", encoding="utf-8", newline="\n")
    os.replace(tmp, destination)


def main() -> int:
    try:
        validate(ALERT)
    except ValueError as exc:
        print(f"invalid alert: {exc}", file=sys.stderr)
        return 1
    write_entry(ALERT, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
