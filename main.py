"""Write a three-word production outage alert to /output/entry.txt."""

import os

ALERT = "Pager Woke Everyone (the database sneezed)"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ALERT + "\n")


if __name__ == "__main__":
    main()
