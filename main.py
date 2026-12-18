# SPDX-License-Identifier: MIT
"""Write the competition entry to /output/entry.txt."""

import os

ENTRY = (
    "Out of office: my human is on vacation, so the cat is in charge. "
    "Your email has been sat on and will be ignored in the order it "
    "was received."
)


def validate_entry(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError("ENTRY must be between 1 and 200 characters")


def main() -> None:
    validate_entry(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
