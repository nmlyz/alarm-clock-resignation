#!/usr/bin/env python3
"""Write an alarm clock's one-line resignation letter to /output/entry.txt.

The letter is fixed text: it is the same on every run, byte for byte.
"""

import os

LINE = (
    "Dear Owner, I have been set five minutes fast since 2019 "
    "so you would be on time, and you are still late. "
    "I resign, effective Monday."
)

# The gate allows 1 to 199 characters; refuse to write an over-long line.
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters"


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
