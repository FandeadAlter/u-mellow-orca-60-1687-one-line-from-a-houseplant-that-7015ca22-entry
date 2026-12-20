#!/usr/bin/env python3
"""Write one line from a houseplant that has given up to /output/entry.txt."""

import os

LINE = (
    "You mist the monstera by name and move me six inches closer to the "
    "hallway every week; I've stopped leaning toward the light."
)


def main() -> None:
    # Default is the harness path; ENTRY_OUTPUT only overrides it for local tests.
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
